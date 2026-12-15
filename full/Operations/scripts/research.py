"""CAES public research. All remote artifacts are inert data. No credentials or shell execution."""
import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import sys
import time
from urllib import request, error, parse

ROOT = Path(__file__).resolve().parents[1]
# The source tree has immutable inputs beside Operations. Installed data lives
# under the center. Never search the working directory or a personal profile.
SOURCE_TREE = ROOT.name == 'Operations' and ROOT.parent.name == 'full'
REGISTRY = ROOT.parent / 'Registry' if SOURCE_TREE else ROOT / 'registry'


def registry_json(name):
    if name not in ('scoring.json', 'sources.json'):
        raise ValueError('unexpected registry key')
    path = REGISTRY / name
    if (path.resolve(strict=True) != path or not path.is_file()
            or path.stat().st_nlink != 1 or REGISTRY.is_junction()
            or REGISTRY.is_symlink() or path.is_symlink()):
        raise ValueError('unsafe registry input')
    return json.loads(path.read_text(encoding='utf8'))


API = 'https://api.github.com'
RAW = 'https://raw.githubusercontent.com'
STAMP = lambda: dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
WEIGHTS = registry_json('scoring.json')['weights']
BUDGET = {'simple':(0,0),'medium':(2,26),'complex':(3,40),'critical':(3,40)}
def digest(b):
    return hashlib.sha256(b).hexdigest()

def public_words(value):
    # Accept only reviewed public technology terms. No local prompt or inventory is serialized.
    s=' '.join(value.split())
    if not re.fullmatch(r'[a-zA-Z][a-zA-Z0-9+#-]{0,22}(?: [a-zA-Z][a-zA-Z0-9+#-]{0,22}){0,5}',s):
        raise ValueError('Only short public keywords are accepted')
    if re.search(r'(?i)\b(bearer|token|password|secret|key|private|localhost|confidential|ghp|sk)\b|\d{5}',s):
        raise ValueError('Potential sensitive material')
    return s

def query(terms,language=None,topic=None,stars=10,since=None,updated=None):
    if not 0<=stars<=1000000:
        raise ValueError('stars')
    parts=[public_words(terms),'in:name,description','archived:false','fork:false',f'stars:>={stars}']
    for k,v in [('language',language),('topic',topic)]:
        if v:
            if ' ' in public_words(v): raise ValueError(k)
            parts.append(k+':'+v)
    if since: parts.append('pushed:>='+dt.date.fromisoformat(since).isoformat())
    if updated: dt.date.fromisoformat(updated) # updated_at post-filter
    return ' '.join(parts)

def capability(needs,available=()):
    """A requirement can have alternative providers. All requirement groups must be met."""
    status={}
    if not needs: return status
    reg={'skills':[],'plugins':[],'global_mcp_names':[]}
    # Alternate profiles cannot consult the personal discovery root.
    using_default = not SOURCE_TREE and (not os.environ.get('CODEX_HOME') or Path(os.environ['CODEX_HOME']).resolve() == ROOT.parent)
    if using_default and any(n.startswith(('skill:','plugin:','mcp:')) for g in needs for n in g.split('|')):
        spec=importlib.util.spec_from_file_location('local_inventory',ROOT/'scripts/inventory.py')
        mod=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        reg=mod.inventory()
    declared={'skill':{x['name'] for x in reg['skills']},'plugin':{x['plugin'].split('@')[0] for x in reg['plugins']},
              'mcp':set(reg['global_mcp_names'])|{n for x in reg['plugins'] for n in x['mcp']}}
    for group in needs:
        for option in group.split('|'):
            kind,sep,name=option.partition(':')
            if not sep or not re.fullmatch('[A-Za-z][A-Za-z0-9_-]{0,63}',name):
                raise ValueError('invalid capability')
            if kind=='module':
                present=importlib.util.find_spec(name) is not None
            elif kind=='cli':
                present=bool(shutil.which(name))
            elif kind in declared:
                present=option in available
                if not present and name in declared[kind]:
                    status[option]='unconfirmed'
                    continue
            else: raise ValueError('unknown capability type')
            status[option]='available' if present else 'missing'
    return status

def route(level,needs,available,novel):
    found=capability(needs,available)
    gaps=[g for g in needs if not any(found[n]=='available' for n in g.split('|'))]
    action='local'
    if gaps or novel: action='discover' if level!='simple' else 'reassess'
    return dict(level=level,providers=found,gaps=gaps,action=action,
                reason='required provider not confirmed' if gaps else ('new decision' if novel else 'use existing capability'))

class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

class Client:
    def __init__(self,budget=40):
        self.start=time.monotonic()
        self.cache={}
        self.calls=0
        self.limit=budget
        self.halt=None
        self.errors=[]
        self.remaining={}
        self.opener=request.build_opener(NoRedirect())
    def get(self,url,kind='json'):
        u=parse.urlsplit(url)
        if u.scheme!='https' or u.netloc not in ['api.github.com','raw.githubusercontent.com','www.skills.sh']:
            raise ValueError('not an approved public host')
        if url in self.cache:return self.cache[url]
        if self.halt or self.calls>=self.limit or time.monotonic()-self.start>120:
            self.halt=self.halt or 'budget'
            return None
        self.calls+=1
        req=request.Request(url,headers={'User-Agent':'CAES-public-research','Accept':'application/vnd.github+json' if u.netloc=='api.github.com' else '*/*'})
        outcome=None
        try:
            with self.opener.open(req,timeout=12) as resp:
                bucket=resp.headers.get('X-RateLimit-Resource')
                left=resp.headers.get('X-RateLimit-Remaining')
                if bucket and left and left.isdigit():
                    self.remaining[bucket]=int(left)
                    if int(left)==0:self.halt='rate limit until '+str(resp.headers.get('X-RateLimit-Reset','unknown'))
                buf=resp.read(4000001 if kind=='json' else 196608)
                if len(buf)>4000000:raise ValueError('oversize')
                outcome=json.loads(buf) if kind=='json' else buf
        except error.HTTPError as exc:
            event=dict(code=exc.code,host=u.netloc,endpoint=u.path[:160])
            for key in ['Retry-After','X-RateLimit-Reset','X-RateLimit-Remaining']:
                if exc.headers.get(key):event[key]=exc.headers.get(key)
            self.errors.append(event)
            if exc.code==429 or exc.code==403 and ('Retry-After' in event or event.get('X-RateLimit-Remaining')=='0'):
                self.halt='rate limited'
            elif exc.code in (401,403) and u.path.startswith('/search/'):self.halt='search unavailable'
            elif exc.code>=500:self.halt='upstream unavailable'
            exc.close()
        except (OSError,ValueError,error.URLError) as exc:
            self.errors.append({'host':u.netloc,'type':type(exc).__name__})
            self.halt='network or format error'
        self.cache[url]=outcome
        return outcome

def inspect_bytes(b):
    # Never import, launch, render or place remote instructions in the prompt.
    if b is None:return None
    text=b.decode('utf8','replace')
    return {'sha256_of_sample':digest(b),'sample_bytes':len(b),'at_limit':len(b)==196608,
            'lines':len(text.splitlines()),'policy':'data-only',
            'signals':{word:len(re.findall(pattern,text,re.I)) for word,pattern in {
               'install':r'\binstall\b','usage':r'\b(?:usage|examples?|quickstart)\b',
               'code':r'\b(?:def|func|class|function|public|fn|interface)\b',
               'tests':r'\b(?:test\w*|assert\w*|expect|pytest)\b',
               'dependencies':r'\b(?:dependencies|requires|install_requires|require|dependencies\.)\b',
               'license':r'\b(?:license|copyright|permission)\b'}.items()}}

def interesting(paths,category):
    candidates=[]
    for f in paths:
        base=f.rsplit('/',1)[-1].lower()
        if category=='readme':ok=base.startswith('readme')
        elif category=='license':ok=base.startswith(('licence','license','copying'))
        elif category=='deps':ok=base in ('pyproject.toml','requirements.txt','setup.py','setup.cfg','package.json','cargo.toml','pom.xml','go.mod','build.gradle','composer.json','gemfile','pubspec.yaml','mix.exs','package.swift') or base.endswith('.csproj')
        else:
            if not base.endswith(('.py','.go','.ts','.js','.java','.cs','.rs','.rb','.swift','.php','.c','.cpp','.kt','.dart')):continue
            is_test=bool(re.search(r'(^|/)(tests?|spec|__tests__)(/|_|\.)|[._]test\.|[._]spec\.|test\.',f.lower()))
            ok=is_test if category=='test' else not is_test and base not in ('setup.py','__init__.py','conftest.py','conf.py') and not re.search(r'^(build_|doc/|docs/|examples?/|scripts/|tools/|benchmarks?/)',f)
        if ok:candidates.append(f)
    return sorted(candidates,key=lambda s:(s.count('/'),len(s),s))[:3]

def examine(c,item):
    name=item['full_name']
    if not re.fullmatch(r'[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+',name):raise ValueError('repo')
    base=API+'/repos/'+name
    head=c.get(base+'/commits/HEAD')
    if not head:return {'repo':name,'status':'BLOCKED'}
    pin=head['sha']
    if not re.fullmatch('[a-f0-9]{40}',pin):raise ValueError('sha')
    tree=c.get(base+'/git/trees/'+head['commit']['tree']['sha']+'?recursive=1') or {}
    paths={e['path']:e['size'] for e in tree.get('tree',[]) if e['type']=='blob' and e.get('size',0)>0 and e['mode'] in ('100644','100755') and re.fullmatch(r'[\w./+-]{1,220}',e['path']) and '..' not in e['path']}
    samples={}
    for group in ('readme','license','deps','test','source'):
        possible=interesting(paths,group)
        if not possible:continue
        if group in ('test','source'):
            possible.sort(key=lambda p:min(paths[p],20000),reverse=True)
        f=possible[0]
        b=c.get(RAW+'/'+name+'/'+pin+'/'+parse.quote(f,safe='/'),'bytes')
        if b:samples[group]={'path':f,'size':paths[f],**inspect_bytes(b)}
    release=c.get(base+'/releases?per_page=1')
    issues=c.get(base+'/issues?state=all&per_page=10&sort=updated')
    advisories=c.get(base+'/security-advisories?per_page=30')
    return {'repo':name,'url':'https://github.com/'+name,'sha':pin,'checked':STAMP(),
        'version':release[0].get('tag_name') if release else None,'releases_checked':release is not None,
        'license':(item.get('license') or {}).get('spdx_id'),'language':item.get('language'),
        'pushed':item.get('pushed_at'),'updated':item.get('updated_at'),'stars':item.get('stargazers_count'),
        'issue_sample':[{'number':v['number'],'state':v['state']} for v in issues if 'pull_request' not in v] if isinstance(issues,list) else None,
        'published_advisories':[{'id':a['ghsa_id'],'severity':a.get('severity')} for a in advisories] if isinstance(advisories,list) else None,
        'samples':samples,'tree_truncated':tree.get('truncated'),'status':'DOCUMENTED' if samples else 'UNKNOWN'}

def score(grades,critical=None,compatible=None):
    if not set(grades)<=set(WEIGHTS):raise ValueError('unknown dimension')
    if any(type(x) not in (int,float) or not 0<=x<=5 for x in grades.values()):raise ValueError('grade')
    veto=critical is True or compatible is False
    coverage=sum(WEIGHTS[k] for k in grades)
    points=round(sum(WEIGHTS[k]*x/5 for k,x in grades.items()),2)
    return dict(weight_covered=coverage,points=points,total=points if coverage==100 else None,
       missing=sorted(set(WEIGHTS)-set(grades)),decision='VETO' if veto else 'HOLD' if coverage<100 or critical is not False or compatible is not True else 'REVIEW_ONLY')

def discover(plan,terms,language=None,topic=None,stars=10,since=None,updated=None,client=None):
    count,limit=BUDGET[plan['level']]
    c=client or Client(limit)
    report={'started':STAMP(),'plan':plan,'results':[],'integration':'NOT_APPROVED'}
    if plan['action']=='discover':
        q=query(terms,language,topic,stars,since,updated)
        report['public_query']=q
        report['updated_filter']=updated
        result=c.get(API+'/search/repositories?'+parse.urlencode({'q':q,'per_page':15}))
        if result:
            report['matches']=result['total_count']
            report['incomplete']=result.get('incomplete_results')
            for item in result['items']:
                if item.get('archived') or item.get('private') or item.get('disabled'):continue
                if updated and item.get('updated_at','')[:10]<updated:continue
                report['results'].append(examine(c,item))
                if len(report['results'])>=count or c.halt:break
        report['state']='BLOCKED' if (c.halt or result is None) and not report['results'] else 'PARTIAL' if c.errors or c.halt or any(len(x.get('samples',{}))<5 for x in report['results']) else 'REVIEW' if report['results'] else 'NO_MATCH'
    else:report['state']=plan['action'].upper()
    report.update(calls=c.calls,elapsed_s=round(time.monotonic()-c.start,3),errors=c.errors,stop=c.halt,remaining=c.remaining)
    return report

def catalogs():
    entries=registry_json('sources.json')['repositories']
    out={}
    client=Client(6)
    for item in entries:
        name=item['repo']
        if name not in ['openai/skills','openai/plugins','sindresorhus/awesome']:continue
        pin=item['head_sha']
        if not re.fullmatch('[a-f0-9]{40}',pin):continue
        files=['readme.md','README.md'] if name=='sindresorhus/awesome' else ['README.md']
        for file in files:
            buf=client.get(f'{RAW}/{name}/{pin}/{file}','bytes')
            if buf:
                out[name]={'pin':pin,'references':len(re.findall(rb'https://github.com/',buf)),**inspect_bytes(buf)}
                break
    out['skills.sh']=inspect_bytes(client.get('https://www.skills.sh/docs','bytes'))
    return dict(sources=out,errors=client.errors,calls=client.calls,stop=client.halt)

def anonymous_record(out):
    record=dict(out)
    plan=dict(record.get('plan',record))
    if 'providers' in plan:
        providers=plan.pop('providers')
        plan['provider_counts']={k:sum(v==k for v in providers.values()) for k in ['available','missing','unconfirmed']}
        plan['missing_groups']=len(plan.pop('gaps',[]))
        if 'plan' in record:record['plan']=plan
        else:record=plan
    return record

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['plan','run','catalogs'])
    ap.add_argument('--level',choices=BUDGET,default='medium')
    ap.add_argument('--need',action='append',default=[],help='One OR group e.g. module:abc|cli:xyz')
    ap.add_argument('--available',action='append',default=[],help='Agent-verified session skill/plugin/MCP id')
    ap.add_argument('--novel',action='store_true')
    ap.add_argument('--public-terms',help='Reviewed public technical keywords only, no private text')
    for k in ['language','topic','since','updated']:ap.add_argument('--'+k)
    ap.add_argument('--stars',type=int,default=10)
    ap.add_argument('--save',help='optional new local evidence slug')
    ap.add_argument('--public',action='store_true',help='Authorize reviewed public queries for this run')
    args=ap.parse_args()
    if SOURCE_TREE and args.save:
        ap.error('saving requires an installed center')
    if args.mode in ('run','catalogs') and not args.public:
        ap.error('review the query and authorize public access with --public')
    plan=route(args.level,args.need,args.available,args.novel)
    if args.mode=='plan':out=plan
    elif args.mode=='catalogs':out=catalogs()
    elif plan['action']=='discover' and not args.public_terms:out={**plan,'state':'NEED_PUBLIC_KEYWORDS'}
    else:out=discover(plan,args.public_terms,args.language,args.topic,args.stars,args.since,args.updated)
    if args.save:
        if not re.fullmatch('[a-z][a-z0-9-]{0,50}',args.save):
            raise ValueError('use a short anonymous slug')
        folder=ROOT/'research'
        if folder.is_symlink() or folder.is_junction() or folder.resolve()!=folder:
            raise ValueError('unsafe destination')
        target=folder/(args.save+'.json')
        with target.open('x',encoding='utf8') as stream:
            json.dump(anonymous_record(out),stream,ensure_ascii=True,indent=2)
    print(json.dumps(out,ensure_ascii=True,indent=2))

if __name__=='__main__':
    main()

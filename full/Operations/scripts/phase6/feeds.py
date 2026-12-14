"""Public data only. No credentials, execution, redirects or unbounded text retention."""
import datetime as dt
import json
import re
import time
from urllib import request,error,parse
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts/phase4'))
import capability as cap
research=cap.research
API=research.API
REPO=re.compile(r'[A-Za-z0-9_-][A-Za-z0-9_.-]{0,90}/[A-Za-z0-9_-][A-Za-z0-9_.-]{0,99}')
TOPICS={
 'web':'accessibility testing','desktop':'desktop testing','mobile':'mobile accessibility',
 'backend':'backend observability','api':'openapi testing','database':'sql profiler',
 'ai':'agent evaluation','automation':'workflow automation','windows':'windows performance',
 'linux':'linux observability','devops':'build cache','security':'dependency audit',
 'performance':'web performance','design':'design tokens'}
PACKAGES=('next','react','react-dom','eslint','typescript')
LIMITS={'daily':(12,90),'weekly':(40,120),'monthly':(40,120)}
def stamp():return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
def nums(s):
    if not isinstance(s,str) or not re.fullmatch(r'\d{1,6}(?:\.\d{1,6}){2,3}',s):return None
    return tuple(map(int,s.split('.')))
def version_match(v,expr):
    """Supported stable triples, stable targets with beta/canary bounds. Other syntax stays unknown."""
    val=nums(v)
    if not val or len(val)!=3:return None
    parts=expr.split(',')
    results=[]
    for part in parts:
        m=re.fullmatch(r'\s*(<=|>=|=|<|>)?\s*(\d+\.\d+(?:\.\d+)?)(-(?:beta|canary)\.\d+)?\s*',part)
        if not m:return None
        bound=m[2]
        if bound.count('.')==1:
            if m[1]!='>=' or m[3]:return None
            bound+='.0'
        if not nums(bound):return None
        n=nums(bound)+(0 if m[3] else 1,)
        value=val+(1,)
        results.append({'<':value<n,'>':value>n,'<=':value<=n,'>=':value>=n,'=':value==n}[m[1] or '='])
    return all(results)
def tag(s):
    return s if isinstance(s,str) and re.fullmatch(r'[a-zA-Z0-9@._/+:-]{1,110}',s) else None
def advisory(data,pkg):
    if not isinstance(data,list):raise ValueError('format')
    out=[]
    for a in data:
        gh=a['ghsa_id']
        if not re.fullmatch('GHSA-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{4}',gh):raise ValueError('id')
        if a.get('withdrawn_at'):continue
        for x in a['vulnerabilities']:
            if x['package']['name']!=pkg or x['package']['ecosystem'].lower()!='npm':continue
            expr=x.get('vulnerable_version_range') or ''
            fixed=x.get('first_patched_version')
            if isinstance(fixed,dict):fixed=fixed.get('identifier')
            out.append(dict(id=gh,severity=tag(a['severity']),affected=expr if re.fullmatch(r'[0-9 <>=.,|*+a-z-]{1,170}',expr) else '?',fix=tag(fixed),date=tag(a['updated_at']),url='https://github.com/advisories/'+gh))
    return out
def repo_row(x):
    if not REPO.fullmatch(x['full_name']) or '..' in x['full_name']:raise ValueError('repository')
    return dict(repo=x['full_name'],license=tag((x.get('license') or {}).get('spdx_id')),stars=int(x['stargazers_count']),pushed=tag(x['pushed_at']),archived=x['archived'],language=tag(x.get('language')))
def catalog(b):
    # Parse identifiers, never store or evaluate instructions, HTML or source.
    names=re.findall(rb'(?:https://github\.com/|href="/)([\w.-]+/[\w.-]+)(?:/[\w.-]+)?["/# )]',b)
    ids=sorted({s.decode('ascii') for s in names if REPO.fullmatch(s.decode('ascii')) and b'..' not in s})
    return dict(ids=ids[:25],count=len(ids),sample=research.inspect_bytes(b[:196608]))
class Feed:
    def __init__(self,run,cache,online):
        self.limit,self.seconds=LIMITS[run]
        self.start=time.monotonic()
        self.cache=cache
        self.online=online
        self.trace=[]
        self.calls=0
        self.stop=None
        self.open=request.build_opener(research.NoRedirect()).open
    def fetch(self,url,decode,ttl=86400,raw=False):
        u=parse.urlsplit(url)
        if u.scheme!='https' or u.netloc not in ('api.github.com','registry.npmjs.org','raw.githubusercontent.com','www.skills.sh','developers.openai.com','learn.chatgpt.com','nextjs.org'):raise ValueError('host')
        now=int(time.time())
        old=self.cache.get(url)
        event={'url':url}
        self.trace.append(event)
        if old and 0<=now-old['time']<ttl:
            event['result']='reused'
            return old['data']
        if self.calls>=self.limit or time.monotonic()-self.start>=self.seconds:self.stop=self.stop or 'budget'
        if self.stop or not self.online:
            event['result']=self.stop or 'offline'
            return None
        headers={'User-Agent':'CAES-public-radar','Accept':'application/vnd.github+json' if u.netloc=='api.github.com' else '*/*'}
        if old and old['etag']:headers['If-None-Match']=old['etag']
        req=request.Request(url,headers=headers)
        self.calls+=1
        try:
            with self.open(req,timeout=9) as res:
                left=res.headers.get('X-RateLimit-Remaining')
                if left=='0':
                    self.stop='quota'
                    event['reset']=tag(res.headers.get('X-RateLimit-Reset'))
                buf=res.read(4000001)
                if len(buf)>4000000:raise ValueError('size')
                if 'rel="next"' in res.headers.get('Link',''):event['partial']=True
                etag=res.headers.get('ETag','')
                if not re.fullmatch(r'[!-~]{1,200}',etag):etag=''
                digest=research.digest(buf)
                same=old and old['sha256']==digest
                data=old['data'] if same else decode(buf if raw else json.loads(buf))
                self.cache[url]=dict(data=data,time=now,etag=etag,sha256=digest,partial=event.get('partial',False))
                event['result']='identical' if same else 'fetched'
                return data
        except error.HTTPError as e:
            event['result']=e.code
            if e.code==304 and old:
                old['time']=now
                e.close()
                return old['data']
            if e.code in (403,429):
                self.stop='quota/access'
                event['retry']=tag(e.headers.get('Retry-After') or e.headers.get('X-RateLimit-Reset'))
            if e.code>=500:self.stop='server'
            e.close()
        except (OSError,TimeoutError,error.URLError) as e:
            event['result']=type(e).__name__
            self.stop='network'
        except (ValueError,KeyError,TypeError,AttributeError,IndexError) as e:
            event['result']='invalid:'+type(e).__name__
        return None
def security(feed):
    results={}
    for pkg in PACKAGES:
        url=API+'/advisories?ecosystem=npm&affects='+pkg+'&per_page=100&sort=updated&direction=desc'
        rows=feed.fetch(url,lambda d:advisory(d,pkg),20*3600)
        latest=feed.fetch('https://registry.npmjs.org/'+pkg+'/latest',lambda d:tag(d['version']) if d['name']==pkg else None,20*3600)
        results[pkg]=dict(rows=rows,partial=feed.cache.get(url,{}).get('partial'),latest=latest)
    return results
def history(feed,repo):
    if not REPO.fullmatch(repo) or '..' in repo:raise ValueError('repo')
    base=API+'/repos/'+repo
    def head(d):
        if not re.fullmatch('[a-f0-9]{40}',d['sha']):raise ValueError('sha')
        return d['sha']
    def releases(d):
        return [tag(x['tag_name']) for x in d if not (x['draft'] or x['prerelease'])][:2]
    def notices(d):
        return [{'id':tag(a['ghsa_id']),'severity':tag(a['severity'])} for a in d if not a.get('withdrawn_at')]
    return dict(head=feed.fetch(base+'/commits/HEAD',head,5*86400),
                releases=feed.fetch(base+'/releases?per_page=5',releases,5*86400),
                alerts=feed.fetch(base+'/security-advisories?per_page=20',notices,5*86400))
def search(feed,topic,mode):
    q=research.query(TOPICS[topic],stars=3 if mode=='updated' else 50)
    url=API+'/search/repositories?'+parse.urlencode(dict(q=q,sort=mode,order='desc',per_page=8))
    def reduce(d):
        if d.get('incomplete_results'):raise ValueError('partial search')
        return [repo_row(x) for x in d['items'] if not x['archived'] and not x['fork']]
    return feed.fetch(url,reduce,5*86400)
def catalogs(feed):
    urls=['https://www.skills.sh/','https://raw.githubusercontent.com/sindresorhus/awesome/main/readme.md',
          'https://raw.githubusercontent.com/openai/skills/main/README.md',
          'https://raw.githubusercontent.com/openai/plugins/main/README.md',
          'https://nextjs.org/support-policy']
    return {u:feed.fetch(u,catalog,5*86400,True) for u in urls}

"""Faz 6 | read-only public observations, no installer or task registration."""
import argparse,hashlib,json,os,sys,time,re,datetime as dt
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feeds import (ROOT,API,Feed,PACKAGES,TOPICS,cap,research,history,catalogs,
                   search,security,nums,stamp,version_match,REPO,tag)
HOME=ROOT.parent
PILOT=None
RUNTIME=ROOT/'research/radar'
def check(v,msg):
    if not v:raise ValueError(msg)
def boundary(root,p):
    check(root.is_absolute() and root.resolve()==root and p.is_relative_to(root) and '..' not in p.parts and p.resolve()==p,'boundary')
    while True:
        check(not p.is_symlink() and not p.is_junction() and not (p.exists() and getattr(p.stat(),'st_file_attributes',0)&1024),'reparse')
        if p==root:break
        p=p.parent
def read(p,root=ROOT):
    boundary(root,p)
    check(p.stat().st_size<=16000000,'oversize file')
    return json.loads(p.read_text(encoding='utf-8-sig'))
def digest(p,root=ROOT):
    boundary(root,p)
    return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(data):
    return (json.dumps(data,indent=1,sort_keys=True,ensure_ascii=False)+'\n').encode()
def save(folder,state):
    # One atomic publication, a single previous generation and verified backup.
    boundary(ROOT,folder)
    target=folder/'state.json'
    backup=folder/'previous.json'
    tmp=folder/'writing.tmp'
    for p in (target,backup,tmp):boundary(ROOT,p)
    def replace(p,data):
        with tmp.open('xb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        check(tmp.read_bytes()==data,'write check')
        os.replace(tmp,p)
    check(len(dump(state))<12000000,'storage limit')
    if target.exists():
        previous=target.read_bytes()
        replace(backup,previous)
        check(digest(backup)==digest(target),'backup mismatch')
    replace(target,dump(state))
    check(read(target)==state,'publication mismatch')
def restore(folder,expected):
    target=folder/'state.json'
    backup=folder/'previous.json'
    check(digest(backup)==expected,'backup fingerprint')
    old=read(backup)
    check(old.get('schema')==1,'backup schema')
    save(folder,old)
    check(digest(target)==expected,'restore')
def plugin_changes():
    items=[]
    for entry in read(ROOT/'registry/inventory.json')['plugins']:
        name,market=entry['plugin'].split('@',1)
        old=nums(entry['package'])
        if market!='openai-bundled' or not old or not re.fullmatch('[a-z0-9-]+',name):continue
        root=HOME/'plugins/cache/openai-bundled'/name
        boundary(HOME,root)
        if not root.is_dir():continue
        for f in root.iterdir():
            new=nums(f.name)
            if not new or new<=old:continue
            mf=f/'.codex-plugin/plugin.json'
            boundary(HOME,mf)
            if not mf.is_file():continue
            current=read(mf,HOME)
            if current['name']==name and current.get('version')==f.name:
                items.append(dict(plugin=name,prior=entry['package'],observed=f.name,proof=digest(mf,HOME),active='UNKNOWN'))
    return items
def assessment(r,obs,pins):
    local=r['url'].startswith('local://codex/')
    rec={'id':r['name'],'baseline':r['version'],'retained_state':r['state'],
         'alternatives':r['alternatives'],'value':r.get('scope'),'constraints':r.get('limitations'),
         'test':r.get('tests'),'usage_frequency':None,'lifecycle_change':False}
    if local:
        rel=r['url'].removeprefix('local://codex/')
        intact=pins.get(rel)==r['sha256']==digest(HOME/rel,HOME)
        rec.update(version='local pin',integrity=intact,security='digest only, not a vulnerability scan',
                   compatibility='prior load only' if intact else 'retest',action='retain within scope' if intact else 'BLOCKED')
        return rec
    repo=r['url'].removeprefix('https://github.com/')
    q=obs.get(repo,{})
    release=(q.get('releases') or [None])[0]
    base=nums((r['version'] or '').lstrip('v'))
    latest=nums((release or '').lstrip('v'))
    changed=q.get('head')!=r.get('commit') if q.get('head') else None
    newer=bool(latest and base and latest>base)
    action='compare release' if newer else 'inspect changed HEAD' if changed else 'retain status'
    if r['state'] in ('REJECTED','DEPRECATED'):action='keep excluded'
    if q.get('alerts') is None or not q.get('head') or q.get('releases') is None:action='incomplete review'
    if q.get('alerts'):action='security review'
    rec.update(repo=repo,latest=release,head=q.get('head'),head_changed=changed,newer=newer,
               security=q.get('alerts'),compatibility='retest required' if changed or newer else 'no new functional test',action=action)
    return rec
def knowledge(day,changes=(),revoked=(),different=False):
    out=[]
    verified=read(ROOT/'registry/radar-policy.json')['verified']
    for p in sorted((ROOT/'knowledge').glob('20??-??-??-*.md')):
        age=(day-dt.date.fromisoformat(p.name[:10])).days
        high=any(t in p.name for t in ('migration','acceptance','security','discovery','radar'))
        ttl=7 if high else 30
        body=digest(p)
        cause=[]
        if age>=ttl or age<0:cause.append('date')
        if p.name in changes:cause.append('new evidence')
        if different and ('discovery' in p.name or 'profile' in p.name):cause.append('profile changed')
        text=p.read_text(encoding='utf8')
        status='REVOKED' if body in revoked else 'RECHECK' if cause else 'REUSABLE' if 'VERIFIED' in text and 'HYPOTHESIS' not in text and p.name in verified and verified[p.name]==body else 'REVIEW'
        out.append(dict(file=p.name,sha256=body,ttl=ttl,age=age,status=status,reason=cause))
    return out
def project(sec):
    raise ValueError('Project access not delegated to portable installs')
def proposal(x,obs,topic,issues=None,meta=None):
    repo=x['repo']
    old=research.WEIGHTS
    ratings={'popularity':3 if x['stars']>=500 else 1}
    if obs.get('head') and obs.get('releases'):ratings['maintenance']=3
    return dict(name=repo,url='https://github.com/'+repo,state='DISCOVERED',topic=topic,
        version=(obs.get('releases') or [None])[0],commit=obs.get('head'),source=x,
        reason=TOPICS[topic],problem='repeatable browser accessibility checks' if topic=='web' else TOPICS[topic],
        advantage='evaluate automated rule coverage beyond keyboard checks' if topic=='web' else 'compare against local provider before selection',
        limitations='keyword match only, relevance and integration unverified',security=obs.get('alerts'),
        license=x['license'],dependencies=meta or 'UNKNOWN',issues_sample=issues,
        tests='no package run',expected_value='measure additional valid findings and time saved on a synthetic case',
        installation='after review and approval only, disposable pinned isolated copy, inspect dependencies first',
        rollback='discard isolated copy, no changes to active provider',permissions='separate approval required for execution, install, network and persistence',
        grades={k:ratings.get(k) for k in old},review=research.score(ratings),approved=False,reviewed=False)

def plugins(feed):
    url=API+'/repos/openai/plugins/git/trees/main?recursive=1'
    def index(data):
        if data.get('truncated'):raise ValueError('incomplete catalog')
        files=[r for r in data['tree'] if r['type']=='blob' and re.fullmatch(r'[\w./-]{1,200}',r['path']) and '..' not in r['path']]
        return {'sha':tag(data['sha']),'plugins':sorted(x['path'] for x in files if x['path'].endswith('.codex-plugin/plugin.json'))[:150],
                'skills':sorted(x['path'] for x in files if x['path'].endswith('/SKILL.md'))[:250]}
    return feed.fetch(url,index,5*86400)

def weekly(feed,topic,queue,known):
    listings={m:search(feed,topic,m) for m in ('stars','updated')}
    dirs=catalogs(feed)
    tree=plugins(feed)
    added=[]
    for mode,group in listings.items():
        if not group:continue
        # Do not reconsider the same window. New search pages may yield new names.
        batch=hashlib.sha256(dump(group)).hexdigest()
        if any(v.get('batch')==batch for v in queue.values()):continue
        selected=group
        for x in selected:
            repo=x['repo']
            if repo.lower() in known or any(n.lower()==repo.lower() and n!=repo for n in queue) or (mode=='updated' and x['stars']>300):continue
            if repo in queue and queue[repo]['source']['pushed']==x['pushed']:
                continue
            if feed.stop:break
            obj=history(feed,repo)
            issues=feed.fetch(API+'/repos/'+repo+'/issues?state=open&per_page=5',
                lambda a:[int(i['number']) for i in a if 'pull_request' not in i],5*86400)
            u=research.RAW+'/'+repo+'/'+str(obj['head'])+'/package.json'
            info=feed.cache.get(u,{}).get('data')
            if not obj['head'] or obj.get('alerts') is None or obj.get('releases') is None or issues is None:break
            new=proposal(x,obj,topic,issues,info if info and info.get('version') else None)
            new['batch']=batch
            if repo not in queue:queue[repo]=new
            elif queue[repo]['commit']!=obj['head']:queue[repo]['pending_revision']=obj['head']
            added.append(repo)
            break
    return dict(topic=topic,openai=tree,queries=listings,analyzed=added,
                catalogs={k:(v and {'references':v['count'],'sample':v['ids'][:10],'digest':v['sample']['sha256_of_sample']}) for k,v in dirs.items()})
def cycle(state,kind,online=False,pilot=False,topic=None):
    base=read(ROOT/'registry/capabilities.json')['entries']
    check(cap.audit(base)>=23,'inventory')
    pins=read(ROOT/'benchmarks/phase3/acceptance.json')['release_digests']
    reg=read(ROOT/'registry/radar-policy.json')
    before=state.get('last',{}).get(kind,{})
    cache=state.setdefault('cache',{})
    queue=state.setdefault('queue',{})
    feed=Feed(kind,cache,online)
    if state.get('cooldown',0)>time.time():feed.stop='cooldown'
    today=dt.date.today()
    obs=state.setdefault('observations',{})
    result={}
    if kind=='daily':
        sec=security(feed)
        result['coverage']={k:{'latest':v['latest'],'ranges':len(v['rows']) if v['rows'] is not None else None,'partial':v['partial']} for k,v in sec.items()}
        if pilot:result['pilot']=project(sec)
        result['critical']={k:sorted(set(x['id'] for x in v['rows'] or [] if x['severity']=='critical')) for k,v in sec.items()}
    else:
        repos=[r['url'].split('github.com/')[1] for r in base if r['url'].startswith('https://github.com/')]
        if kind=='weekly':
            idx=(today.toordinal()//7)%len(TOPICS)
            result['discovery']=weekly(feed,topic or list(TOPICS)[idx],queue,{n.casefold() for n in repos})
            result['plugins']=plugin_changes()
            catalog_names=['openai/plugins','openai/skills','sindresorhus/awesome']
            rest=[x for x in repos if x not in catalog_names]
            offset=(today.toordinal()//7*6)%len(rest)
            repos=catalog_names+(rest+rest)[offset:offset+6]
            if pilot:
                result['opportunities']=reg['delivery']+reg['opportunities']
        for name in repos:
            if feed.stop:
                obs[name]={}
                continue
            obs[name]=history(feed,name)
        result['reviews']=[assessment(r,obs,pins) for r in base]
        result['overlap']=reg['overlap']
        result['reviewed_now']=repos
        result['prior_evidence']=[x for x in obs if x not in repos]
        result['cost_summary']={'runs':len(state.get('history',[])),'calls':sum(x['requests'] for x in state.get('history',[])),'reused':sum(x['reuse'] for x in state.get('history',[])),'model_calls':0} if kind=='monthly' else None
        changed=(digest(HOME/'config.toml',HOME) if (HOME/'config.toml').exists() else hashlib.sha256(b'').hexdigest())!=read(ROOT/'benchmarks/phase3/global.json')['config_sha256']
        flagged=set(reg['recheck'])
        daily=state.get('last',{}).get('daily',{}).get('data',{}).get('coverage',{})
        if daily.get('next',{}).get('latest')!='16.5.1':flagged.add('2026-12-13-next-migration.md')
        if result.get('plugins'):flagged.add('2026-12-12-codex-discovery.md')
        result['knowledge']=knowledge(today,flagged,reg['withdrawn_sha256'],changed)
        result['due']=list(cap.due(base,today))
    if feed.stop in ('quota/access','quota','network','server'):
        now=int(time.time())
        wait=max([3600]+[int(x.get('retry') or x.get('reset')) for x in feed.trace if str(x.get('retry') or x.get('reset')).isdigit()])
        state['cooldown']=wait if wait>now else now+wait
    incomplete=[e for e in feed.trace if e['result'] not in ('fetched','identical','reused',304) or (cache.get(e['url'],{}).get('partial') and 'advisories' in e['url'])]
    if kind=='daily' and pilot and any(pkg['unknown'] for group in result['pilot'].values() for pkg in group.values()):incomplete.append({'result':'unknown ranges'})
    if kind=='daily' and any(v['rows'] is None or not v['latest'] for v in sec.values()):incomplete.append({'result':'coverage'})
    payload={k:v for k,v in result.items() if k!='discovery'}
    if 'discovery' in result:payload['discovery']={k:v for k,v in result['discovery'].items() if k!='analyzed'}
    fingerprint=hashlib.sha256(dump({k:v for k,v in payload.items() if k!='cost_summary'})).hexdigest()
    same=before.get('fingerprint')==fingerprint
    run=dict(at=stamp(),sampled_pages=sum(1 for e in feed.trace if cache.get(e['url'],{}).get('partial')),kind=kind,fingerprint=fingerprint,changed=not same,requests=feed.calls,stop=feed.stop,
             status='INCOMPLETE' if incomplete or feed.stop else 'OBSERVED',trace=feed.trace,issues=incomplete,
             reuse=sum(1 for e in feed.trace if e['result'] in ('reused',304,'identical')),model_calls=0,
             analyzed=result.get('discovery',{}).get('analyzed',[]),duration_s=round(time.monotonic()-feed.start,3))
    state.setdefault('last',{})[kind]=dict(fingerprint=fingerprint,data=payload,run=run)
    state['history']=(state.get('history',[])+[{k:v for k,v in run.items() if k not in ('issues','trace')}])[-36:]
    # Keep bounded cache and a finite review queue. No silent eviction of proposals.
    check(len(queue)<=60,'manual queue review required')
    if len(cache)>240:
        state['cache']=dict(sorted(cache.items(),key=lambda x:x[1]['time'])[-240:])
    return run
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('kind',choices=['daily','weekly','monthly','status','restore'])
    parser.add_argument('--public',action='store_true')
    parser.add_argument('--pilot',action='store_true')
    parser.add_argument('--save',action='store_true')
    parser.add_argument('--topic',choices=TOPICS)
    parser.add_argument('--backup-sha')
    a=parser.parse_args()
    boundary(ROOT,RUNTIME)
    f=RUNTIME/'state.json'
    if a.kind=='status':
        state=read(f)
        print(json.dumps({'queue':list(state['queue']),'recent':state['history'][-5:]},indent=1))
        return
    lock=RUNTIME/'busy.lock'
    boundary(ROOT,lock)
    with lock.open('x') as w:
        try:
            if a.kind=='restore':
                check(a.save and a.backup_sha,'requires explicit fingerprint and --save')
                restore(RUNTIME,a.backup_sha)
                return
            state=read(f)
            run=cycle(state,a.kind,a.public,a.pilot,a.topic)
            if a.save:save(RUNTIME,state)
            if run['changed']:
                data=state['last'][a.kind]['data']
                run['report']={'critical_feed':data.get('critical'),'local_matches':{scope:{name:len(p['matched']) for name,p in group.items()} for scope,group in data.get('pilot',{}).items()},'actions':[(x['id'],x['action']) for x in data.get('reviews',[]) if x['action'] not in ('retain status','retain within scope')],'pending_knowledge':[x['file'] for x in data.get('knowledge',[]) if x['status']!='REUSABLE']}
            print(json.dumps(run,indent=1))
            if run['status']=='INCOMPLETE':sys.exit(2)
        finally:
            w.close()
            lock.unlink()
if __name__=='__main__':main()

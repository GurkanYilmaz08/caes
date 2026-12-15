"""CAES 1.4 operator entry point. Offline and read only by default."""
from pathlib import Path
import hashlib,datetime as dt,json,sys,subprocess,os,shutil,re,argparse,tomllib
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'operations'))
sys.path.insert(0,str(ROOT/'scripts/phase6'))
import radar as r
sys.path.insert(0,str(ROOT/'scripts'))
import strategy as st
def get(name,default=None):
    p=ROOT/name
    return r.read(p) if p.exists() else default
def profile():
    receipt=get('operations/receipt.json')
    return Path(receipt['home']) if receipt else Path.home()/'.codex'
def checkfiles():
    receipt=get('operations/receipt.json')
    if receipt:
        h=profile()
        return [key for key,entry in receipt['files'].items() if not matches((h if key.startswith('profile/') else ROOT),key.split('/',1)[1],entry['sha'])]
    f=ROOT/'reports/files.sha256'
    rows={s[66:]:s[:64] for s in f.read_text().splitlines()}
    if not rows:raise ValueError('empty inventory')
    return [name for name,v in rows.items() if not matches(ROOT,name,v)]
def matches(root,name,v):
    try:return r.digest(root/name,root)==v
    except (OSError,ValueError):return False
def schedules():
    if not (ROOT/'operations/owned.json').exists():return 'NOT_REGISTERED'
    ps=shutil.which('pwsh')
    if os.name!='nt' or not ps:return 'UNKNOWN'
    p=subprocess.run([ps,'-NoProfile','-NonInteractive','-File',str(ROOT/'operations/windows.ps1'),'-Mode','status'],capture_output=True,timeout=25)
    return json.loads(p.stdout) if p.returncode==0 else 'UNKNOWN'
def health(deep,net):
    state=get('research/radar/state.json',{})
    h=profile()
    pins=get('benchmarks/phase3/acceptance.json')['release_digests']
    checks={f:matches(h,f,s) for f,s in pins.items()}
    cur=dt.datetime.now(dt.timezone.utc)
    last=state.get('last',{})
    sec=last.get('daily',{})
    records=[r.read(f) for f in sorted((ROOT/'reports/operations').glob('run-*.json'))]
    good=[x for x in records if x['status']=='OBSERVED']
    pending=get('reports/operations/SECURITY.json',{})
    fresh=st.fresh(state,pending,cur,r.PACKAGES)
    method=st.lesson(r,dt.date.today(),get('registry/radar-policy.json'))
    notes=[method,st.lesson(r,dt.date.today(),get('registry/radar-policy.json'),'journey-v1.md')]
    notes+=r.knowledge(cur.date(),get('registry/radar-policy.json')['recheck'],get('registry/radar-policy.json')['withdrawn_sha256'],different=(h/'config.toml').exists() and r.digest(h/'config.toml',h)!=get('benchmarks/phase3/global.json')['config_sha256'])
    inventory=get('registry/capabilities.json')['entries']
    problems=checkfiles() if deep else None
    out={'priority_security':pending.get('new','NO WATCH REPORT') if fresh else 'UNKNOWN - refresh needed',
        'critical_public_feed':{k:len(v) for k,v in sec.get('data',{}).get('critical',{}).items()} if fresh else None,
        'opportunities':st.brief(r,state,pending,get('registry/radar-policy.json'),None,None,cur)['HOLD'],
        'security_cache':'FRESH' if fresh else 'STALE_OR_INCOMPLETE','project_impact':'NOT_ASSESSED',
        'version':(get('operations/receipt.json') or {}).get('version', st.VERSION),'release_base':'1.4.0','core':'1.1','python':sys.version.split()[0],
        'instructions':checks.get('AGENTS.md',False),'skills':sum(ok for k,ok in checks.items() if k.startswith('skills/')),
        'agents':sum(ok for k,ok in checks.items() if k.startswith('agents/')),'pinned':sum(checks.values()),
        'registry':r.cap.audit(inventory),'categories':len(r.cap.CATS),'pending_candidates':list(state.get('queue',{})),
        'engine':r.research.route('complex',[],[],True)['action'],'knowledge':{x['file']:x['status'] for x in notes},
        'last_success':{k:next((x['at'] for x in reversed(good) if x['kind']==k),None) for k in ('daily','weekly','monthly')},
        'failed_or_incomplete':[x['at'] for x in records if x['status']!='OBSERVED'],
        'profile_config':'UNCHANGED' if (h/'config.toml').exists() and matches(h,'config.toml',get('operations/baseline.json',get('benchmarks/phase3/global.json')).get('config_sha256')) else 'REVIEW_OR_ABSENT',
        'network':'recent HTTP response' if any(x.get('responses') and (cur-dt.datetime.fromisoformat(x['at'])).total_seconds()<86400 for x in good) else 'UNKNOWN',
        'api_quota':next((x['remaining'] for x in reversed(good) if x.get('remaining')),'UNKNOWN'),
        'integrity_failures':problems,'schedule':schedules() if deep else get('operations/window.json',{}).get('end','NOT_REGISTERED'),
        'recovery':{'previous_state':(ROOT/'research/radar/previous.json').is_file(),'release_backup':(ROOT/'backups/phase7/reports/files.sha256.bak').is_file(),'managed_profile':(ROOT/'operations/receipt.json').is_file(),'local_backups':len(list(((h/'caes-local-recovery') if (ROOT/'operations/receipt.json').exists() else (ROOT/'backups')).glob('managed-*.json')))}}
    if net:
        f=r.Feed('daily',{},True)
        limits=f.fetch(r.API+'/rate_limit',lambda x:{k:x['resources'][k]['remaining'] for k in ('core','search')})
        out.update(network='reachable' if limits else 'UNKNOWN',api_quota=limits or 'UNKNOWN')
    return out
def main():
    p=argparse.ArgumentParser(allow_abbrev=False)
    p.add_argument('command',choices='status doctor inventory brief journey product origin radar security candidates review knowledge schedule backup verify restore update uninstall'.split())
    p.add_argument('--topic',choices=r.TOPICS)
    p.add_argument('--public',action='store_true')
    p.add_argument('--save',action='store_true')
    p.add_argument('--apply',action='store_true')
    p.add_argument('--file',type=Path)
    p.add_argument('--sha')
    p.add_argument('--terms',help='Short reviewed public method words. Offline preview only.')
    p.add_argument('--origin')
    p.add_argument('--routes',nargs='+')
    p.add_argument('--allow-prerelease',action='store_true',help='Permit this reviewed prerelease update only.')
    a=p.parse_args()
    if a.allow_prerelease and (a.command!='update' or not a.file):
        p.error('--allow-prerelease requires update --file')
    if a.terms and a.command!='brief':p.error('--terms requires brief')
    if a.command in ('origin','brief') and (a.public or a.save or a.apply or a.file or a.sha):
        p.error('offline read-only commands')
    if a.command in ('product','journey'):
        if a.public or a.apply or a.file or a.sha or (a.save and (not a.topic or a.command!='product')):
            p.error('offline only, save requires product and topic')
        try:
            raw=sys.stdin.buffer.read(1000001)
            if len(raw)>1000000:raise ValueError()
            def unique(pairs):
                obj=dict(pairs)
                if len(obj)!=len(pairs):raise ValueError()
                return obj
            data=json.loads(raw,object_pairs_hook=unique)
            out=st.product(data) if a.command=='product' else st.journey(data)
            if a.save:out['report']=st.record(r,a.topic,out,dt.datetime.now(dt.timezone.utc))
        except (ValueError,TypeError,KeyError,AttributeError,IndexError,RecursionError):
            p.error('invalid evidence')
        print(json.dumps(out,ensure_ascii=False))
        if a.command=='product':return int(out['gate']!='CHECKED_SCOPE')
        return int(bool(out['gaps'] or out['unknown'] or out.get('review')))
    if a.command=='origin':
        try:
            raw=sys.stdin.buffer.read(8000001)
            if len(raw)>8000000:raise ValueError()
            out=st.origin(json.loads(raw),a.origin,a.routes)
        except (ValueError,KeyError,TypeError,AttributeError,RecursionError,IndexError):
            p.error('invalid origin evidence, origin or route contract')
        print(json.dumps(out,ensure_ascii=False))
        return int(bool(out['failures']))
    cmd=a.command
    state=get('research/radar/state.json',{})
    q=state.get('queue',{})
    code=0
    if cmd in ('radar','security','review'):
        args=[sys.executable,'-I','-B',str(ROOT/'scripts/phase6/radar.py'),dict(radar='weekly',security='daily',review='monthly')[cmd]]
        if a.public:args+=['--public']
        if a.save:args+=['--save']
        if a.topic:args+=['--topic',a.topic]
        return subprocess.call(args,cwd=ROOT)
    if cmd=='brief':
        try:
            out=st.brief(r,state,get('reports/operations/SECURITY.json',{}),get('registry/radar-policy.json'),
                         a.topic,a.terms,dt.datetime.now(dt.timezone(dt.timedelta(hours=3))))
        except ValueError:p.error('invalid input or public keywords')
        print(json.dumps(out,ensure_ascii=False,separators=(',',':')))
        return 0
    if cmd=='schedule':out=schedules()
    elif cmd=='inventory':out={'registered':[(x['name'],x['version'],x['state']) for x in get('registry/capabilities.json')['entries']],'candidates':list(q)}
    elif cmd=='knowledge':
        policy=get('registry/radar-policy.json')
        out=r.knowledge(dt.date.today(),set(policy['recheck'])|{'2026-12-13-profile-acceptance.md'},policy['withdrawn_sha256'])
        out.extend(st.lesson(r,dt.date.today(),policy,n) for n in (st.NOTE,'journey-v1.md'))
    elif cmd=='candidates':
        out=[{k:x.get(k) for k in ('name','topic','version','url','commit','reason','license','state','limitations','tests','security','review')} for x in q.values() if not a.topic or x['topic']==a.topic]
    elif cmd in ('status','doctor','verify'):
        out=health(cmd!='status',a.public)
        if cmd=='verify':
            out['checks']={}
            for file in ['scripts/test_phase3.py','scripts/phase4/test_capability.py','operations/replay6.py','operations/selftest.py','scripts/test_strategy.py']:
                if (ROOT/file).exists():
                    if out['integrity_failures']:break
                    result=subprocess.run([sys.executable,'-B','-I',str(ROOT/file)],capture_output=True,timeout=60,cwd=ROOT)
                    out['checks'][file]=result.returncode
                    if result.returncode:code=1
        if out['integrity_failures'] or out['pinned']!=12 or out['schedule']=='UNKNOWN':code=1
        if isinstance(out['schedule'],list) and (len(out['schedule'])!=3 or not all(t.get('owned') for t in out['schedule'])):code=1
        if a.save:
            f=ROOT/'reports'/('health-'+dt.datetime.now().strftime('%Y%m%d-%H%M%S')+'.json')
            r.boundary(ROOT,f)
            with f.open('x',encoding='utf8') as w:json.dump(out,w,indent=2,ensure_ascii=False)
    else:
        import lifecycle as lc
        out=lc.manage(ROOT,cmd,a)
    print(json.dumps(out,indent=2,ensure_ascii=False))
    return code
if __name__=='__main__':sys.exit(main())

"""CAES file transactions. Explicit --apply, checked relative paths, no config writes."""
from pathlib import Path
import base64,datetime,json,hashlib,sys,os,shutil,tomllib,re,tempfile
def need(v,m):
    if not v:raise ValueError(m)
# SemVer 2.0.0. Compare digit counts before text to avoid integer size limits.
_VERSION = re.compile(
    r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)'
    r'(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?'
    r'(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?'
)


def version_key(value):
    """Build identifiers never participate in precedence."""
    match = _VERSION.fullmatch(value) if isinstance(value, str) else None
    need(match is not None, 'invalid SemVer')
    major, minor, patch, preview = match.groups()
    core = tuple((len(n), n) for n in (major, minor, patch))
    order = []
    if preview is not None:
        for part in preview.split('.'):
            if part.isdigit():
                need(len(part) == 1 or part[0] != '0', 'leading zero in prerelease')
                order.append((0, len(part), part))
            else:
                order.append((1, part))
    return core, preview is None, tuple(order)


def check_update(current, candidate, allow_prerelease=False):
    new = version_key(candidate)
    need(new > version_key(current), 'update requires higher SemVer precedence')
    need(new[1] or allow_prerelease is True,
         'prerelease requires explicit --allow-prerelease for this update')


def checked(p):
    p=p.absolute()
    need(p.resolve()==p and '..' not in p.parts,'boundary')
    for x in (p,*p.parents):
        need(not x.is_symlink() and not x.is_junction() and not (x.exists() and getattr(x.stat(),'st_file_attributes',0)&1024),'link')
    if p.is_file():need(p.stat().st_nlink==1,'hard link')
    return p
def child(root,key):
    need(re.fullmatch(r'[\w./-]+',key) and not any(x in ('','.','..') or x.endswith('.') for x in key.split('/')),'key')
    return checked(root/key)
def H(b):return hashlib.sha256(b).hexdigest()
def raw(p):return checked(p).read_bytes() if p.exists() else None
def obj(p):return json.loads(raw(p))
def J(o):return (json.dumps(o,ensure_ascii=False,indent=1)+'\n').encode()
def enc(b):return base64.b64encode(b).decode() if b is not None else None
def dec(s):return base64.b64decode(s,validate=True) if s is not None else None
def atomic(p,b):
    checked(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    if b is None:
        if p.is_file():p.unlink()
        return
    fd,tmp=tempfile.mkstemp(dir=p.parent)
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(b)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp,p)
    finally:
        if Path(tmp).exists():Path(tmp).unlink()
def txn(plan,fail=0):
    done=[]
    try:
        for p,(old,b) in plan.items():
            need(raw(p)==old,'simultaneous edit')
            if old==b:continue
            atomic(p,b)
            done.append((p,old,b))
            need(raw(p)==b,'publication')
            if fail and len(done)==fail:raise RuntimeError('injected')
    except BaseException:
        for p,old,b in reversed(done):
            need(raw(p)==b,'rollback collision')
            atomic(p,old)
        raise
def dest(root,home,k):
    side,key=k.split('/',1)
    if side=='profile':
        need(key=='AGENTS.md' or re.fullmatch('agents/caes_[a-z_]+[.]toml|skills/caes-[a-z-]+/SKILL[.]md',key),'scope')
        return child(home,key)
    need(side=='central' and (key=='caes.py' or key.startswith(('operations/','registry/','scripts/','playbooks/','research/','knowledge/','benchmarks/'))),'scope')
    return child(root,key)
def package(pkg):
    index=obj(pkg/'MANIFEST.json')
    need(index['format']==1,'schema')
    version_key(index.get('version'))
    data={}
    for k,v in index['files'].items():
        b=raw(child(pkg,k))
        need(H(b)==v['sha256'],'integrity '+k)
        key=v.get('target')
        if key:
            need(key.lower() not in {n.lower() for n in data},'collision')
            data[key]=b
    return index,data
def stamp():return datetime.datetime.now().strftime('%Y%m%d%H%M%S%f')
def install(pkg,home,apply=False,fail=0,upgrade=False,allow_prerelease=False):
    need(sys.version_info>=(3,12) and shutil.which('codex') and shutil.which('git'),'requires Python 3.12+, Codex CLI and Git')
    import subprocess
    versions={}
    with tempfile.TemporaryDirectory(prefix='caes-preflight-') as tmp:
        probe=dict(os.environ,CODEX_HOME=tmp)
        for exe in ['codex','git']:
            result=subprocess.run([shutil.which(exe),'--version'],cwd=tmp,env=probe,capture_output=True,timeout=15)
            m=re.search(rb'\b(\d+)\.(\d+)\.(\d+)',result.stdout)
            need(result.returncode==0 and m,'version probe '+exe)
            versions[exe]=m[0].decode()
    need(tuple(map(int,versions['codex'].split('.')))>=(0,177,3),'older CLI not qualified for this profile')
    home=checked(home.absolute())
    root=checked(home/'caes')
    need(not any(c in str(root) for c in ('\r','\n',chr(96))), 'unsafe location')
    cfg=checked(home/'config.toml')
    if cfg.exists():tomllib.loads(raw(cfg).decode('utf-8-sig'))
    need(not (home/'AGENTS.override.md').exists(),'review override')
    ix,data=package(pkg)
    receipt=checked(root/'operations/receipt.json')
    prior=obj(receipt) if receipt.exists() else {}
    sig=H(raw(pkg/'MANIFEST.json'))
    if prior:
        need(home==Path(prior['home']),'home')
        for k,v in prior['files'].items():need(H(raw(dest(root,home,k)) or b'')==v['sha'],'managed file changed '+k)
        if prior['version']==ix['version']:
            need(prior['manifest']==sig,'version collision')
            return {'status':'ALREADY_INSTALLED','changes':0}
        need(upgrade and set(data)==set(prior['files']),'review update')
        check_update(prior['version'], ix['version'], allow_prerelease)
    else:
        need(not upgrade and (not root.exists() or not any(x.is_file() for x in root.rglob('*'))),'nonempty destination')
    pins={}
    records={}
    plan={}
    for k,b in data.items():
        p=dest(root,home,k)
        old=raw(p)
        before=dec(prior['files'][k]['original']) if prior else old
        if k.startswith('profile/'):
            b=b.replace(b'{{CAES_ROOT}}',str(root).encode())
            if k=='profile/AGENTS.md' and before is not None:
                need(b'caes' not in before.lower() and len(before)+len(b)<31000,'existing instructions require review')
                before.decode('utf-8-sig')
                b=before+b'\n\n'+b
            else:need(before is None,'existing profile file '+k)
            if '/skills/' in k:
                need(not (home.parent/'.agents'/k.removeprefix('profile/')).exists(),'duplicate skill')
            pins[k.split('/',1)[1]]=H(b)
        else:need(before is None,'unmanaged central file')
        records[k]={'original':enc(before),'sha':H(b)}
        plan[p]=(old,b)
    need(len(pins)==12 and len(data)>=25,'profile set')
    def patch(k,b):
        p=dest(root,home,k)
        plan[p]=(plan[p][0],b)
        records[k]['sha']=H(b)
    patch('central/benchmarks/phase3/acceptance.json',J({'release_digests':pins}))
    patch('central/benchmarks/phase3/global.json',J({'config_sha256':H(raw(cfg) or b'')}))
    k='central/registry/capabilities.json'
    cap=json.loads(data[k])
    for row in cap['entries']:
        if row['url'].startswith('local://codex/'):
            row['sha256']=pins[row['url'].split('codex/')[1]]
    patch(k,J(cap))
    plan[receipt]=(raw(receipt),J({'version':ix['version'],'home':str(home),'files':records,'manifest':sig}))
    if not prior:
        plan[checked(root/'research/radar/state.json')]=(None,J({'schema':1,'queue':{},'cache':{},'last':{},'history':[]}))
    result=dict(version=ix['version'],tools=versions,changes=len(plan),profile=len(pins),existing_config=cfg.exists(),merge=bool(records['profile/AGENTS.md']['original']),python=sys.version.split()[0],platform=sys.platform)
    if not apply:
        result['managed_paths']=sorted(records)
        result['append_instructions']=data['profile/AGENTS.md'].decode().replace('{{CAES_ROOT}}',str(root))
        return dict(result,status='PREVIEW')
    need(not (root/'research/radar/busy.lock').exists(),'busy')
    backup=checked(home/'caes-local-recovery'/('before-'+stamp()+'.json'))
    image=J({p.relative_to(home).as_posix():enc(v) for p,(v,b) in plan.items()})
    atomic(backup,image)
    need(raw(backup)==image,'backup')
    txn(plan,fail)
    return dict(result,status='INSTALLED',backup_digest=H(image))

def manage(root,cmd,args):
    receipt=checked(root/'operations/receipt.json')
    info=obj(receipt) if receipt.exists() else None
    home=checked(root.parent) if info else checked(Path.home()/'.codex')
    if info:need(str(home)==info['home'] and root==home/'caes','receipt')
    paths={k:dest(root,home,k) for k in info['files']} if info else {}
    if not info:
        for n in ('scripts/strategy.py','scripts/test_strategy.py','knowledge/origin-v1.md','knowledge/journey-v1.md','playbooks/orchestration.md','playbooks/verification.md','caes.py','operations/lifecycle.py','operations/period.py','operations/windows.ps1','playbooks/research.md','registry/capabilities.json','registry/radar-policy.json','scripts/phase6/radar.py','scripts/phase6/feeds.py','scripts/research.py','scripts/phase4/capability.py'):
            paths['central/'+n]=child(root,n)
        for n in obj(root/'benchmarks/phase3/acceptance.json')['release_digests']:
            paths['profile/'+n]=dest(root,home,'profile/'+n)
    for n in ('research/radar/state.json','research/radar/previous.json'):
        p=child(root,n)
        if p.exists():paths['central/'+n]=p
    need(not (root/'research/radar/busy.lock').exists(),'busy')
    if cmd=='update':
        if not args.file:return {'status':'preview only','version':info['version'] if info else 'UNKNOWN','requires':'local verified bundle with --file and --sha'}
        need(info and H(raw(args.file/'MANIFEST.json'))==args.sha,'managed install and external manifest digest required')
        return install(args.file,home,args.apply,upgrade=True,allow_prerelease=args.allow_prerelease)
    if cmd=='backup':
        items={k:enc(raw(p)) for k,p in paths.items()}
        # Recovery schema identifier, independent of package precedence.
        body=J({'version':'1.4.0','files':items})
        directory=home/'caes-local-recovery' if info else root/'backups'
        dst=checked(directory/('managed-'+stamp()+'.json'))
        if args.apply:
            atomic(dst,body)
            need(raw(dst)==body,'backup')
        return {'status':'SAVED' if args.apply else 'PREVIEW','sha256':H(body),'file':str(dst),'files':len(items)}
    need(not (root/'operations/owned.json').exists(),'stop and review scheduled deployment first')
    plan={}
    if cmd=='restore':
        need(args.file and args.sha and H(raw(args.file))==args.sha,'backup digest required')
        image=obj(args.file)
        need(image['version']=='1.4.0' and set(image['files'])==set(paths),'backup set')
        for k,v in image['files'].items():
            new=dec(v)
            need(new is not None,'no delete')
            if info and k in info['files']:need(H(new)==info['files'][k]['sha'],'other release')
            plan[paths[k]]=(raw(paths[k]),new)
    if cmd=='uninstall':
        need(info,'legacy core protected, follow separate retirement procedure')
        for k,v in info['files'].items():
            b=raw(paths[k])
            need(b is not None and H(b)==v['sha'],'user change '+k)
            plan[paths[k]]=(b,dec(v['original']))
        for n in ('research/radar/state.json','research/radar/previous.json'):
            f=child(root,n)
            if f.is_file() and obj(f).get('schema')==1:plan[f]=(raw(f),None)
        plan[receipt]=(raw(receipt),None)
    if args.apply:
        safety=checked(home/'caes-local-recovery'/('before-'+cmd+'-'+stamp()+'.json'))
        image=J({p.relative_to(home).as_posix():enc(old) for p,(old,b) in plan.items()})
        atomic(safety,image)
        need(raw(safety)==image,'safety')
        txn(plan)
    return {'status':cmd.upper() if args.apply else 'PREVIEW','changes':sum(old!=b for old,b in plan.values())}

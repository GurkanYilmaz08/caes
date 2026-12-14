"""CAES 1.4 Windows user-session controller. No credentials or model invocation."""
import sys,json,datetime as dt,time,os,hashlib
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
LOG=BASE/'reports/operations'
STATE=BASE/'research/radar'
SPEC=BASE/'operations/window.json'
TZ=dt.timezone(dt.timedelta(hours=3))
LIMIT={'daily':(12,90),'weekly':(40,120),'monthly':(40,120)}
def now():return dt.datetime.now(TZ)
def require(ok,reason):
    if not ok:raise RuntimeError(reason)
def safe(p):
    require(p.is_relative_to(BASE) and p.resolve()==p and '..' not in p.parts,'boundary')
    for a in (p,*p.parents):
        require(not a.is_symlink() and not a.is_junction(),'link')
        if a==BASE:break
    return p
def read(p):return json.loads(safe(p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(safe(p).read_bytes()).hexdigest()
def put(p,data):
    safe(p)
    tmp=safe(p.with_suffix('.partial'))
    b=(data if isinstance(data,str) else json.dumps(data,ensure_ascii=False,indent=1)).encode()
    require(len(b)<300000,'report size')
    with tmp.open('xb') as w:w.write(b)
    os.replace(tmp,p)
def policy(s,k,t):
    base=dt.datetime.fromisoformat(s['start'])
    end=dt.datetime.fromisoformat(s['end'])
    require(end-base==dt.timedelta(days=30) and base.utcoffset()==TZ.utcoffset(None),'window')
    if t>=end:return 'report'
    if t<base:return 'skip'
    test=dt.datetime.fromisoformat(s['tests'][k])
    if dt.timedelta(0)<=t-test<dt.timedelta(seconds=65):return 'accept'
    hour={'daily':9,'weekly':10,'monthly':11}[k]
    if k=='weekly' and t.weekday()!=0 or k=='monthly' and t.day!=1:return 'skip'
    if t.hour==hour and t.minute<5:return 'regular'
    return 'skip'
def records():
    return [read(p) for p in sorted(LOG.glob('run-*.json'))]
def finish(s):
    if (LOG/'30-days.md').exists():return
    data=records()
    failures=[x for x in data if x.get('status')!='OBSERVED']
    success=len(data)-len(failures)
    planned=[]
    start=dt.datetime.fromisoformat(s['start'])
    for i in range(31):
        day=start+dt.timedelta(days=i)
        for k,hh in [('daily',9),('weekly',10),('monthly',11)]:
            t=day.replace(hour=hh,minute=0,second=0,microsecond=0)
            if policy(s,k,t)=='regular':planned.append((day.date().isoformat(),k))
    regular={(x['at'][:10],x['kind']) for x in data if x['mode']=='regular'}
    missing=[x for x in planned if x not in regular]
    new=sum(len(x.get('new',[])) for x in data)
    advice='Eksik veya başarısız işleri inceleyin, yeniden onay öncesi düzeltin.' if failures or missing else 'Adayların kullanım değerini doğrulayıp yeni bir dönem için ayrı onay değerlendirin.'
    text=['# CAES · 30 günlük işletim sonucu',s['start']+' – '+s['end'],'Otomatik araştırma sona erdi.','Başarılı %d, sorunlu %d, kaçırılan %d.'%(success,len(failures),len(missing)),'Toplam istek %d, eklenen aday %d.'%(sum(x.get('requests',0) for x in data),new),advice]
    for x in data:text.append('- '+x['at']+' '+x['kind']+' '+x['mode']+' '+x['status']+' '+str(x.get('requests',0))+' istek')
    for date,k in missing:text.append('- '+date+' '+k+' MISSING')
    put(LOG/'30-days.md','\n\n'.join(text))
def work(k,s,mode,path,j):
    import threading
    t0=time.monotonic()
    deadline=t0+LIMIT[k][1]-10
    for name,digest in s['pins'].items():require(sha(BASE/name)==digest,'source drift')
    require(sum(f.stat().st_size for p in [LOG,STATE] for f in p.iterdir() if f.is_file())<27*1024*1024,'disk cap')
    sys.path.insert(0,str(BASE/'scripts/phase6'))
    import radar as r
    from feeds import Feed
    cachefile=STATE/'state.json'
    state=read(cachefile)
    previous=state['last'].get('daily',{})
    if k!='daily':
        daily=previous.get('run',{})
        require(daily.get('status')=='OBSERVED' and 0<=(now()-dt.datetime.fromisoformat(daily['at'])).total_seconds()<72000,'daily security incomplete')
        require(all(0<=time.time()-v['time']<72000 for u,v in state['cache'].items() if '/advisories?' in u),'security cache stale')
    queue=set(state.get('queue',{}))
    j.update(before=sha(cachefile),requests=0)
    quota={}
    responses=[]
    class Guard(Feed):
        def __init__(self,*a):
            super().__init__(*a)
            self.limit=LIMIT[k][0]
            self.seconds=max(1,deadline-time.monotonic())
            opener=self.open
            def bounded(req,timeout):
                left=deadline-time.monotonic()
                if left<1 or now()>=dt.datetime.fromisoformat(s['end']):raise TimeoutError()
                require(j['requests']<self.limit,'request cap')
                j['requests']+=1
                try:
                    reply=opener(req,timeout=min(timeout,left))
                except Exception as ex:
                    responses.append(getattr(ex,'code',None))
                    raise
                responses.append(reply.status)
                h=reply.headers
                if h.get('X-RateLimit-Resource'):quota[h['X-RateLimit-Resource']]=h.get('X-RateLimit-Remaining')
                return reply
            self.open=bounded
        def fetch(self,url,decoder,ttl=86400,raw=False):
            if mode=='accept' and (k=='daily' or self.calls==0):ttl=0
            return super().fetch(url,decoder,ttl,raw)
    r.Feed=Guard
    run=r.cycle(state,k,True,False)
    j.update({name:run[name] for name in ('status','changed','stop','issues','reuse','duration_s')})
    j.update(responses=responses,remaining=quota,new=sorted(set(state['queue'])-queue),pending=len(state['queue']))
    require(run['requests']==j['requests']<=LIMIT[k][0],'counter')
    if mode=='accept' and not any(c in (200,304) for c in responses):j['status']='NO_NETWORK'
    if k=='daily':
        current=state['last']['daily']['data']['critical']
        old=previous.get('data',{}).get('critical',{})
        added={p:sorted(set(ids)-set(old.get(p,[]))) for p,ids in current.items()}
        j['critical_new']=sum(len(ids) for ids in added.values())
        put(LOG/'SECURITY.json',dict(status=j['status'],at=j['at'],new=added,critical_public=current,scope='public feeds, project impact unknown',valid_hours=20))
    require(time.monotonic()<deadline+5,'timeout')
    require(sha(cachefile)==j['before'],'state drift')
    r.save(STATE,state)
    j['after']=sha(cachefile)
    require(j['after']!=j['before'] and read(cachefile)['last'][k]['run']==run,'publication')
def main(k):
    require(k in LIMIT,'kind')
    s=read(SPEC)
    t=now()
    mode=policy(s,k,t)
    if mode=='skip':return 0
    import msvcrt
    guard=safe(LOG/'period.lock')
    with guard.open('a+b') as g:
        try:msvcrt.locking(g.fileno(),msvcrt.LK_NBLCK,1)
        except OSError:
            put(LOG/('blocked-'+k+'.json'),dict(at=t.isoformat(),status='BUSY'))
            return 4
        if mode=='report':
            finish(s)
            return 0
        if (LOG/'30-days.md').exists():return 0
        path=safe(LOG/('run-'+str(t.date())+'-'+k+'-'+mode+'.json'))
        if path.exists():return 0
        j=dict(at=t.isoformat(),kind=k,mode=mode,status='RUNNING')
        put(path,j)
        lock=safe(STATE/'busy.lock')
        try:
            with lock.open('x') as w:
                try:work(k,s,mode,path,j)
                finally:
                    w.close()
                    lock.unlink()
        except Exception as ex:
            j.update(status='FAILED',reason=str(ex)[:60] if type(ex)==RuntimeError else type(ex).__name__)
        j['finished']=now().isoformat()
        put(path,j)
        return 0 if j['status']=='OBSERVED' else 2
if __name__=='__main__':sys.exit(main(sys.argv[1]))

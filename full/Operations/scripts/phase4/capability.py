"""Local CAES dispatch. Preview only. Network requires explicit --public and a public task."""
import argparse,datetime as dt,hashlib,json,sys,time,re,shutil,tomllib
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import research
def load(name):return json.loads((ROOT/name).read_text(encoding='utf-8-sig'))
CATS=load('registry/categories.json')
ENTRY=ROOT/'registry/capabilities.json'
EDGES={'DISCOVERED':['EVALUATED','REJECTED'],'EVALUATED':['SANDBOXED','REJECTED','DEPRECATED'],'SANDBOXED':['VERIFIED','REJECTED','EVALUATED'],'VERIFIED':['APPROVED','DEPRECATED','REJECTED','EVALUATED'],'APPROVED':['ACTIVE','DEPRECATED','REJECTED'],'ACTIVE':['MONITORED','DEPRECATED','REJECTED'],'MONITORED':['DEPRECATED','REJECTED','EVALUATED'],'DEPRECATED':['EVALUATED','REJECTED'],'REJECTED':['EVALUATED']}
def validate_transition(old,new,*,evidence=False,approved=False,reviewed=False):
 if new not in EDGES.get(old,[]):return False
 if new in ('VERIFIED','APPROVED','ACTIVE','MONITORED') and not (evidence and reviewed):return False
 return new not in ('APPROVED','ACTIVE','MONITORED') or approved
def normalize(t):return t.casefold().replace('\u0307','')
def classify(t):
 t=normalize(t)
 hits=[]
 for row in CATS:
  score=max([len(k.split()) for k in [row['category'],*row['terms']] if re.search(r'(?<!\w)'+re.escape(normalize(k))+r'(?!\w)',t)] or [0])
  if score:hits.append((score,row))
 return [r for s,r in sorted(hits,key=lambda v:-v[0])]
def readiness(provider,live):
 kind,key=provider.split(':',1)
 if kind in ('cli','module'):return research.capability([provider]).get(provider)=='available'
 if kind=='role':return 'caes_'+key in live
 return key in live
def route(t,level='medium',event='task',live=(),public=False):
 rows=classify(t)
 base={'install':False,'execute_external':False,'network':False,'specialist':None,'matches':[r['category'] for r in rows]}
 if not rows:return dict(base,action='LOCAL' if level=='simple' and event=='task' else 'ASSESS',why='classify locally first')
 r=rows[0]
 if any(x['state'] in ('BLOCKED','SCOPE') for x in rows):
  return dict(base,action='SCOPE_CHECK',why='verify permitted target and boundaries before proceeding')
 ready=readiness(r['provider'],live)
 if level!='simple':base['specialist']='caes_'+r['role'] if 'caes_'+r['role'] in live else None
 if level=='critical':base['independent_review']=True
 gap=not ready or event in ('gap','failure','technology','advisory','stale','alternative','quality','substantial')
 if not gap:return dict(base,action='LOCAL',selection=r['local'],why='present, verify for the target')
 if level=='simple':return dict(base,action='REASSESS',why='no automatic lookup for routine work')
 plan=research.route(level,[],[],True)
 query=research.query(r['public'],stars=5)
 out=dict(base,action='DISCOVER',public_query=query,alternative=r['alternative'],why=event if ready else 'provider missing or unconfirmed')
 if public:
  out['network']=True
  result=research.discover(plan,r['public'],stars=5)
  out['evidence']=research.anonymous_record(result)
 return out
def due(rows,today):
 for row in rows:
  if row['state'] in ['REJECTED','DEPRECATED']:continue
  date=row.get('last_check')
  if not date or (today-dt.date.fromisoformat(date)).days>=row.get('interval_days',30):
   yield row['name']
def audit(rows):
 ids=set()
 for row in rows:
  if row['name'] in ids or row['state'] not in EDGES:raise ValueError('duplicate or state')
  ids.add(row['name'])
  if row['state'] in ('APPROVED','ACTIVE','MONITORED') and not all(row.get(k) for k in ('approval','evidence','reviewed')):raise ValueError('unapproved capability')
 return len(ids)
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('action',choices=('route','due','audit'))
 p.add_argument('--task',default='')
 p.add_argument('--level',choices=('simple','medium','complex','critical'),default='medium')
 p.add_argument('--event',choices='task substantial gap failure technology advisory stale alternative quality'.split(),default='task')
 p.add_argument('--live',action='append',default=[])
 p.add_argument('--public',action='store_true',help='only use public non-sensitive subjects after review')
 arg=p.parse_args()
 if arg.action=='route':answer=route(arg.task,arg.level,arg.event,arg.live,arg.public)
 else:
  rows=load('registry/capabilities.json')['entries']
  n=audit(rows)
  answer={'entries':n,'due':list(due(rows,dt.date.today()))} if arg.action=='due' else {'entries':n}
 print(json.dumps(answer,ensure_ascii=False,indent=2))

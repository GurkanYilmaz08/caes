"""Offline regression contracts. Run with Python -I -B."""
import datetime as dt
import sys, unittest
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0,str(Path(__file__).resolve().parent))
import strategy as s
import research

BASE = 'https://example.org'
PATHS = ['/','/projects/one']
def evidence():
    return {'pages':{
        '/':{'status':'build','html':'<link rel="canonical" href="https://example.org"><meta property="og:url" content="https://example.org/"><script type="application/ld+json">{"@type":"Person","url":"https://example.org"}</script>'},
        '/projects/one':{'status':'build','canonical':[BASE+'/projects/one'],'og:url':[BASE+'/projects/one'],
                         'ld':[{'@type':'TechArticle','mainEntityOfPage':BASE+'/projects/one'}]}},
        '/sitemap.xml':['build',[BASE,BASE+'/projects/one']],
        '/robots.txt':['build',['User-agent: *','Allow: /','Sitemap: '+BASE+'/sitemap.xml']]}

class Contract(unittest.TestCase):
    def test_build(self):
        self.assertEqual(s.origin(evidence(),BASE,PATHS)['failures'],{})

    def test_mutations(self):
        for field,values in [('canonical',[[BASE+'/projects/one']*2,[],['http://example.org/projects/one'],
                        ['https://wrong.org/projects/one'],[BASE+':8443/projects/one'],[BASE+'/projects/one?dup=1']]),
                        ('og:url',[[BASE]]),('robots',[['noindex']]),('X-Robots-Tag',['none']),('status',[404]),
                        ('ld',[[],[{'@type':'TechArticle','mainEntityOfPage':BASE}]])]:
            for v in values:
                with self.subTest(field=field,v=v):
                    e=evidence()
                    e['pages'][PATHS[1]][field]=v
                    self.assertIn(PATHS[1],s.origin(e,BASE,PATHS)['failures'])
        for k in ['/sitemap.xml','/robots.txt']:
            e=evidence()
            e[k][1][-1]='https://wrong.org/'
            self.assertIn('site',s.origin(e,BASE,PATHS)['failures'])

    def test_hops(self):
        e=evidence()
        e['pages']['/']['status']=200
        self.assertIn('site',s.origin(e,BASE,PATHS)['failures'])
        e['hops']={src+'/':[301,BASE+'/'] for src in ['http://example.org','http://www.example.org','https://www.example.org']}
        e['hops'][BASE+'/']=[200,None]
        self.assertFalse(s.origin(e,BASE,PATHS)['failures'])
        for code in (200,302,307,308):
            e['hops']['http://example.org/'][0]=code
            self.assertEqual(bool(s.origin(e,BASE,PATHS)['failures']),code!=308)

    def test_fresh(self):
        now=dt.datetime(2026,12,13,12,tzinfo=dt.timezone.utc)
        ids={'next':['GHSA-aaaa-bbbb-cccc']}
        report=dict(status='OBSERVED',at=now.isoformat(),new=ids,critical_public=ids)
        cache={u:dict(time=now.timestamp()) for u in [
            'https://registry.npmjs.org/next/latest',
            'https://api.github.com/advisories?ecosystem=npm&affects=next&per_page=100&sort=updated&direction=desc']}
        state=dict(last=dict(daily=dict(run=report,data=dict(critical=ids,coverage={'next':dict(partial=False,ranges=0)}))),cache=cache)
        self.assertTrue(s.fresh(state,report,now,['next']))
        for delta in [72000,-1]:
            self.assertFalse(s.fresh(state,report,now+dt.timedelta(seconds=delta),['next']))
        self.assertFalse(s.fresh(state,dict(report,status='FAILED'),now,['next']))
        self.assertFalse(s.fresh(state,dict(report,critical_public={}),now,['next']))
        del cache['https://registry.npmjs.org/next/latest']
        cache['https://api.github.com/repos/next/other/security-advisories?']={'time':now.timestamp()}
        self.assertFalse(s.fresh(state,report,now,['next']))

    def test_review(self):
        r=SimpleNamespace(ROOT=Path('.'),digest=lambda f:s.NOTE_SHA,PACKAGES=('next',),
                          TOPICS=['web','linux'],research=research)
        policy=dict(withdrawn_sha256=[],recheck=[])
        self.assertEqual(s.lesson(r,s.DAY,policy)['status'],'REUSABLE')
        self.assertEqual(s.lesson(r,s.DAY+dt.timedelta(days=30),policy)['status'],'RECHECK')
        self.assertEqual(s.lesson(r,s.DAY,dict(policy,withdrawn_sha256=[s.NOTE_SHA]))['status'],'REVOKED')
        r.digest=lambda f:'changed'
        self.assertEqual(s.lesson(r,s.DAY,policy)['status'],'REVIEW')
        now=dt.datetime.combine(s.DAY,dt.time.min)
        name,commit=next(iter(s.REVIEWS))
        a=dict(name=name,commit=commit,topic='web',url='https://github.com/'+name,reason='NEVER_ECHO')
        state=dict(queue=dict(a=a,b=a,c=dict(a,name='bad\nvalue'),d=dict(a,topic='linux')))
        out=s.brief(r,state,{},policy,'web','decision records',now)
        self.assertEqual(len(out['HOLD']),1)
        self.assertEqual(out['invalid'],1)
        self.assertNotIn('NEVER_ECHO',str(out))
        self.assertEqual(out['security'],'UNKNOWN')
        self.assertIn('decision records',out['query_preview_only'])
        a['commit']='0'*40
        self.assertNotIn('MIT',str(s.brief(r,state,{},policy,'web',None,now)))
        with self.assertRaises(ValueError):
            s.brief(r,state,{},policy,'web','private secret',now)


class Product(unittest.TestCase):
    def setUp(self):
        self.data={'goals':[dict(id=k,axis=k,basis='need',kind='essential',required=k in ('security','correctness'))
                            for k in s.WEIGHTS],
                   'observations':{k:dict(value=True,evidence='run') for k in s.WEIGHTS}}
    def test_gate(self):
        self.assertEqual(s.product(self.data)['score'],100)
        self.data['observations']['security']['value']=False
        self.assertEqual(s.product(self.data)['gate'],'BLOCKED')
        self.assertIsNone(s.product(self.data)['score'])
        del self.data['observations']['security']
        self.assertEqual(s.product(self.data)['mandatory_unknown'],['security'])
        self.assertEqual(s.product(self.data)['gate'],'INCOMPLETE')
    def test_na(self):
        self.data['goals'][3]['na']='no-ui'
        del self.data['observations']['experience']
        out=s.product(self.data)
        self.assertEqual((out['score'],out['applicable_weight']),(100,85))
        self.assertIsNone(out['metrics']['tokens'])
        self.data['goals'][0]['na']='skip'
        with self.assertRaises(ValueError):s.product(self.data)
    def test_integrity(self):
        self.data['observations']['experience']['value']=1
        with self.assertRaises(ValueError):s.product(self.data)
        self.data['observations']['experience']['value']=False
        self.data['metrics']={'tokens':850}
        self.assertEqual(s.product(self.data)['score'],85)
        self.data['goals'].append(self.data['goals'][0])
        with self.assertRaises(ValueError):s.product(self.data)
    def test_graph(self):
        x={'entries':['start','stuck'],'edges':[['start','mid'],['mid','start'],['mid','end']],
           'ends':['end'],'complete':False,'returns':[['state','a','a']]}
        self.assertEqual(s.journey(x),{'gaps':[],'unknown':['unreachable-stuck']})
        x['complete']=True
        self.assertEqual(s.journey(x)['gaps'],['unreachable-stuck'])


class Exploration(unittest.TestCase):
    def test_indirect_and_unknown(self):
        t={'anchors':['home'],'visits':[],'nodes':{
            'home':dict(to=['a'],complete=True),
            'a':dict(to=['b','c'],complete=True),
            'b':dict(to=['c'],complete=True),
            'c':dict(to=['home'],complete=True),
            'broken':dict(to=['external'],complete=True),
            'partial':dict(to=[],complete=False),
            'isolated':dict(to=[],complete=True)}}
        out=s.journey(t)
        self.assertEqual(out['minimum_steps_to_anchor']['a'],2)
        self.assertEqual(out['gaps'],['dead-end-isolated'])
        self.assertEqual(out['unknown'],['exit-broken','exit-partial'])

    def test_surface(self):
        t={'anchors':['hub'],'visits':[['hub','a','hub'],['b','a','hub']],
           'nodes':{'hub':dict(to=['a'],complete=True),
                    'a':dict(to=['hub','b'],complete=True,end_view=['b']),
                    'b':dict(to=['a'],complete=True,end_view=['a'])}}
        out=s.journey(t)
        self.assertFalse(out['gaps'])
        self.assertEqual(out['review'],['end-cycle-a','end-cycle-b','fixed-target-a','resume-b-a'])
        t['nodes']['a']['end_view'].append('hub')
        self.assertEqual(s.journey(t)['review'],['fixed-target-a','resume-b-a'])
        t['nodes']['a']['end_view']=None
        self.assertEqual(s.journey(t)['unknown'],['end-path-b','end-view-a'])
        t['nodes']['a']['end_view']=['unseen']
        with self.assertRaises(ValueError):s.journey(t)

    def test_all_small_graphs(self):
        # Independent forward closure as oracle for every edge subset on three nodes.
        names=['a','b','h']
        for mask in range(512):
            nodes={k:dict(to=[v for j,v in enumerate(names) if mask & (1<<(3*i+j))],complete=True)
                   for i,k in enumerate(names)}
            result=s.journey(dict(nodes=nodes,anchors=['h'],visits=[]))
            expected={}
            for start in names:
                reached={start}
                for n in range(3):
                    if 'h' in reached:
                        expected[start]=n
                        break
                    reached|={v for k in reached for v in nodes[k]['to']}
            self.assertEqual(result['minimum_steps_to_anchor'],expected)
            self.assertEqual(len(result['gaps']),3-len(expected))

    def test_bad_or_ambiguous_observations(self):
        t=dict(anchors=['start'],nodes={'start':dict(to=[],complete=True)},visits=[])
        self.assertEqual(s.journey(t)['review'],[])
        t['visits']=[['start','other',None]]
        with self.assertRaises(ValueError):s.journey(t)
        t['visits']=[]
        t['ends']=['other']
        with self.assertRaises(ValueError):s.journey(t)

if __name__=='__main__':
    unittest.main()

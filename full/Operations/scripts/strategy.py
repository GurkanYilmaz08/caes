"""Offline, interactive CAES methods. Optional local results. No model calls, profile or network."""
import datetime as dt
import re
from html.parser import HTMLParser
import json
from urllib.parse import urlsplit

VERSION = '1.4.0'
NOTE = 'origin-v1.md'
NOTE_SHA = '0403a1341a8249d318f24c7a7d9a196ce822ae953b30e411dd71eed023bf57d2'
DAY = dt.date(2026, 12, 13)
# Reviewed comparisons are scoped to the exact source snapshot.
REVIEWS = {
 ('accesslint/accesslint','02ce152dcc862cdee0f56a04f3af6bd1a23795b4'):
 'MIT kayıtlı. CI için erişilebilirlik taraması. MCP etiketi CLI sürümü sayılmaz.',
 ('pa11y/pa11y','5c3b4182f752cd145849f5b0fafd5cbbaa4f3da6'):
 'LGPL koşulları incelenmeli. Tarayıcı tabanlı tekrar. Node ve Puppeteer maliyeti var.'
}

def lesson(r, day, policy, key=NOTE):
    pinned={NOTE:NOTE_SHA,'journey-v1.md':'30c67eac43688fa5ad946ee34732554523c1a982786f491495dab1b2fcbe7a87'}[key]
    path = r.ROOT/'knowledge'/key
    age = (day-(dt.date(2026,12,14) if key=='journey-v1.md' else DAY)).days
    try:
        actual = r.digest(path)
    except (ValueError, OSError):
        actual = None
    status = 'REVIEW'
    if actual in policy['withdrawn_sha256'] or pinned in policy['withdrawn_sha256']:
        status = 'REVOKED'
    elif actual == pinned:
        status = 'RECHECK' if key in policy['recheck'] or not 0 <= age < 30 else 'REUSABLE'
    return dict(file=key, status=status, age=age, ttl=30, sha256=actual)

def fresh(state, report, now, packages):
    """Require each source explicitly. A repository feed cannot fill a missing package."""
    try:
        daily = state['last']['daily']
        coverage = daily['data']['coverage']
        def valid(ts):
            return 0 <= now.timestamp()-ts < 72000
        run = daily['run']
        rt = dt.datetime.fromisoformat(run['at'])
        at = dt.datetime.fromisoformat(report['at'])
        if not (rt.tzinfo and at.tzinfo and valid(rt.timestamp()) and valid(at.timestamp())
                and abs((rt-at).total_seconds()) <= 90
                and run['status'] == report['status'] == 'OBSERVED'
                and set(packages) == set(coverage) == set(report['new']) == set(report['critical_public'])
                and report['critical_public'] == daily['data']['critical']):
            return False
        for p in packages:
            sources = (f'https://registry.npmjs.org/{p}/latest',
                       f'https://api.github.com/advisories?ecosystem=npm&affects={p}&per_page=100&sort=updated&direction=desc')
            if coverage[p]['partial'] is not False or coverage[p]['ranges'] is None:
                return False
            if not all(valid(state['cache'][key]['time']) for key in sources):
                return False
            ids = report['critical_public'][p]
            if not isinstance(ids,list) or not isinstance(report['new'][p],list):
                return False
            if not set(report['new'][p]).issubset(ids) or not all(re.fullmatch('GHSA-[a-z0-9]{4}(-[a-z0-9]{4}){2}',i) for i in ids):
                return False
        return bool(packages)
    except (KeyError, TypeError, ValueError, AttributeError, OverflowError):
        return False

def brief(r, state, report, policy, topic, terms, now):
    ok = fresh(state,report,now,r.PACKAGES)
    out = {'security':'UNKNOWN' if not ok else
           dict(new={p:v for p,v in report['new'].items() if v},
                critical={p:len(v) for p,v in report['critical_public'].items() if v},
                impact='NOT_ASSESSED')}
    note = lesson(r, now.date(),policy)
    if topic in (None,'web'):
        out['P1'] = ('Yayın öncesi adresi ayrı doğrula. origin ile hatalı alan adını ve kayıp rotayı engelle.'
                     if note['status']=='REUSABLE' else 'Yayın kanıtını yeniden doğrula.')
        out['lesson'] = [NOTE,note['status']]
    rows = {}
    skipped = 0
    for item in state.get('queue',{}).values():
        if not isinstance(item,dict) or not isinstance(item.get('topic'),str) or item['topic'] not in r.TOPICS:
            skipped += 1
            continue
        if topic and item['topic'] != topic:
            continue
        name, commit = item.get('name'),item.get('commit')
        if not (isinstance(name,str) and re.fullmatch(r'[\w.-]{1,39}/[\w.-]{1,100}',name,re.ASCII)
                and isinstance(commit,str) and re.fullmatch('[0-9a-f]{40}',commit)
                and item.get('url') == 'https://github.com/'+name):
            skipped += 1
            continue
        key = (name.lower(),commit)
        reviewed = REVIEWS.get(key) if 0 <= (now.date()-DAY).days < 30 else None
        rows[key] = [name,commit[:10],item['topic'],reviewed or 'İşlev, lisans ve sürüm incelemesi gerekli.']
    ordered = sorted(rows,key=lambda k:(k not in REVIEWS,k))
    out['HOLD'] = [rows[k] for k in ordered[:3]]
    out['more'] = max(0,len(rows)-3)
    if skipped:
        out['invalid'] = skipped
    if any(k in REVIEWS for k in ordered):
        out['test'] = 'Klavye + axe-core karşısında ek doğrulanmış bulgu, yanlış alarm, süre. Güvenlik belirsiz. Çalıştırma onaysız.'
    if hasattr(r,'read'):
        status=lesson(r,now.date(),policy,'journey-v1.md')['status']
        out['product']=['journey-v1.md',status,'journey ile giriş, dönüş ve son adım çıkışlarını karşılaştır. product ile değerlendir.']
        prior=recent(r,topic,now)
        if prior:out['recheck_prior_topic_only']=prior
    out['decision'] = 'Hedef → açık → alternatif → yanlışlayıcı test → sonuç ve geri dönüş'
    if topic in ('linux','windows','devops'):
        out['check'] = 'Kesinti etkisi, veri bütünlüğü, tekrar ve geri yükleme süresini doğrula.'
    elif topic in ('backend','api','database','automation'):
        out['check'] = 'Başarısız tekrar, eşzamanlı istek, yetki ve geri alma maliyetini karşılaştır.'
    elif topic in ('web','design','mobile','desktop'):
        out['check'] = 'Bulunma → güven kanıtı → ana işlem. Rakipte ve mevcut üründe engel, adım ve süreyi karşılaştır.'
    if terms:
        out['query_preview_only'] = r.research.query(terms,stars=0)
    return out

class Metadata(HTMLParser):
    """Extract fields from bounded local HTML. No external resource resolution."""
    def __init__(self):
        super().__init__()
        self.page = {}
        self.ld = None

    def handle_starttag(self,tag,attrs):
        a = dict(attrs)
        if tag=='link' and 'canonical' in (a.get('rel') or '').lower().split():
            self.page.setdefault('canonical',[]).append(a.get('href'))
        if tag=='meta':
            key = (a.get('name') or a.get('property') or '').lower()
            if key in ('og:url','robots','og:image','twitter:image'):
                self.page.setdefault(key,[]).append(a.get('content') or '')
        if tag=='script' and a.get('type')=='application/ld+json':
            self.ld = ''

    def handle_data(self,s):
        if self.ld is not None:
            self.ld += s

    def handle_endtag(self,tag):
        if tag=='script' and self.ld is not None:
            self.page.setdefault('ld',[]).append(json.loads(self.ld))
            self.ld = None

def origin(data, base, routes):
    """Site contract on normalized observations, not a crawler. Fail on missing evidence."""
    if not re.fullmatch(r'https://[a-z0-9][a-z0-9.-]*\.[a-z]{2,}',base):
        raise ValueError('absolute HTTPS origin without trailing slash required')
    if not routes or '/' not in routes or len(set(routes))!=len(routes):
        raise ValueError('explicit unique paths including root required')
    if not all(re.fullmatch(r'/([a-zA-Z0-9_-]+/)*[a-zA-Z0-9_-]*',p) for p in routes):
        raise ValueError('use plain path segments')
    def absolute(u):
        return base+'/' if u==base else u
    failures = {}
    def check(path,field,ok):
        if not ok:
            failures.setdefault(path,[]).append(field)
    def one(v,expected):
        return isinstance(v,list) and len(v)==1 and absolute(v[0])==expected
    for path in routes:
        page = data['pages'].get(path,{})
        if 'html' in page:
            parser = Metadata()
            parser.feed(page['html'])
            parser.close()
            page = dict(parser.page,status=page.get('status'),**{'X-Robots-Tag':page.get('X-Robots-Tag')})
        target = base+path
        check(path,'response',page.get('status') in (200,'build'))
        for field in ('canonical','og:url'):
            check(path,field,one(page.get(field),target))
        tags = ' '.join(page.get('robots',[])+[page.get('X-Robots-Tag') or ''])
        check(path,'robots',not re.search(r'\b(noindex|none)\b',tags,re.I))
        types = ('Person',) if path=='/' else ('Article','TechArticle','BlogPosting') if path.startswith(('/articles/','/projects/')) else ()
        if types:
            nodes = [n for n in page.get('ld',[]) if isinstance(n,dict)]
            ld = [n.get('mainEntity') if n.get('@type')=='ProfilePage' else n for n in nodes]
            ld = [n for n in ld if isinstance(n,dict) and n.get('@type') in types]
            for n in ld:
                if 'image' in n:
                    check(path,'ld.image',isinstance(n['image'],str) and n['image'].startswith(base+'/'))
            field = 'url' if path=='/' else 'mainEntityOfPage'
            check(path,'ld.'+field,len(ld)==1 and absolute(ld[0].get(field))==target)
        for field in ('og:image','twitter:image'):
            for u in page.get(field,[]):
                check(path,field,isinstance(u,str) and u.startswith(base+'/'))
    code, loc = data['/sitemap.xml']
    check('site','map',code in (200,'build') and sorted(map(absolute,loc))==sorted(base+p for p in routes))
    code, rules = data['/robots.txt']
    maps = [x.partition(':')[2].strip() for x in rules if x.lower().startswith('sitemap:')]
    check('site','robots-map',code in (200,'build') and maps==[base+'/sitemap.xml'])
    check('site','robots-review',not any(re.match(r'(?i)^\s*Disallow\s*:\s*\S',s) for s in rules))
    if 'hops' not in data and any(page.get('status')==200 for page in data['pages'].values()):
        check('site','missing-hops',False)
    if 'hops' in data:
        host = urlsplit(base).hostname
        for src in ('http://'+host,'http://www.'+host,'https://www.'+host,base):
            hop = data['hops'].get(src+'/',[])
            check('site',src,len(hop)>=2 and ((hop[0]==200 and not hop[1]) if src==base
                  else (hop[0] in (301,308) and hop[1]==base+'/')))
    return {'status':'FAILED' if failures else 'MATCHED_FIELDS_ONLY','routes':len(routes),
            'redirects':'root' if 'hops' in data else 'NOT_TESTED','failures':failures}

# Evidence contracts: an unmet observation is different from an unobserved requirement.
WEIGHTS = dict(security=15, correctness=10, completeness=15, experience=15,
               differentiation=10, performance=10, strategy=10, operations=5,
               maintainability=5, measurement=5)
KINDS = ('defect','essential','obsolete','journey','operations','measurement','advantage','automation')

def identifier(v):
    if not isinstance(v,str) or not re.fullmatch(r'[a-z][a-z0-9_-]{0,59}',v):
        raise ValueError('anonymous identifier required')
    return v

def product(data):
    """Compare independent goals to observations. Missing evidence never earns points."""
    if not isinstance(data,dict) or set(data)-{'goals','observations','weights','rationale','metrics'}:
        raise ValueError('unexpected input')
    weights=data.get('weights',WEIGHTS)
    if (not isinstance(weights,dict) or set(weights)!=set(WEIGHTS)
        or any(type(n)!=int or n<=0 for n in weights.values()) or sum(weights.values())!=100
        or weights!=WEIGHTS and not (isinstance(data.get('rationale'),str) and data['rationale'].strip())):
        raise ValueError('weights')
    goals=data['goals']
    obs=data['observations']
    if not isinstance(goals,list) or not 1<=len(goals)<=300 or not isinstance(obs,dict):
        raise ValueError('scope')
    checks={k:[] for k in weights}
    seen=set()
    gaps=[]
    missing=[]
    blocked=[]
    pending=[]
    skipped=[]
    for goal in goals:
        key=identifier(goal['id'])
        dim=goal['axis']
        kind=goal['kind']
        must=goal.get('required',False)
        if (key in seen or kind not in KINDS or dim not in weights or type(must)!=bool or
            set(goal)-{'id','axis','kind','required','basis','target','na'}):
            raise ValueError('goal')
        seen.add(key)
        identifier(goal['basis'])
        if 'na' in goal:
            if must or key in obs:raise ValueError('inapplicable mandatory check')
            identifier(goal['na'])
            skipped.append(key)
            checks[dim].append('NA')
            continue
        target=goal.get('target',True)
        if type(target) not in (int,bool,str):raise ValueError('target')
        row=obs.get(key)
        if row is None:
            missing.append(key)
            checks[dim].append('UNKNOWN')
            if must:pending.append(key)
            continue
        if set(row)!={'value','evidence'}:raise ValueError('observation')
        proof=identifier(row['evidence'])
        if type(row['value']) is not type(target):raise ValueError('type mismatch')
        passed=row['value']==target
        checks[dim].append('PASS' if passed else 'FAIL')
        if not passed:
            if must:blocked.append(key)
            gaps.append(dict(id=key,kind=kind,axis=dim,evidence=proof,required=must))
    if set(obs)-seen:raise ValueError('unmapped observation')
    points=coverage=na=0
    scores={}
    for axis,weight in weights.items():
        rows=checks[axis]
        required=[v for v in rows if v!='NA']
        if rows and not required:
            na+=weight
            scores[axis]='NA'
        elif not required or 'UNKNOWN' in required:
            scores[axis]='UNKNOWN'
        else:
            coverage+=weight
            ratio=required.count('PASS')/len(required)
            points+=weight*ratio
            scores[axis]=round(100*ratio,2)
    metrics=data.get('metrics',{})
    if (not isinstance(metrics,dict) or set(metrics)-{'tokens','reused','interventions','acquired','prevented','transfers'}
        or any(n is not None and (type(n)!=int or n<0) for n in metrics.values())):
        raise ValueError('metrics')
    gate='BLOCKED' if blocked else 'INCOMPLETE' if not any(g.get('required') for g in goals) or pending or missing or coverage+na<100 or not coverage else 'REVIEW' if gaps else 'CHECKED_SCOPE'
    return dict(gate=gate,blocked=blocked,mandatory_unknown=pending,unknown=missing,na=skipped,
                weights=weights,scores=scores,observed_weight=coverage,applicable_weight=100-na,
                score=round(100*points/coverage,2) if gate in ('REVIEW','CHECKED_SCOPE') else None,
                gaps=gaps,metrics={'tokens':None,**metrics})

def journey(trace):
    """Compare an observed directed graph to independent user outcomes. No answer key or network."""
    if isinstance(trace,dict) and 'nodes' in trace:
        return explore(trace)
    if set(trace)!={'edges','entries','ends','complete','returns'} or type(trace['complete'])!=bool:
        raise ValueError('trace')
    if not trace['ends'] or not trace['entries'] or sum(map(len,(trace['edges'],trace['entries'],trace['ends'],trace['returns'])))>600:
        raise ValueError('size')
    graph={}
    for a,b in trace['edges']:
        graph.setdefault(identifier(a),set()).add(identifier(b))
    ends={identifier(x) for x in trace['ends']}
    gaps=set()
    unknown=set()
    for start in trace['entries']:
        visited=set()
        stack=[identifier(start)]
        while stack:
            k=stack.pop()
            if k not in visited:
                visited.add(k)
                stack.extend(graph.get(k,()))
        if not ends & visited:
            (gaps if trace['complete'] else unknown).add('unreachable-'+start)
    for name,before,after in trace['returns']:
        identifier(name)
        if before is None or after is None:unknown.add('state-'+name)
        elif type(before)!=type(after) or before!=after:gaps.add('state-'+name)
    return {'gaps':sorted(gaps),'unknown':sorted(unknown)}

def recent(r, topic, now):
    """Only enumerated categories, no report text or project identifiers."""
    if not topic or topic not in r.TOPICS:
        return []
    folder=r.ROOT/'reports'
    reports=sorted(folder.glob('product-'+topic+'-*.json'),reverse=True)
    if not reports:
        return []
    try:
        item=r.read(reports[0])
        stamp=dt.datetime.fromisoformat(item['at'])
        if not 0<=(now-stamp).total_seconds()<30*86400:
            return []
        alerts=[]
        for row in sorted(item['gaps'],key=lambda x:not x['required']):
            k=row['kind']
            if k in KINDS and (row['required'] is True or k in ('journey','essential')) and k not in alerts:
                alerts.append(k)
        return alerts[:2]
    except (OSError,ValueError,TypeError,KeyError,AttributeError):
        return []

def record(r, topic, out, now):
    if topic not in r.TOPICS:
        raise ValueError('topic')
    folder=r.ROOT/'reports'
    r.boundary(r.ROOT,folder)
    folder.mkdir(exist_ok=True)
    path=folder/('product-'+topic+'-'+now.strftime('%Y%m%d-%H%M%S-%f')+'.json')
    r.boundary(r.ROOT,path)
    with path.open('x',encoding='utf8') as f:
        json.dump(dict(out,at=now.isoformat()),f,ensure_ascii=False,indent=2)
    return path.name

def explore(trace):
    """Inspect local observations without an expected list of missing features.
    Nodes are stable, anonymized states. Merge only equivalent roles/contexts.
    """
    if set(trace)!={'nodes','anchors','visits'}:
        raise ValueError('observation schema')
    nodes=trace['nodes']
    anchors=trace['anchors']
    visits=trace['visits']
    if (not isinstance(nodes,dict) or not 1<=len(nodes)<=300 or
        not isinstance(anchors,list) or not anchors or len(anchors)>300 or
        not isinstance(visits,list) or len(visits)>600):
        raise ValueError('scope')

    def ids(values):
        if not isinstance(values,list) or len(values)>300:
            raise ValueError('ids')
        return {identifier(v) for v in values}

    hubs=ids(anchors)
    known={identifier(i) for i in nodes}
    if not hubs<=known:
        raise ValueError('unknown anchor')
    # Reverse search from safe endpoints, and separately from all unobserved frontiers.
    incoming={n:set() for n in known}
    frontier=set()
    bottom_unknown=set()
    bottom={n:set() for n in known}
    last={}
    edges={}
    gaps=set()
    signals=set()
    unknown=set()
    for node,record in nodes.items():
        if not isinstance(record,dict) or set(record)-{'to','complete','end_view'}:
            raise ValueError('node')
        if type(record.get('complete'))!=bool:
            raise ValueError('coverage')
        steps=ids(record['to'])
        edges[node]=steps
        if node in steps:
            signals.add('self-link-'+node)
        for step in steps & known:
            incoming[step].add(node)
        if not record['complete'] or steps-known:
            frontier.add(node)
        if not record['complete'] or record.get('end_view') is None:
            bottom_unknown.add(node)
        if 'end_view' in record:
            visible=record['end_view']
            if visible is None:
                unknown.add('end-view-'+node)
            else:
                visible=ids(visible)
                if not visible<=steps:
                    raise ValueError('view inconsistent')
                last[node]=visible-{node}
                if visible-known:
                    bottom_unknown.add(node)
                for step in visible & known:
                    bottom[step].add(node)
                if not last[node] and node not in hubs:
                    (signals if record['complete'] else unknown).add('end-view-'+node)

    def distances(seeds,reverse):
        pending=sorted(seeds)
        dist={key:0 for key in pending}
        for node in pending:
            for source in reverse[node]:
                if source not in dist:
                    dist[source]=dist[node]+1
                    pending.append(source)
        return dist

    reaches=distances(hubs,incoming)
    uncertain=distances(frontier,incoming)
    end_reaches=distances(hubs,bottom)
    partial=distances(bottom_unknown,bottom)
    for node,links in last.items():
        if not links or node in end_reaches or not nodes[node]['complete']:
            continue
        if node in partial:
            unknown.add('end-path-'+node)
            continue
        # A closed set can end in a sink or in a cycle. Only label proven cycles.
        seen=set()
        stack=list(links)
        while stack:
            v=stack.pop()
            if v==node:
                signals.add('end-cycle-'+node)
                break
            if v not in seen:
                seen.add(v)
                stack.extend(last.get(v,()))
        else:
            signals.add('end-path-'+node)
    for node in known-set(reaches):
        if node in uncertain:
            unknown.add('exit-'+node)
        else:
            gaps.add(('dead-end-' if not edges[node]-{node} else 'no-exit-')+node)
    # Distinguish a control that goes to a fixed parent from a real resume action.
    origins={}
    for event in visits:
        if not isinstance(event,list) or len(event)!=3:
            raise ValueError('visit')
        src,at,actual=event
        src,at=identifier(src),identifier(at)
        if src not in known or at not in edges[src] or at not in known:
            raise ValueError('entry edge')
        if actual is None:
            unknown.add('resume-'+src+'-'+at)
            continue
        actual=identifier(actual)
        if actual not in edges[at]:
            raise ValueError('return edge')
        origins.setdefault((at,actual),set()).add(src)
        if src!=actual:
            signals.add('resume-'+src+'-'+at)
    for (at,actual),sources in origins.items():
        if len(sources)>1:
            signals.add('fixed-target-'+at)
    return dict(gaps=sorted(gaps),unknown=sorted(unknown),review=sorted(signals),
                minimum_steps_to_anchor=dict(sorted(reaches.items())))

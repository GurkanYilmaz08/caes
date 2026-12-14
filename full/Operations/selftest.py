"""Local acceptance, no scheduler modification."""
import sys,datetime as dt, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import period as m
if not __debug__:raise RuntimeError('assertions required')
t=dt.datetime(2026,12,13,22,0,tzinfo=m.TZ)
end=t+dt.timedelta(days=30)
s={'start':t.isoformat(),'end':end.isoformat(),'tests':{k:(t+dt.timedelta(minutes=5)).isoformat() for k in m.LIMIT}}
for key in m.LIMIT:
    assert m.policy(s,key,t-dt.timedelta(seconds=1))=='skip'
    assert m.policy(s,key,end)=='report'
    assert m.policy(s,key,end+dt.timedelta(days=20))=='report'
    assert m.policy(s,key,t+dt.timedelta(minutes=5))=='accept'
    assert m.policy(s,key,t+dt.timedelta(hours=14))=='skip'
assert m.policy(s,'weekly',t+dt.timedelta(hours=12))=='regular'
with tempfile.TemporaryDirectory() as td:
    m.BASE=m.LOG=Path(td).resolve()
    m.finish(s)
    file=m.LOG/'30-days.md'
    a=m.sha(file)
    m.finish(s)
    assert m.sha(file)==a and 'MISSING' in file.read_text(encoding='utf8')
print('Report boundary, skip policy and idempotence OK')

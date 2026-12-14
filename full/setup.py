from pathlib import Path
import sys,argparse,json
pkg=Path(__file__).resolve().parent
sys.path.insert(0,str(pkg/'Operations'))
import lifecycle as lc
p=argparse.ArgumentParser()
p.add_argument('--home',type=Path,default=Path.home()/'.codex')
p.add_argument('--apply',action='store_true')
p.add_argument('--sha')
args=p.parse_args()
if args.apply:lc.need(lc.H((pkg/'MANIFEST.json').read_bytes())==args.sha,'check companion digest and use --sha')
print(json.dumps(lc.install(pkg,args.home,args.apply),indent=1))

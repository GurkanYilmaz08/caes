"""Local read-only snapshot. Standard library only. No environment values or raw config."""
import json
import os
import re
import shutil
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

def inventory():
    home = Path(__file__).resolve().parents[2]
    cfg = tomllib.loads((home/'config.toml').read_text(encoding='utf-8-sig')) if (home/'config.toml').is_file() else {}
    roots = {'codex':home/'skills','personal':home.parent/'.agents/skills'}
    skills, plugins, names = [], [], defaultdict(list)
    def skill(path, origin):
        content = path.read_text(encoding='utf-8-sig')
        match = re.search(r'(?m)^name:\s*([^\r\n]+)',content[:3000])
        name = match.group(1).strip(' "\'') if match else path.parent.name
        names[name.casefold()].append(origin)
        skills.append({'name':name,'source':origin})
    for origin, base in roots.items():
        for path in sorted(base.rglob('SKILL.md')):
            skill(path,'system' if '.system' in path.parts else origin)
    cache = home/'plugins/cache'
    for manifest in sorted(cache.glob('*/*/*/.codex-plugin/plugin.json')):
        folder = manifest.parent.parent
        if folder.name == 'latest' and any(p.name!='latest' and (p/'.codex-plugin/plugin.json').exists() for p in folder.parent.iterdir()):
            continue
        meta = json.loads(manifest.read_text(encoding='utf-8-sig'))
        key = meta['name']+'@'+folder.parent.parent.name
        hooks = meta.get('hooks',{})
        if isinstance(hooks,dict):
            hooks = list(hooks.get('hooks',hooks))
        else:
            hooks = ['external definition']
        mcp = folder/'.mcp.json'
        data = json.loads(mcp.read_text(encoding='utf-8-sig')) if mcp.exists() else {}
        servers = data.get('mcpServers',data)
        plugins.append({'plugin':key,'package':folder.name,'title':meta.get('interface',{}).get('displayName',meta['name']),
            'configured':cfg.get('plugins',{}).get(key,{}).get('enabled'),
            'mcp':list(servers),'hook_events':hooks})
        for path in sorted((folder/'skills').rglob('SKILL.md')):
            skill(path,key+'/'+folder.name)
    from importlib.util import find_spec
    return {'scope':'Disk and config snapshot only. No credentials, no connection or authorization claims.',
        'personal_root_present':roots['personal'].is_dir(),'global_root_present':roots['codex'].is_dir(),
        'global_mcp_names':sorted(cfg.get('mcp_servers',{})), 'notify_configured':bool(cfg.get('notify')),
        'config_plugins_enabled':sorted(k for k,v in cfg.get('plugins',{}).items() if v.get('enabled')),
        'python':sys.version.split()[0],'yaml_available':find_spec('yaml') is not None,
        'path':{n:bool(shutil.which(n)) for n in ['git','node','npm','npx','gh','codex','playwright','ffmpeg']},
        'skill_files':len(skills),'skills':skills,'plugin_records':len(plugins),'plugins':plugins,
        'possible_duplicates':{k:v for k,v in names.items() if len(v)>1}}

if __name__=='__main__':
    print(json.dumps(inventory(),ensure_ascii=True,indent=2))

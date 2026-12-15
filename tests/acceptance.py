"""Reproduce the offline Windows acceptance in throwaway profiles."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise SystemExit("Run without -O")
repo = Path(__file__).resolve().parents[1]
pkg = repo / "full"
sys.path.insert(0, str(pkg / "Operations"))
import lifecycle as lc

def run(folder, *args, data=None, expected=0):
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", *args],
        cwd=folder, capture_output=True, env=env, timeout=90,
        input=json.dumps(data).encode() if data is not None else b"")
    assert result.returncode == expected, (args[:2], result.returncode, result.stderr[-300:])
    return json.loads(result.stdout) if result.stdout else None

with tempfile.TemporaryDirectory(prefix="CAES test ") as tmp:
    base = Path(tmp).resolve()
    home = base / "Örnek Profil" / ".codex"
    center = home / "caes"
    env = dict(os.environ, CODEX_HOME=str(home))
    skill = repo / "core/skills/caes"
    dest = base / "project/.agents/skills/caes"
    shutil.copytree(skill, dest)
    assert (dest / "SKILL.md").read_bytes() == (skill / "SKILL.md").read_bytes()
    for ref in ("journeys", "research", "delivery"):
        assert (dest / "references" / (ref + ".md")).is_file()
    # Retire only this installation, preserving a rollback copy.
    dest.rename(base / "retired")
    assert not dest.exists()
    print("Core copy and retirement OK")

    ix, files = lc.package(pkg)
    digest = hashlib.sha256((pkg / "MANIFEST.json").read_bytes()).hexdigest()
    def setup(*opts):
        return run(pkg, "setup.py", "--home", str(home), *opts)
    def cli(*args, **kwargs):
        return run(center, "caes.py", *args, **kwargs)

    assert setup()["status"] == "PREVIEW" and not home.exists()
    apply = ["--apply", "--sha", digest]
    result = setup(*apply)
    assert setup(*apply)["changes"] == 0
    assert not (home / "config.toml").exists()
    print(result["version"], result["tools"], result["python"], result["platform"])
    health = cli("verify")
    assert health["pinned"] == 12 and not health["integrity_failures"]
    assert len(health["checks"]) == 2 and not any(health["checks"].values())
    assert health["schedule"] == "NOT_REGISTERED"
    assert health["security_cache"] == "STALE_OR_INCOMPLETE"
    assert cli("candidates") == []
    assert cli("brief", "--topic", "web")["security"] == "UNKNOWN"
    assert len(cli("inventory")["registered"]) == 23
    research = "scripts/research.py"
    assert run(center, research, "plan", "--novel")["action"] == "discover"
    assert run(center, research, "plan", "--need", "skill:caes-research",
               "--available", "skill:caes-research")["action"] == "local"
    run(center, research, "run", "--novel", "--public-terms", "example", expected=2)
    print("Profile, schedule, local routing and public access gate OK", health["checks"])

    graph = lc.obj(repo / "examples/reader.json")
    before = cli("journey", data=graph, expected=1)
    assert before["gaps"] == before["unknown"] == []
    assert before["review"] == ["end-cycle-a", "end-cycle-b", "fixed-target-a", "resume-b-a"]
    graph["nodes"]["a"]["end_view"].append("index")
    after = cli("journey", data=graph, expected=1)
    assert after["review"] == ["fixed-target-a", "resume-b-a"]
    graph["visits"][1][-1] = "b"
    assert cli("journey", data=graph)["review"] == []
    goals = [{"id":"backup","axis":"security","basis":"policy","kind":"essential","required":True}]
    missing = {"goals":goals, "observations":{"backup":{"value":False,"evidence":"sample"}}}
    assert cli("product", data=missing, expected=1)["gate"] == "BLOCKED"
    print("Reader review signals 4 -> 2 -> 0 and required gate OK")

    snap = cli("backup", "--apply")
    assert Path(snap["file"]).is_relative_to(home)
    target = center / "playbooks/research.md"
    original = target.read_bytes()
    target.write_bytes(original + b"\nchanged")
    assert cli("verify", expected=1)["integrity_failures"] == ["central/playbooks/research.md"]
    cli("uninstall", "--apply", expected=1)
    assert target.read_bytes() != original
    cli("restore", "--file", snap["file"], "--sha", snap["sha256"], "--apply")
    assert target.read_bytes() == original and not cli("verify")["integrity_failures"]
    cli("uninstall", "--apply")
    assert not any(lc.dest(center, home, k).exists() for k in files)

    home = base / "existing" / ".codex"
    center = home / "caes"
    env["CODEX_HOME"] = str(home)
    keep = {"AGENTS.md": b"Local rule.\n\n", "config.toml": b"# example\n",
            "skills/other/SKILL.md": b"Other", "plugins/other/example.txt": b"Keep"}
    for k, v in keep.items():
        lc.atomic(home / k, v)
    assert setup()["merge"] and all(lc.raw(home / k) == v for k, v in keep.items())
    assert setup(*apply)["merge"]
    assert (home / "AGENTS.md").read_bytes().startswith(keep["AGENTS.md"])
    cli("uninstall", "--apply")
    assert all(lc.raw(home / k) == v for k, v in keep.items())
    failed = base / "failed"
    try:
        lc.install(pkg, failed, True, fail=7)
    except RuntimeError as error:
        assert str(error) == "injected"
    else:
        raise AssertionError("fault injection did not trip")
    assert not any(lc.dest(failed / "caes", failed, k).exists() for k in files)
    bad = shutil.copytree(pkg, base / "altered")
    (bad / "Operations/caes.py").write_bytes(b"inert")
    try:
        lc.package(bad)
    except ValueError as error:
        assert "integrity" in str(error)
    else:
        raise AssertionError("tampering missed")
    print("Backup, collision, rollback, uninstall, preservation and manifest checks OK")

    # Use disposable, relabelled copies of the same implementation to exercise
    # the new updater. This cannot retrofit the updater in an existing RC1.
    home = base / "channels" / ".codex"
    center = home / "caes"
    env["CODEX_HOME"] = str(home)
    candidate = shutil.copytree(pkg, base / "channel-input")
    def label(version):
        index = lc.obj(pkg / "MANIFEST.json")
        index["version"] = version
        (candidate / "MANIFEST.json").write_bytes(lc.J(index))
        return hashlib.sha256((candidate / "MANIFEST.json").read_bytes()).hexdigest()

    label("1.4.0")
    lc.install(candidate, home, apply=True)
    receipt = center / "operations/receipt.json"
    before = receipt.read_bytes()
    args = ["update", "--file", str(candidate), "--sha", label("1.5.0-rc.2")]
    cli(*args, "--apply", expected=1)
    cli(*args, "--allow-pre", expected=2)
    cli("status", "--allow-prerelease", expected=2)
    assert receipt.read_bytes() == before
    assert cli(*args, "--allow-prerelease")["status"] == "PREVIEW"
    assert receipt.read_bytes() == before
    assert cli(*args, "--allow-prerelease", "--apply")["status"] == "INSTALLED"
    assert cli("update")["version"] == "1.5.0-rc.2"
    assert cli("status")["version"] == "1.5.0-rc.2"
    args[-1] = label("1.5.0-rc.10")
    cli(*args, "--apply", expected=1)
    cli(*args, "--apply", "--allow-prerelease")
    args[-1] = label("1.5.0")
    cli(*args, "--apply")
    assert cli("status")["version"] == "1.5.0"
    assert cli(*args, "--apply")["changes"] == 0
    for rejected in ("1.5.0+other", "1.5.0-rc.10", "1.6.0-rc.01"):
        args[-1] = label(rejected)
        cli(*args, "--allow-prerelease", "--apply", expected=1)
    assert cli("status")["version"] == "1.5.0"
    cli("uninstall", "--apply")
    print("Managed channel consent, preview, promotion and downgrade checks OK")

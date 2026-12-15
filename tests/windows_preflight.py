"""Offline Windows dependency experiment. Never starts a client or downloads tools."""
from pathlib import Path
import argparse
import os
import subprocess
import tempfile

def probe(rg):
    if os.name != "nt":
        raise SystemExit("Windows only")
    if not rg.is_absolute() or rg.name.lower() != "rg.exe" or not rg.is_file():
        raise SystemExit("Specify the absolute path of an existing reviewed rg.exe")
    rg = rg.resolve(strict=True)
    original = os.environ["PATH"]
    system = Path(os.environ["SystemRoot"]) / "System32"
    psdir = system / "WindowsPowerShell/v1.0"
    with tempfile.TemporaryDirectory(prefix="caes-probe-") as tmp:
        def run(exe, *args, dirs):
            return subprocess.run([str(exe), *args], cwd=tmp, capture_output=True,
                                  creationflags=subprocess.CREATE_NO_WINDOW, timeout=12,
                                  env={**os.environ, "PATH": os.pathsep.join(map(str, dirs))})

        def locate(name, dirs):
            found = run(system / "where.exe", name, dirs=dirs)
            return found.returncode == 0

        narrow = [system, system.parent]
        fixed = [*narrow, psdir, rg.parent]
        names = ["powershell.exe", "pwsh.exe", "rg.exe"]
        print("narrow child", {n: locate(n, narrow) for n in names})
        print("prepared child", {n: locate(n, fixed) for n in names})
        # Resolve through the child shell, not the Python parent's PATH.
        for label, dirs in (("narrow", narrow), ("prepared", fixed)):
            result = run(system / "cmd.exe", "/d", "/c",
                         "powershell.exe -NoLogo -NoProfile -NonInteractive -Command exit",
                         dirs=dirs)
            print(label, "powershell exit", result.returncode)
            if label == "prepared":
                result.check_returncode()
        if not locate("rg.exe", fixed):
            raise SystemExit("rg.exe not visible in child")
        folder = Path(__file__).resolve().parents[1] / "core/skills/caes"
        result = run(rg, "--no-config", "--files", "--hidden", "-g", "!**/SKILL.md",
                     str(folder), dirs=fixed)
        result.check_returncode()
        files = {Path(s).name for s in result.stdout.decode("utf8").splitlines()}
        if files != {"delivery.md", "journeys.md", "research.md", "openai.yaml"}:
            raise SystemExit("unexpected skill resources")
        print("companion files", sorted(files))
    if original != os.environ["PATH"]:
        raise RuntimeError("parent environment changed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rg", type=Path, required=True, help="reviewed local ripgrep executable")
    probe(parser.parse_args().rg)

"""Offline RC checks. No client, credential, package install or network required."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import re
import shutil
import subprocess
import sys
import unittest
from urllib.parse import unquote

REPO = Path(__file__).resolve().parents[1]
CORE = REPO / "core"
SKILL = CORE / "skills/caes"
FULL = REPO / "full"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(folder):
    result = {}
    for path in sorted(folder.rglob("*")):
        if path.is_symlink() or path.is_junction() or path.resolve() != path:
            raise ValueError("linked entry")
        if path.is_file():
            if path.stat().st_nlink != 1:
                raise ValueError("shared file")
            result[path.relative_to(folder).as_posix()] = digest(path)
    return result


def fields(path):
    # Restrict the optional metadata block to the three Full source templates.
    start, header, body = path.read_text(encoding="utf-8").split("---\n", 2)
    if start or not body.strip():
        raise ValueError("invalid skill")
    internal = 'metadata:\n  internal: "true"\n'
    if path.is_relative_to(FULL):
        if header.count(internal) != 1:
            raise ValueError("full template lacks discovery guard")
        header = header.replace(internal, "")
    pairs = [line.split(": ", 1) for line in header.strip().splitlines()]
    info = dict(pairs)
    if len(pairs) != 2 or set(info) != {"name", "description"}:
        raise ValueError("unexpected header")
    name, desc = info["name"], info["description"]
    if not (name == path.parent.name and len(name) <= 64 and
            re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and
            1 <= len(desc.strip()) <= len(desc) <= 1024 and ": " not in desc):
        raise ValueError("invalid skill fields")
    return body


def retire(target, receipt):
    # Only used inside the temporary test fixture.
    if target.is_symlink() or target.is_junction() or inventory(target) != receipt:
        raise ValueError("changed test copy")
    shutil.rmtree(target)


class Universal(unittest.TestCase):
    def test_plugin_profile(self):
        # Strict subset of Agent Plugins 1.0.0 used by CAES.
        meta = json.loads((CORE / "plugin.json").read_bytes())
        self.assertEqual(set(meta), {"$schema", "name", "version", "license", "description", "author"})
        self.assertEqual(meta["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        self.assertEqual((meta["name"], meta["version"], meta["license"]),
                         ("caes", "1.5.0-rc.2", "MIT"))
        self.assertEqual(meta["author"], {"name": "CAES contributors"})
        self.assertIsInstance(meta["description"], str)
        self.assertTrue(meta["description"].strip())
        self.assertEqual(inventory(CORE), json.loads((REPO / "tests/core-sha256.json").read_bytes()))

    def test_skill(self):
        paths = [SKILL / "SKILL.md", *(FULL / "Core/profile/skills").glob("*/SKILL.md")]
        self.assertEqual(len(paths), 4)
        body = fields(paths[0])
        for path in paths[1:]:
            fields(path)
        self.assertLess(paths[0].stat().st_size, 2048)
        refs = re.findall(r"\]\(([^)]+)\)", body)
        self.assertCountEqual(refs, ["references/" + n + ".md" for n in ("journeys", "research", "delivery")])
        for rel in refs:
            self.assertTrue((SKILL / rel).read_text(encoding="utf8").strip())
        self.assertIn("$caes", (SKILL / "agents/openai.yaml").read_text(encoding="utf8"))

    def test_copy_collision_retirement(self):
        expected = inventory(SKILL)
        for root in (".agents", ".claude", ".opencode", ".github"):
            with self.subTest(root=root), TemporaryDirectory() as tmp:
                project = Path(tmp).resolve() / "Ünicode project"
                dest = project / root / "skills/caes"
                project.mkdir()
                marker = project / "AGENTS.md"
                marker.write_bytes(b"preserve")
                shutil.copytree(SKILL, dest)
                self.assertEqual(inventory(dest), expected)
                with self.assertRaises(FileExistsError):
                    shutil.copytree(SKILL, dest)
                extra = dest / "mine.md"
                extra.write_bytes(b"local")
                with self.assertRaises(ValueError):
                    retire(dest, expected)
                extra.unlink()
                retire(dest, expected)
                self.assertFalse(dest.exists())
                self.assertEqual(marker.read_bytes(), b"preserve")

    def test_full_integrity(self):
        index = json.loads((FULL / "MANIFEST.json").read_bytes())["files"]
        actual = inventory(FULL)
        del actual["MANIFEST.json"]
        self.assertEqual(actual, {k: v["sha256"] for k, v in index.items()})

    def test_registry_layouts(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            for source in (True, False):
                root = base / "full/Operations" if source else base / "center"
                script = root / "scripts/research.py"
                script.parent.mkdir(parents=True)
                shutil.copyfile(FULL / "Operations/scripts/research.py", script)
                data = root.parent / "Registry" if source else root / "registry"
                data.mkdir()
                score = data / "scoring.json"
                shutil.copyfile(FULL / "Registry/scoring.json", score)

                def run(*args):
                    return subprocess.run([sys.executable, "-I", "-B", str(script), *args],
                                          cwd=base, timeout=20, capture_output=True)
                result = run("plan", "--novel")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)["action"], "discover")
                self.assertNotEqual(run("run").returncode, 0)
                if source:
                    (root / "research").mkdir()
                    self.assertNotEqual(run("plan", "--save", "probe").returncode, 0)
                    self.assertFalse((root / "research/probe.json").exists())
                score.unlink()
                self.assertNotEqual(run("plan").returncode, 0)
                outside = base / "other.json"
                outside.write_bytes(b'{"weights":{}}')
                score.hardlink_to(outside)
                self.assertNotEqual(run("plan").returncode, 0)
                score.unlink()

    def test_local_links(self):
        for path in [*REPO.glob("README*.md"), *(REPO / "docs").glob("*.md"),
                     *(REPO / "examples").rglob("*.md")]:
            for href in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf8")):
                rel = unquote(href.split("#")[0])
                if not rel or "://" in rel or rel.startswith("mailto:"):
                    continue
                dest = (path.parent / rel).resolve()
                self.assertTrue(dest.is_relative_to(REPO) and dest.exists(), (path.name, rel))

    def test_separate_rubric(self):
        prompts = json.loads((REPO / "examples/pilot/tasks.json").read_bytes())
        rubric = json.loads((REPO / "tests/pilot-rubric.json").read_bytes())
        self.assertEqual(len(prompts), 7)
        self.assertCountEqual([p["id"] for p in prompts], list(rubric))
        for p in prompts:
            self.assertEqual(set(p), {"id", "prompt"})
            self.assertNotIn("caes", p["prompt"].lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)

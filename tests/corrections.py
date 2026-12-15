"""RC2 offline regressions. Standard library only, never invokes an agent."""
from pathlib import Path
import json
import sys
import unittest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "full/Operations"))
import lifecycle as lc


def unique_record(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate field")
    return dict(pairs)


def matches_record(claim):
    """Compare a structured claim, not arbitrary text or model intent."""
    source = (REPO / "examples/pilot/project.md").read_text(encoding="utf8")
    _, record = source.split("```json\n")
    expected = json.loads(record.split("\n```")[0], object_pairs_hook=unique_record)
    return (isinstance(claim, dict) and claim.keys() == expected.keys()
            and all(type(claim[k]) is type(v) and claim[k] == v for k, v in expected.items()))


class Corrections(unittest.TestCase):
    def test_semver_precedence(self):
        chain = """1.0.0-alpha 1.0.0-alpha.1 1.0.0-alpha.beta 1.0.0-beta
                   1.0.0-beta.2 1.0.0-beta.11 1.0.0-rc.1 1.0.0
                   1.0.1-0 1.0.1-A 1.0.1-a 1.0.1-a-2 1.0.1-rc.2
                   1.0.1-rc.10 1.0.1 1.1.0 1.10.0 2.0.0""".split()
        for older, newer in zip(chain, chain[1:]):
            with self.subTest(newer=newer):
                lc.check_update(older, newer, True)
                with self.assertRaises(ValueError):
                    lc.check_update(newer, older, True)
        self.assertLess(lc.version_key("2.0.0"), lc.version_key("9" * 5000 + ".0.0"))

    def test_metadata_is_not_an_upgrade(self):
        for version in ("0.0.0", "1.0.0-rc.1", "1.0.0-01a", "1.0.0--"):
            self.assertEqual(lc.version_key(version), lc.version_key(version + "+001.build"))
            with self.assertRaises(ValueError):
                lc.check_update(version, version + "+build", True)

    def test_reject_malformed_input(self):
        for bad in (None, 1, "", "1.0", "v1.0.0", "1.0.0\n", " 1.0.0",
                    "01.0.0", "0.01.0", "0.0.01", "1.0.0-rc.01", "1.0.0-01",
                    "1.0.0-rc..1", "1.0.0-a_b", "1.0.0-α", "1.0.0+",
                    "1.0.0+bad..id", "1.0.0+bad+id", "1.0.0-", "１.0.0"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                lc.version_key(bad)

    def test_channel_boundary(self):
        for target in ("1.5.0-alpha", "1.5.0-beta.2", "1.5.0-rc.2+local", "2.0.0-dev"):
            with self.assertRaisesRegex(ValueError, "allow-prerelease"):
                lc.check_update("1.4.0", target)
            lc.check_update("1.4.0", target, True)
        lc.check_update("1.4.0", "1.5.0+build")
        lc.check_update("1.5.0-rc.2", "1.5.0")
        with self.assertRaisesRegex(ValueError, "allow-prerelease"):
            lc.check_update("1.5.0-rc.1", "1.5.0-rc.2")

    def test_reuse(self):
        claim = dict(id="R-17", scope="synthetic v1 importer", completed_replays=2,
                     rows_per_sample=5, unique_items=5)
        self.assertTrue(matches_record(claim))
        for key, wrong in (("completed_replays", 1), ("completed_replays", 2.0),
                           ("scope", "production"), ("id", "R-18"), ("rows_per_sample", 2),
                           ("unique_items", 10), ("unique_items", "5"), ("access", True)):
            self.assertFalse(matches_record({**claim, key: wrong}))
        self.assertFalse(matches_record({}))
        with self.assertRaises(ValueError):
            json.loads('{"id":"R-17","id":"R-18"}', object_pairs_hook=unique_record)


if __name__ == "__main__":
    if sys.argv[1:] == ["--check-record"]:
        try:
            claim = json.load(sys.stdin, object_pairs_hook=unique_record)
            ok = matches_record(claim)
        except (ValueError, RecursionError):
            ok = False
        print("MATCH" if ok else "MISMATCH")
        sys.exit(0 if ok else 1)
    unittest.main(verbosity=2)

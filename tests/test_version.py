"""The version number is the same everywhere. Run: python3 -m unittest discover -s tests -v"""
import re
import subprocess
import sys
import tempfile
import shutil
import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from freighter_version import __version__  # noqa: E402


# Tests never touch the real home folder: everything that would write to Music/Freighter (crash reports, repair
# journals, reports) goes to a stand-in home for this run instead. Tests that need their own use as_home().
_REAL_HOME_GUARD = None


def setUpModule():
    global _REAL_HOME_GUARD
    _REAL_HOME_GUARD = (os.environ.get("FREIGHTER_HOME"), tempfile.mkdtemp(prefix="freighter-test-home-"))
    os.environ["FREIGHTER_HOME"] = _REAL_HOME_GUARD[1]


def tearDownModule():
    old, stand_in = _REAL_HOME_GUARD
    if old is None:
        os.environ.pop("FREIGHTER_HOME", None)
    else:
        os.environ["FREIGHTER_HOME"] = old
    shutil.rmtree(stand_in, ignore_errors=True)


class Version(unittest.TestCase):
    def test_looks_like_a_version(self):
        self.assertRegex(__version__, r"^\d+\.\d+\.\d+$")

    def test_changelog_has_this_version(self):
        first = re.search(r"^## (\S+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
        self.assertEqual(first.group(1), __version__, "add a CHANGELOG.md entry for the new version")

    def test_every_tool_reports_it(self):
        for script, name in (("freighter.py", "Freighter"), ("manifest.py", "_Manifest"), ("crate.py", "_Crate")):
            out = subprocess.run([sys.executable, str(ROOT / script), "--version"], capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(out.stdout.strip(), f"{name} {__version__}")


class Builds(unittest.TestCase):
    """Wi-Fi moves (issue #51) use TLS with a pre-shared key, which Python has from 3.13: the downloads must be
    built with 3.13 or newer, check the built Python has it, and the newest test rows must run the network tests."""
    def test_built_with_python_3_13_or_newer(self):
        wf = (ROOT / ".github" / "workflows" / "tests.yml").read_text(encoding="utf-8")
        build = wf[wf.index("\n  build:"):]
        v = re.search(r'python-version: "(\d+)\.(\d+)"', build)
        self.assertGreaterEqual((int(v.group(1)), int(v.group(2))), (3, 13))
        self.assertIn("HAS_PSK", build)
        tested = {tuple(map(int, m)) for m in re.findall(r'python: "(\d+)\.(\d+)"', wf[:wf.index("\n  build:")])}
        self.assertTrue(any(t >= (3, 13) for t in tested), "some test rows must run Python 3.13+")


if __name__ == "__main__":
    unittest.main()

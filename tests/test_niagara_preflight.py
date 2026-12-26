"""Regression tests for the static NiagaraOS preflight checker."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]
CHECKER = REPO / "tools" / "niagara_preflight.py"

MANIFEST = """<?xml version="1.0"?>
<manifest>
  <project name="oddhap/android_device_samsung_gta3xlwifi" path="device/samsung/gta3xlwifi" revision="e6ef2fedeabe88b28d1899d4f865a05639c4c7ec"/>
  <project name="oddhap/android_kernel_samsung_gta3xlwifi" path="kernel/samsung/gta3xlwifi" revision="669b9584e678ce5865ed38e04c24639082d78de1"/>
  <project name="oddhap/android_vendor_samsung_gta3xlwifi" path="vendor/samsung/gta3xlwifi" revision="29e8615b2f4af1da936bd791af45cd9632c286f7"/>
</manifest>
"""
BUILD = """jobs:
  build-gta3xlwifi:
    if: ${{ false }} # disabled
    steps:
      - run: echo safe
"""
PREFLIGHT = """permissions:
  contents: read
jobs:
  static:
    steps:
      - run: python3 tools/niagara_preflight.py
"""
SOURCE_AUDIT = """1,430 projects
25 platform patches
firmware
licensing
"""
BASELINE_AUDIT = """does not contain a flashable ROM
Do not run the existing NiagaraOS workflow
"""


class NiagaraPreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "tools").mkdir()
        (self.root / ".github/workflows").mkdir(parents=True)
        (self.root / "docs").mkdir()
        shutil.copy2(CHECKER, self.root / "tools/niagara_preflight.py")
        self.write("gta3xlwifi.xml", MANIFEST)
        self.write(".github/workflows/build-rom.yml", BUILD)
        self.write(".github/workflows/niagara-preflight.yml", PREFLIGHT)
        self.write("docs/ARM64_SOURCE_REQUIREMENTS.md", SOURCE_AUDIT)
        self.write("docs/ARM64_BASELINE_AUDIT.md", BASELINE_AUDIT)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def run_checker(self):
        return subprocess.run(
            [sys.executable, str(self.root / "tools/niagara_preflight.py")],
            text=True, capture_output=True, check=False,
        )

    def test_valid_static_fixture_passes(self):
        result = self.run_checker()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("static checks passed", result.stdout)

    def test_wrong_device_revision_is_blocked(self):
        self.write("gta3xlwifi.xml", MANIFEST.replace(
            "e6ef2fedeabe88b28d1899d4f865a05639c4c7ec", "deadbeef"
        ))
        result = self.run_checker()
        self.assertEqual(result.returncode, 1)
        self.assertIn("Manifest pin mismatch", result.stdout)

    def test_enabled_rom_build_is_blocked(self):
        self.write(".github/workflows/build-rom.yml", BUILD.replace(
            "if: ${{ false }}", "if: ${{ true }}"
        ))
        result = self.run_checker()
        self.assertEqual(result.returncode, 1)
        self.assertIn("not explicitly disabled", result.stdout)

    def test_unpinned_download_pattern_is_blocked(self):
        self.write(".github/workflows/build-rom.yml", BUILD + "\n# latest/download\n")
        result = self.run_checker()
        self.assertEqual(result.returncode, 1)
        self.assertIn("latest/download", result.stdout)

    def test_preflight_write_permission_is_blocked(self):
        self.write(".github/workflows/niagara-preflight.yml",
                   PREFLIGHT.replace("contents: read", "contents: write"))
        result = self.run_checker()
        self.assertEqual(result.returncode, 1)
        self.assertIn("read-only", result.stdout)

    def test_missing_firmware_audit_topic_is_blocked(self):
        self.write("docs/ARM64_SOURCE_REQUIREMENTS.md", "1,430 projects\n")
        result = self.run_checker()
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing required topic", result.stdout)


if __name__ == "__main__":
    unittest.main()

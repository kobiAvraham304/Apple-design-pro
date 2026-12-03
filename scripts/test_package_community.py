import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'package_community.py'


class CommunityPackageTests(unittest.TestCase):
    def test_portable_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / 'first.zip'
            second = Path(tmp) / 'second.zip'
            for output in (first, second):
                subprocess.run([sys.executable, str(SCRIPT), str(output)], check=True)
            self.assertEqual(hashlib.sha256(first.read_bytes()).digest(),
                             hashlib.sha256(second.read_bytes()).digest())
            with ZipFile(first) as archive:
                self.assertIsNone(archive.testzip())
                expected = subprocess.check_output(
                    ['git', 'ls-files', '-z', '--', 'skills/apple-design-pro'],
                    cwd=ROOT,
                ).decode().strip('\0').split('\0')
                self.assertEqual(set(archive.namelist()), {
                    name.removeprefix('skills/apple-design-pro/') for name in expected
                })
                self.assertTrue(archive.read('SKILL.md').startswith(b'---\nname: apple-design-pro\n'))

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'existing.zip'
            out.write_bytes(b'keep')
            proc = subprocess.run([sys.executable, str(SCRIPT), str(out)], capture_output=True)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn(b'already exists', proc.stderr)
            self.assertEqual(out.read_bytes(), b'keep')


if __name__ == '__main__':
    unittest.main()

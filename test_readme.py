import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class ReadmeExample(unittest.TestCase):
    def test_documented_output(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertIn('python3 linux-psi.py 60 < example.txt', readme.splitlines())
        expected = readme.split('```text\n', 1)[1].split('```', 1)[0]
        result = subprocess.run(
            [sys.executable, 'linux-psi.py', '60'],
            cwd=ROOT,
            input=(ROOT / 'example.txt').read_text(encoding='utf-8'),
            capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.rstrip('\n'), expected.rstrip('\n'))

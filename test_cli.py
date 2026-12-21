import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-psi.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_regression(self):
        for bad in ('NaN', 'inf', '-1', '100.01'):
            self.check([], 'some avg10=' + bad, None)
        self.check([], 'full avg10=100', 'full: 100.00% stalled over 10s')

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        result = subprocess.run(
            [sys.executable, SCRIPT, *[]], input='some avg10=1 avg10=2',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')
        result = subprocess.run(
            [sys.executable, SCRIPT, *[]], input='some broken avg10=0',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')

    def test_json_lines(self):
        args = ['--jsonl', '60']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='some avg60=0.51',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'kind': 'some', 'window_seconds': 60, 'stalled_percent': 0.51}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['10'], 'some avg10=1.2', 'some: 1.20% stalled over 10s')
        self.check(['20'], '', None)

if __name__ == '__main__':
    unittest.main()

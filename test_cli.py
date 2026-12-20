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

    def test_examples(self):
        self.check(['10'], 'some avg10=1.2', 'some: 1.20% stalled over 10s')
        self.check(['20'], '', None)

if __name__ == '__main__':
    unittest.main()

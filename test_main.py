import json
import subprocess
import sys
import unittest
from pathlib import Path
from main import transform


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(transform('2026-01-02\n2026-01-01\n2026-01-04'), {'days': 2, 'start': '2026-01-01', 'end': '2026-01-02'})

    def test_boundary(self):
        self.assertEqual(transform(''), {'days': 0, 'start': None, 'end': None})

    def test_pipe(self):
        run = subprocess.run([sys.executable, "main.py"], input='2026-01-02\n2026-01-01\n2026-01-04',
                             text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), {'days': 2, 'start': '2026-01-01', 'end': '2026-01-02'})

    def test_file(self):
        output = subprocess.check_output([sys.executable, "main.py", "example.txt"])
        self.assertEqual(json.loads(output), {'days': 2, 'start': '2026-01-01', 'end': '2026-01-02'})


if __name__ == "__main__":
    unittest.main()

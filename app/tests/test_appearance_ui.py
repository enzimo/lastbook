"""Focused checks for the appearance controller and markup contracts (requires Node)."""
from pathlib import Path
import shutil
import subprocess
import unittest

NODE = shutil.which('node')


@unittest.skipUnless(NODE, 'needs node on PATH')
class AppearanceUI(unittest.TestCase):
    def test_appearance_behavior(self):
        result = subprocess.run([NODE, str(Path(__file__).with_name('appearance_ui_test.mjs'))],
                                capture_output=True, text=True, encoding='utf-8', timeout=20)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()

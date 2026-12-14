from pathlib import Path
import subprocess
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[1] / "scripts/check-public-worklogs.ps1"


class PublicCheck(unittest.TestCase):
    def scan(self, body, expected, line=None):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "note[1].md").write_text(body, encoding="utf-8")
            result = subprocess.run(["pwsh", "-NoProfile", "-File", str(CHECK)],
                                    cwd=tmp, capture_output=True, text=True)
            self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
            if line:
                self.assertIn(f"note[1].md:{line}: personal-or-customer-identifier", result.stdout)

    def test_single_line(self):
        self.scan("Customer ID (label only)", 1, 1)

    def test_utf8_multiline(self):
        self.scan("Title\n客户姓名", 1, 2)

    def test_single_unicode_line(self):
        self.scan("只有字段名 订单号", 1, 1)

    def test_safe(self):
        self.scan("A public note.", 0)

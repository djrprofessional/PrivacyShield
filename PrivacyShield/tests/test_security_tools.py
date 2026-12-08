import unittest
import tempfile
from pathlib import Path
from scripts.pii_scanner import scan
from scripts.risk_calculator import assess
from scripts.file_integrity_checker import digest
from scripts.password_strength_checker import feedback

class SecurityToolsTests(unittest.TestCase):
    def test_scan(self):
        self.assertEqual(scan("a@example.com 202-555-0101"), {"email": 1, "phone": 1})
        self.assertEqual(scan("nothing"), {"email": 0, "phone": 0})
    def test_risk(self):
        self.assertEqual(assess(4, 5), (20, "High"))
        self.assertEqual(assess(1, 5), (5, "Low"))
        self.assertEqual(assess(2, 3), (6, "Medium"))
        with self.assertRaises(ValueError):
            assess(0, 5)
    def test_integrity(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "demo.txt"
            p.write_bytes(b"abc")
            self.assertEqual(digest(p), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
            before = digest(p)
            p.write_bytes(b"abcd")
            self.assertNotEqual(before, digest(p))
    def test_password(self):
        self.assertIn("15 characters", feedback("short")[0])
        self.assertIn("Basic checks passed", feedback("fictional demo phrase only")[0])

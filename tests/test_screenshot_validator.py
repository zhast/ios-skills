"""Test on macOS with synthetic fixtures; never touches app or customer data."""
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

VALIDATOR=Path(__file__).resolve().parents[1]/"skills/ios-app-store-screenshots/scripts/validate_screenshots.py"

def fixture(path, alpha=False, color=24):
    def chunk(kind, data):
        return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
    pixel=bytes([color, 32, 26]+([255] if alpha else []))
    png=b"\x89PNG\r\n\x1a\n"
    png+=chunk(b"IHDR",struct.pack(">2I5B",8,12,8,6 if alpha else 2,0,0,0))
    png+=chunk(b"IDAT",zlib.compress((b"\x00"+pixel*8)*12))+chunk(b"IEND",b"")
    path.write_bytes(png)

@unittest.skipUnless(Path("/usr/bin/sips").exists(),"requires macOS sips")
class ScreenshotValidatorTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.a=self.root/"a.png"
        self.b=self.root/"b.png"
        self.alpha=self.root/"alpha.png"
        fixture(self.a)
        fixture(self.b,color=100)
        fixture(self.alpha,alpha=True)

    def tearDown(self):
        self.temp.cleanup()

    def inspect(self, files, size="8x12"):
        result=subprocess.run([sys.executable,str(VALIDATOR),"--size",size,*map(str,files)],capture_output=True,text=True,check=False)
        data=json.loads(result.stdout)
        self.assertEqual(result.returncode,0 if data["passed"] else 1)
        return data

    def test_valid(self):
        self.assertTrue(self.inspect([self.a,self.b])["passed"])

    def test_alpha(self):
        self.assertFalse(self.inspect([self.alpha])["passed"])

    def test_dimensions(self):
        self.assertFalse(self.inspect([self.a],"9x12")["passed"])

    def test_duplicate(self):
        self.assertFalse(self.inspect([self.a,self.a])["passed"])

    def test_invalid_file(self):
        bad=self.root/"bad.png"
        bad.write_text("not an image")
        self.assertFalse(self.inspect([bad])["passed"])

    def test_slot_limit(self):
        result=self.inspect([self.a]*11)
        self.assertTrue(result["slot_errors"])

if __name__=="__main__":
    unittest.main()

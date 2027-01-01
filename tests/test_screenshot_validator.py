"""Test on macOS with synthetic fixtures; never touches app or customer data."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import zlib

VALIDATOR=Path(__file__).resolve().parents[1]/"skills/ios-app-store-screenshots/scripts/validate_screenshots.py"

def fixture(path, alpha=False, color=24, text=False, width=8, height=12):
    def chunk(kind, data):
        return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
    pixel=bytes([color, 32, 26]+([255] if alpha else []))
    png=b"\x89PNG\r\n\x1a\n"
    png+=chunk(b"IHDR",struct.pack(">2I5B",width,height,8,6 if alpha else 2,0,0,0))
    if text:
        png+=chunk(b"tEXt",b"Comment\x00synthetic test metadata")
    png+=chunk(b"IDAT",zlib.compress((b"\x00"+pixel*width)*height))+chunk(b"IEND",b"")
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

    def test_separate_display_slots_reject_swapped_assets(self):
        # Tiny synthetic stand-ins: the production slot sizes come from current Apple specs.
        outer = self.root / "outer.png"
        inner = self.root / "inner.png"
        fixture(outer, width=8, height=12)
        fixture(inner, width=14, height=20)
        self.assertTrue(self.inspect([outer], "8x12")["passed"])
        self.assertTrue(self.inspect([inner], "14x20")["passed"])
        self.assertFalse(self.inspect([inner], "8x12")["passed"])
        self.assertFalse(self.inspect([outer], "14x20")["passed"])

    def test_duplicate(self):
        self.assertFalse(self.inspect([self.a,self.a])["passed"])

    def test_invalid_file(self):
        bad=self.root/"bad.png"
        bad.write_text("not an image")
        self.assertFalse(self.inspect([bad])["passed"])

    def test_metadata_warning(self):
        tagged = self.root / "tagged.png"
        fixture(tagged, text=True)
        before = tagged.read_bytes()
        result = self.inspect([tagged])
        self.assertTrue(result["passed"])  # privacy warning, not an App Store-size failure
        self.assertIn("png_text", result["images"][0]["metadata_flags"])
        self.assertTrue(result["images"][0]["warnings"])
        self.assertEqual(tagged.read_bytes(), before)
        self.assertNotIn("synthetic test metadata", json.dumps(result))

    def test_profile_and_no_metadata(self):
        item = self.inspect([self.a])["images"][0]
        self.assertIn("profile_family", item)
        self.assertIn("color_space", item)
        self.assertEqual(item["metadata_flags"], [])

    def test_jpeg_exif_header(self):
        # Add a synthetic empty TIFF EXIF marker to a real locally converted JPEG.
        jpeg = self.root / "meta.jpg"
        subprocess.run(["/usr/bin/sips", "-s", "format", "jpeg", str(self.a), "--out", str(jpeg)],
                       check=True, capture_output=True)
        body = b"Exif\x00\x00" + b"II\x2a\x00\x08\x00\x00\x00\x00\x00\x00\x00\x00\x00"
        jpeg.write_bytes(jpeg.read_bytes()[:2] + b"\xff\xe1" + struct.pack(">H", len(body)+2) + body + jpeg.read_bytes()[2:])
        result = self.inspect([jpeg])
        self.assertTrue(result["passed"])
        self.assertIn("exif", result["images"][0]["metadata_flags"])

    def test_slot_limit(self):
        result=self.inspect([self.a]*11)
        self.assertTrue(result["slot_errors"])

class PortablePreflightTest(unittest.TestCase):
    def test_non_macos_error(self):
        spec = importlib.util.spec_from_file_location("validator", VALIDATOR)
        validator = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(validator)
        output = io.StringIO()
        with mock.patch.object(sys, "argv", ["validator", "--size", "8x12", "example.png"]), \
             mock.patch.object(Path, "is_file", return_value=False), contextlib.redirect_stdout(output):
            code = validator.main()
        result = json.loads(output.getvalue())
        self.assertEqual(code, 1)
        self.assertFalse(result["passed"])
        self.assertIn("macOS", result["slot_errors"][0])

if __name__=="__main__":
    unittest.main()

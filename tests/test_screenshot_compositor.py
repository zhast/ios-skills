"""Compile the original macOS compositor and check real rendered PNG pixels."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest
import zlib

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/ios-app-store-screenshots/scripts"


def fixture(path, width=12, height=20, alpha=False):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind+data)&0xffffffff)
    top, bottom = bytes((255, 0, 0)), bytes((0, 0, 255))
    def row(y):
        px = top if y < height//2 else bottom
        return b"\0" + (px + (b"\xff" if alpha else b""))*width
    path.write_bytes(b"\x89PNG\r\n\x1a\n"+
        chunk(b"IHDR", struct.pack(">2I5B", width, height, 8, 6 if alpha else 2, 0, 0, 0))+
        chunk(b"sRGB", b"\0")+chunk(b"tEXt", b"Comment\0synthetic fixture")+
        chunk(b"IDAT", zlib.compress(b"".join(row(y) for y in range(height))))+chunk(b"IEND", b""))


def rgb_rows(path):
    data = path.read_bytes()
    pos, idat, kinds = 8, b"", set()
    while pos < len(data):
        length = struct.unpack_from(">I", data, pos)[0]
        kind, body = data[pos+4:pos+8], data[pos+8:pos+8+length]
        kinds.add(kind)
        if kind == b"IHDR":
            w,h,depth,mode,_,_,interlace = struct.unpack(">2I5B", body)
            assert (depth, mode, interlace) == (8,2,0)
        elif kind == b"IDAT":
            idat += body
        pos += length+12
    raw = zlib.decompress(idat)
    stride = w*3
    rows = []
    previous = bytearray(stride)
    def paeth(a,b,c):
        p = a+b-c
        return min((a,b,c), key=lambda x: abs(p-x))
    for y in range(h):
        offset = y*(stride+1)
        kind = raw[offset]
        line = bytearray(raw[offset+1:offset+1+stride])
        for x, value in enumerate(line):
            left = line[x-3] if x >= 3 else 0
            up = previous[x]
            up_left = previous[x-3] if x >= 3 else 0
            predictor = (0, left, up, (left+up)//2, paeth(left,up,up_left))[kind]
            line[x] = (value+predictor) & 255
        rows.append(line)
        previous = line
    return w,h,rows,kinds


@unittest.skipUnless(shutil.which("swiftc") and Path("/usr/bin/sips").exists(),
                     "requires macOS Swift/CoreGraphics")
class ScreenshotCompositorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.compile_dir = tempfile.TemporaryDirectory()
        root = Path(cls.compile_dir.name)
        cls.exe = root/"compose"
        cache = root/"cache"
        cache.mkdir()
        env = dict(os.environ, CLANG_MODULE_CACHE_PATH=str(cache))
        subprocess.run(["swiftc", "-module-cache-path", str(cache),
                        str(SCRIPTS/"compose_screenshot.swift"), "-o", str(cls.exe)],
                       check=True, capture_output=True, env=env)

    @classmethod
    def tearDownClass(cls):
        cls.compile_dir.cleanup()

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.source, self.output, self.recipe = (self.root/n for n in ("native.png","panel.png","recipe.json"))
        fixture(self.source)
        self.spec = {"width":400,"height":740,"background":"#101214",
                     "foreground":"#FFFFFF","accent":"#C0FF40","headline":["Native UI","Real pixels"]}

    def tearDown(self):
        self.tmp.cleanup()

    def compose(self, expect=True):
        self.recipe.write_text(json.dumps(self.spec))
        r = subprocess.run([str(self.exe),str(self.source),str(self.output),str(self.recipe)],
                           capture_output=True,text=True,check=False)
        self.assertEqual(r.returncode,0 if expect else 1,r.stderr)
        return json.loads(r.stdout) if expect else r.stderr

    def test_render_preserves_unscaled_pixels_orientation_and_hashes(self):
        before = self.source.read_bytes()
        receipt = self.compose()
        self.assertEqual(receipt["source_sha256"],hashlib.sha256(before).hexdigest())
        self.assertEqual(receipt["output_sha256"],hashlib.sha256(self.output.read_bytes()).hexdigest())
        self.assertEqual(self.source.read_bytes(),before)
        self.assertEqual(receipt["scale"],1)
        x,y,w,h = receipt["ui_rect_top_left"]
        self.assertEqual((w,h),(12,20))
        ow,oh,rows,kinds = rgb_rows(self.output)
        self.assertEqual((ow,oh),(400,740))
        self.assertFalse(kinds & {b"eXIf",b"tEXt",b"iTXt",b"zTXt"})
        for offset in range(h):
            expected = bytes((255,0,0) if offset < h//2 else (0,0,255))*w
            self.assertEqual(rows[y+offset][x*3:(x+w)*3],expected)
        self.assertEqual(rows[-1][:3],bytes((16,18,20)))

    def test_scaled_native_capture_stays_inside_canvas(self):
        fixture(self.source,width=600,height=1000)
        receipt = self.compose()
        x,y,w,h = receipt["ui_rect_top_left"]
        self.assertLess(receipt["scale"],1)
        self.assertGreater(x,0); self.assertGreater(y,0)
        self.assertLess(x+w,400); self.assertLess(y+h,740)
        self.assertLessEqual(abs(w/h-0.6),0.005)
        _,_,rows,_=rgb_rows(self.output)
        self.assertEqual(rows[y+h//4][(x+w//2)*3:(x+w//2)*3+3],bytes((255,0,0)))
        self.assertEqual(rows[y+3*h//4][(x+w//2)*3:(x+w//2)*3+3],bytes((0,0,255)))

    def test_existing_output_not_overwritten(self):
        self.output.write_bytes(b"existing")
        self.compose(expect=False)
        self.assertEqual(self.output.read_bytes(),b"existing")

    def test_alpha_and_tiny_copy_rejected(self):
        fixture(self.source,alpha=True)
        self.assertIn("opaque RGB",self.compose(expect=False))
        fixture(self.source)
        self.spec["headline"]=["Too long "*100]
        self.assertIn("Headline",self.compose(expect=False))
        self.assertFalse(self.output.exists())

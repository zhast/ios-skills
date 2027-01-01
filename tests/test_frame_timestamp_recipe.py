"""Optional offline VFR extraction regression; no media or new runtime dependency."""
import json
import shutil
import struct
import subprocess
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                     "Optional FFmpeg/FFprobe are not installed")
class FrameTimestampRecipeTests(unittest.TestCase):
    def test_passthrough_retains_decoded_frame_count_and_vfr_timestamps(self):
        help_text = subprocess.check_output(["ffmpeg", "-hide_banner", "-h", "full"],
                                            stderr=subprocess.STDOUT)
        if b"-fps_mode" not in help_text:
            self.skipTest("Installed FFmpeg does not support fps_mode")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            movie = root / "fixture.mkv"
            # A fictional pattern, deliberately sampled at uneven time intervals.
            subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
                            "-i", "testsrc2=size=160x120:rate=12:duration=2",
                            "-vf", "select='not(mod(n,3))+eq(mod(n,5),1)'",
                            "-fps_mode", "vfr", "-c:v", "ffv1", str(movie)], check=True)
            out = root / "frames"
            out.mkdir()
            info = json.loads(subprocess.check_output([
                "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames",
                "-show_entries", "frame=pts_time,best_effort_timestamp_time,duration_time",
                "-of", "json", str(movie)]))["frames"]
            pts = [Decimal(frame["pts_time"]) for frame in info]
            self.assertEqual(len(pts), 11)
            deltas = [b - a for a, b in zip(pts, pts[1:])]
            self.assertGreater(len(set(deltas)), 1, "Fixture must actually be VFR")
            self.assertTrue(all(delta > 0 for delta in deltas))
            subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(movie),
                            "-map", "0:v:0", "-fps_mode", "passthrough", "-start_number", "0",
                            str(out / "frame-%06d.png")], check=True)
            images = sorted(out.glob("frame-*.png"))
            self.assertEqual(len(images), len(info))
            self.assertEqual([p.name for p in images],
                             [f"frame-{i:06d}.png" for i in range(len(info))])
            sheet = out / "sheet.png"
            subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error",
                            "-start_number", "0", "-i", str(out / "frame-%06d.png"),
                            "-vf", "select='eq(n,0)+eq(n,4)+eq(n,10)',scale=240:-2,tile=3x1",
                            "-frames:v", "1", str(sheet)], check=True)
            data = sheet.read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack(">II", data[16:24]), (720, 180))


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Read-only Apple screenshot slot preflight for macOS. Supply accepted sizes."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import struct
import sys

def dimensions(value):
    if not re.fullmatch(r"[1-9][0-9]*[xX][1-9][0-9]*", value):
        raise argparse.ArgumentTypeError("expected WIDTHxHEIGHT")
    return tuple(map(int, value.lower().split("x")))

def metadata_flags(data):
    """Flag optional metadata containers without retaining or printing their contents.

    This is a conservative preflight, not a full EXIF/GPS parser.
    """
    flags = set()
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        offset = 8
        while offset + 12 <= len(data):
            length = struct.unpack_from(">I", data, offset)[0]
            end = offset + length + 12
            if end > len(data):
                flags.add("png_chunk_truncated")
                break
            kind = data[offset + 4:offset + 8]
            if kind == b"eXIf":
                flags.add("exif")
            elif kind in (b"tEXt", b"zTXt", b"iTXt"):
                flags.add("png_text")
            if kind == b"IEND":
                break
            offset = end
    elif data.startswith(b"\xff\xd8"):
        offset = 2
        # Examine JPEG header segments until entropy-coded scan data begins.
        while offset < len(data) and data[offset] == 0xff:
            while offset < len(data) and data[offset] == 0xff:
                offset += 1
            if offset == len(data):
                break
            marker = data[offset]
            offset += 1
            if marker in (0xda, 0xd9):  # start of scan/end of image
                break
            if marker == 0x01 or 0xd0 <= marker <= 0xd7:
                continue  # standalone markers
            if offset + 2 > len(data):
                flags.add("jpeg_header_truncated")
                break
            length = struct.unpack_from(">H", data, offset)[0]
            if length < 2 or offset + length > len(data):
                flags.add("jpeg_header_truncated")
                break
            payload = data[offset + 2:offset + length]
            if marker == 0xe1:
                flags.add("exif" if payload.startswith(b"Exif\x00\x00") else "jpeg_app1")
            elif marker == 0xed:
                flags.add("jpeg_app13")
            elif marker == 0xfe:
                flags.add("jpeg_comment")
            offset += length
    return sorted(flags)

def inspect(path, accepted, seen):
    errors, warnings = [], []
    report = {"file": str(path), "errors": errors, "warnings": warnings}
    if not path.is_file():
        errors.append("not a file")
        return report
    try:
        result = subprocess.run(
            ["/usr/bin/sips", "-g", "pixelWidth", "-g", "pixelHeight", "-g", "format",
             "-g", "hasAlpha", "-g", "space", "-g", "profile", str(path.resolve())],
            check=True, capture_output=True, text=True, timeout=15,
        )
        props = dict(re.findall(
            r"^\s+(pixelWidth|pixelHeight|format|hasAlpha|space|profile):\s*(.*?)\s*$",
            result.stdout, re.M,
        ))
        size = (int(props["pixelWidth"]), int(props["pixelHeight"]))
        fmt, alpha = props["format"].lower(), props["hasAlpha"].lower()
        color_space, profile = props.get("space"), props.get("profile")
        # Profile names can be custom; avoid including raw metadata or embedded names
        # in the report. Record only a safe known family or the need for review.
        pname = (profile or "").lower()
        if "srgb" in pname:
            family = "sRGB"
        elif "display p3" in pname:
            family = "Display P3"
        elif pname in ("", "<nil>", "none", "untagged", "unknown"):
            family = "unknown/untagged"
        else:
            family = "other (review)"
        report.update(size=list(size), format=fmt, alpha=alpha, color_space=color_space,
                      profile_family=family)
        if size not in accepted:
            errors.append("dimensions not approved for the selected slot")
        if fmt not in ("png", "jpeg") or path.suffix.lower() not in (".png", ".jpg", ".jpeg"):
            errors.append("use PNG or JPEG")
        if alpha not in ("no", "false", "0"):
            errors.append("alpha channel present or could not be confirmed absent")
        if (color_space or "").lower() not in ("rgb", "srgb"):
            warnings.append("non-RGB or unknown color space: inspect intended export")
        if family in ("unknown/untagged", "other (review)"):
            warnings.append("color profile not confirmed as sRGB or Display P3: review color fidelity")
        data = path.read_bytes()
        flags = metadata_flags(data)
        report["metadata_flags"] = flags
        if flags:
            warnings.append("optional metadata or malformed metadata header: review for EXIF, GPS, or text before sharing")
        digest = hashlib.sha256(data).hexdigest()
        report["sha256"] = digest
        if digest in seen:
            errors.append("duplicate image bytes")
        seen.add(digest)
    except (subprocess.SubprocessError, OSError, KeyError, ValueError):
        errors.append("unable to inspect image properties")
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--size", action="append", type=dimensions, required=True, help="accepted WIDTHxHEIGHT (repeat as needed; see official current slot specs)")
    p.add_argument("files", nargs="+", type=Path)
    args=p.parse_args()
    seen=set()
    accepted=set(args.size)
    if not Path("/usr/bin/sips").is_file():
        print(json.dumps({
            "passed": False, "slot_errors": ["This validator requires macOS /usr/bin/sips."], "images": []
        }, indent=2))
        return 1
    checked=[inspect(path, accepted, seen) for path in args.files]
    errors=[] if 1 <= len(checked) <= 10 else ["slot must contain 1–10 images"]
    ok=not errors and all(not item["errors"] for item in checked)
    print(json.dumps({"passed":ok,"slot_errors":errors,"images":checked},indent=2))
    return 0 if ok else 1

if __name__=="__main__":
    sys.exit(main())

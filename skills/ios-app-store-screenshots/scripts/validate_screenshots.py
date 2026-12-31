#!/usr/bin/env python3
"""Read-only Apple screenshot slot preflight for macOS. Supply accepted sizes."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

def dimensions(value):
    if not re.fullmatch(r"[1-9][0-9]*[xX][1-9][0-9]*", value):
        raise argparse.ArgumentTypeError("expected WIDTHxHEIGHT")
    return tuple(map(int, value.lower().split("x")))

def inspect(path, accepted, seen):
    errors=[]
    report={"file":str(path),"errors":errors}
    if not path.is_file():
        errors.append("not a file"); return report
    try:
        result=subprocess.run(["/usr/bin/sips","-g","pixelWidth","-g","pixelHeight","-g","format","-g","hasAlpha",str(path.resolve())], check=True, capture_output=True, text=True, timeout=15)
        props=dict(re.findall(r"^\s+(pixelWidth|pixelHeight|format|hasAlpha):\s*(.*?)\s*$",result.stdout,re.M))
        size=(int(props["pixelWidth"]),int(props["pixelHeight"]))
        fmt=props["format"].lower()
        alpha=props["hasAlpha"].lower()
        report.update(size=list(size), format=fmt, alpha=alpha)
        if size not in accepted: errors.append("dimensions not approved for the selected slot")
        if fmt not in ("png","jpeg") or path.suffix.lower() not in (".png",".jpg",".jpeg"):
            errors.append("use PNG or JPEG")
        if alpha not in ("no","false","0"):
            errors.append("alpha channel present or could not be confirmed absent")
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        report["sha256"]=digest
        if digest in seen: errors.append("duplicate image bytes")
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
    checked=[inspect(path, accepted, seen) for path in args.files]
    errors=[] if 1 <= len(checked) <= 10 else ["slot must contain 1–10 images"]
    ok=not errors and all(not item["errors"] for item in checked)
    print(json.dumps({"passed":ok,"slot_errors":errors,"images":checked},indent=2))
    return 0 if ok else 1

if __name__=="__main__":
    sys.exit(main())

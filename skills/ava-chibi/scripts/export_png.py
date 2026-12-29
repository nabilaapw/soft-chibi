"""Export the agent's own self-contained vector drawing. No network or API key."""
import argparse
import re
import shutil
import struct
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET

def export(source, target):
    data = source.read_text(encoding="utf-8")
    if "<!" in data or "<?" in data or len(data)>2_000_000:
        raise ValueError("Use plain inline SVG without declarations")
    root = ET.fromstring(data)
    if root.get("viewBox") != "0 0 1024 1024":
        raise ValueError("Expected viewBox 0 0 1024 1024")
    tags = "svg g defs path ellipse circle rect polygon polyline line linearGradient radialGradient stop clipPath".split()
    for node in root.iter():
        if node.tag not in {"{http://www.w3.org/2000/svg}"+tag for tag in tags}:
            raise ValueError("Unsupported element " + node.tag)
        for key, value in node.attrib.items():
            if key.lower().startswith("on") or key.endswith("href") or key=="style" or re.search(r'url(?!\(#[a-zA-Z0-9_-]+\))|:|\\', value, re.I):
                raise ValueError("Use local SVG attributes only")
    root.set("width","1024")
    root.set("height","1024")
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    svg = ET.tostring(root)
    try:
        import cairosvg
    except (ImportError, OSError):
        if shutil.which("rsvg-convert"):
            cmd = ["rsvg-convert"]
        elif shutil.which("inkscape"):
            cmd = ["inkscape","--pipe","--export-type=png","--export-filename=-"]
        elif shutil.which("magick") or shutil.which("convert"):
            cmd = [shutil.which("magick") or "convert","-background","none","svg:-","png32:-"]
        else:
            raise SystemExit("PNG renderer unavailable. Deliver the SVG directly.")
        png = subprocess.run(cmd,input=svg,stdout=subprocess.PIPE,check=True,timeout=30).stdout
    else:
        png = cairosvg.svg2png(bytestring=svg)
    if png[:8]!=b"\x89PNG\r\n\x1a\n" or struct.unpack(">II",png[16:24])!=(1024,1024):
        raise ValueError("Invalid PNG")
    target.write_bytes(png)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("source",type=Path)
    parser.add_argument("target",type=Path)
    args=parser.parse_args()
    export(args.source,args.target)

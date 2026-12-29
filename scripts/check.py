"""Validate the portable package without uploading any photos."""
from pathlib import Path
import hashlib, re, struct, sys
root = Path(__file__).resolve().parents[1]
def read(name):
    return (root / name).read_text(encoding="utf-8")
def check(ok, message):
    if not ok:
        sys.exit(message)
skill = read("SKILL.md")
header = skill.split("---", 2)
check(len(header)==3 and header[0]=="" and "name: soft-chibi" in header[1].splitlines() and "description: " in header[1], "Invalid skill metadata")
check("assets/style-v3.png" in skill and "$soft-chibi" in read("agents/openai.yaml"), "Missing skill link")
check("image 1" in read("PROMPT.md") and "Image 2" in read("PROMPT.md"), "Missing image roles")
for link in re.findall(r'\]\(([^)]+)\)', read("README.md")):
    if not link.startswith("https://"):
        check((root/link).is_file(), "Broken link " + link)
data = (root / "assets/style-v3.png").read_bytes()
check(hashlib.sha256(data).hexdigest() == "8b14dc6e84206984e32aaa90f1b533c85773ec2a25effc21ccff23a25a49d6cc", "Reference changed")
w,h=struct.unpack(">II",data[16:24])
check(w==h and data[25]==6, "Expected square RGBA PNG")
print("OK: metadata, links, prompt and reference", w, h)
check("scripts/export_png.py" in skill and "avatar.svg" in skill, "Missing direct SVG fallback")
check("berikan prompt yang sudah diisi" not in skill, "Prompt-only fallback")
compile(read("scripts/export_png.py"),"export_png.py","exec")

for instructions in (skill, read("PROMPT.md")):
    check("themed border" in instructions and "plain pale mint disk" not in instructions, "Missing automatic frame")
check("frame-front" in skill and "frame-back" in skill, "Missing SVG layers")
print("OK: automatic frame instructions")
for instructions in (skill, read("PROMPT.md")):
    for phrase in ("exact expression", "cuff, wrist and palm", "phone grip", "render again and inspect", "satin highlights"):
        check(phrase in instructions, "Missing drawing guidance " + phrase)
print("OK: pose and review instructions")
from xml.etree import ElementTree as ET
template = ET.parse(root/"assets/frame.svg")
clip = template.find(".//{*}clipPath/{*}circle")
check(clip is not None and [clip.get(k) for k in ("cx","cy","r")]==["512","512","470"], "Invalid badge circle")
for path in ("assets/hoodie.png","assets/knit.png","scripts/check_circle.py","scripts/circle.sh"):
    check(path in skill, "Missing instruction "+path)
print("OK: circle geometry and reference routing")

for instructions in (skill, read("PROMPT.md")):
    check("88–92%" in instructions and "54–60%" not in instructions and "48 × 48" in instructions, "AVA composition")

from pathlib import Path
from xml.etree import ElementTree as ET
root = Path(__file__).resolve().parents[1]
folders = sorted((root/'skills').glob('ava-*'))
assert len(folders)==4
frames=set()
for d in folders:
    text=(d/'SKILL.md').read_text()
    assert text.startswith('---\nname: '+d.name+'\n')
    assert d.name in (root/'SKILL.md').read_text()
    assert '$'+d.name in (d/'agents/openai.yaml').read_text()
    for f in ['export_png.py','circle.sh','check_circle.py']:
        assert (d/'scripts'/f).is_file()
    frame=(d/'assets/frame.svg').read_text()
    frames.add(frame)
    circle=ET.fromstring(frame).find('.//{*}clipPath/{*}circle')
    assert circle.attrib==dict(cx='512',cy='512',r='470')
    print(d.name,'OK')
assert len(frames)==4

"""Offline package checks. Uses only the Python standard library."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
skill = root / "saymore" / "SKILL.md"
text = skill.read_text(encoding="utf-8")
front = text.split("---\n")[1]
assert re.search(r"(?m)^name: saymore$", front), "skill name must match directory"
assert re.search(r"(?m)^description: .{1,1024}$", front), "missing description"
assert re.search(r'(?m)^  version: "\d+\.\d+\.\d+"$', front), "missing version"
refs = set(re.findall(r"\]\((references/[^)]+)\)", text))
assert refs == {str(p.relative_to(skill.parent)) for p in (skill.parent/"references").glob("*.md")}
for p in root.rglob("*.md"):
    if ".git" in p.parts: continue
    s = p.read_text(encoding="utf-8")
    assert "\ufffd" not in s, f"bad encoding: {p.name}"
    for link in re.findall(r'\]\(([^)\s]+)\)', s):
        if "://" not in link and not link.startswith("#"):
            assert (p.parent/link.split("#")[0]).exists(), f"bad link in {p.name}: {link}"
for name in ["mark.svg", "banner.svg"]:
    path=root/"assets"/name
    source=path.read_text(encoding="utf-8")
    assert "<!DOCTYPE" not in source and "<!ENTITY" not in source
    svg=ET.fromstring(source)
    assert svg.tag.endswith("}svg") and svg.get("viewBox")
    for e in svg.iter():
        assert e.tag.rsplit("}",1)[-1] not in {"script","foreignObject","image"}
        for k,v in e.attrib.items():
            key=k.rsplit("}",1)[-1].lower()
            assert not key.startswith("on")
            if key=="href": assert v.startswith("#")
assert (root/"LICENSE").read_text(encoding="utf-8").startswith("MIT License")
print("SayMore: metadata, reference links, UTF-8, SVG safety and license OK.")

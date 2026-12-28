"""Check the Chinese book without requiring Quarto or the source repositories."""
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
errors = []
config = (root / "_quarto.yml").read_text(encoding="utf-8")
entries = re.findall(r"^\s*- (\S+\.qmd)$", config, re.M)
if len(entries) != len(set(entries)):
    errors.append("duplicate chapter in _quarto.yml")
for path in (root / "chapters").glob("*.qmd"):
    if str(path.relative_to(root).as_posix()) not in entries:
        errors.append(f"chapter missing from _quarto.yml: {path.name}")

for name in ["index.qmd", "styles/preamble.tex", "filters/pdf-code.lua",
             "labs/orders.html", "images/cover.svg", "images/cover.png", "images/cover.pdf", *entries]:
    p = root / name
    if not p.is_file():
        errors.append(f"missing: {name}")
        continue
    if p.suffix != ".qmd":
        continue
    text = p.read_text(encoding="utf-8")
    for block in re.findall(r"^```json\n(.*?)^```", text, re.M | re.S):
        try:
            json.loads(block)
        except json.JSONDecodeError as exc:
            errors.append(f"{name}: {exc}")
    prose = re.sub(r"^[ \t]*```[^\n]*\n.*?^[ \t]*```", "", text, flags=re.M | re.S)
    for link in re.findall(r"\]\(([^)\s]+)\)", prose):
        if link.startswith(("#", "https:", "http:", "mailto:")):
            continue
        base = root if link.startswith("/") else p.parent
        if not (base / link.lstrip("/").split("#")[0]).is_file():
            errors.append(f"{name}: missing link target {link}")

for svg in (root / "images").glob("*.svg"):
    try:
        ET.parse(svg)
    except ET.ParseError as exc:
        errors.append(f"{svg.name}: {exc}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"OK: {len(entries)} book pages, local links, figures and JSON examples")

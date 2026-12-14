# -*- coding: utf-8 -*-
"""Kiểm tra template .dwt + site .ste: cặp Editable Region, tài nguyên tương đối, XML."""
import pathlib, re, xml.etree.ElementTree as ET
root = pathlib.Path(__file__).resolve().parent.parent
for name in ["hz-client.dwt", "hz-admin.dwt"]:
    p = root / "Templates" / name
    t = p.read_text(encoding="utf-8")
    regions = re.findall(r'BeginEditable\s+"([^"]+)"', t)
    print(name)
    print("  BeginTemplate/EndTemplate:", t.count("BeginTemplate"), t.count("EndTemplate"))
    print("  BeginEditable/EndEditable:", t.count("BeginEditable"), t.count("EndEditable"))
    print("  regions:", regions)
    missing = []
    for ref in re.findall(r'(?:src|href)="([^"#][^"]*)"', t):
        if ref.startswith(("http", "data:", "mailto:")):
            continue
        target = (root / "Templates" / ref.split("?")[0]).resolve()
        if not target.exists():
            missing.append(ref)
    print("  missing relative targets:", missing)
ET.parse(str(root / "hz-noithat.site.ste"))
print("hz-noithat.site.ste: XML valid")
print("site localroot:", re.search(r"localroot><!\[CDATA\[(.*?)\]\]", (root/"hz-noithat.site.ste").read_text(encoding="utf-8")).group(1))

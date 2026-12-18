#!/usr/bin/env python3
"""Inject tokens/tokens.json into the token page, and build one page per component spec.
  site/template.html     → site/index.html
  components/<name>.md   → site/components/<name>.html   (through build_doc.py; adds site/components/img/<name>.png when present)
Run from the repo root:  python3 site/build.py
"""
import json, pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "site")); from nav import nav_html, NAV_CSS, component_pages
tok = json.dumps(json.load(open(root / "tokens" / "tokens.json")), separators=(",", ":")).replace("</", "<\\/")
src, out = root / "site" / "template.html", root / "site" / "index.html"
out.write_text(src.read_text().replace("__TOKENS__", tok).replace("__NAVCSS__", NAV_CSS).replace("__SITENAV__", nav_html(0, "index.html")))
print("wrote", out.relative_to(root))
subprocess.run([sys.executable, str(root / "tools" / "tokens_to_css.py"), str(root / "site" / "tokens.css")], check=True)
keep = set()
for href, label in component_pages():
    stem = pathlib.Path(href).stem; keep.add(stem + ".html")
    subprocess.run([sys.executable, str(root / "site" / "build_doc.py"), f"components/{stem}.md", f"site/{href}", f"Snabbit Expert {label}", "Orbit component"], check=True, cwd=root)
for old in (root / "site" / "components").glob("*.html"):
    if old.name not in keep: old.unlink(); print("removed", old.relative_to(root))

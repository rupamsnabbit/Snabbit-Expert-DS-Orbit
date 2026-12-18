"""tokens/tokens.json (Orbit, Snabbit Expert) → CSS custom properties.
A Figma name becomes a variable by lower-casing it, joining its parts with "-", and dropping a part that the next
part repeats: Color/bg/fill/fill-brand → --color-bg-fill-brand · Color/text/text → --color-text · Space/400 → --space-400.
Text styles: --text-<style>-size / -line / -weight / -tracking. Shadows: --shadow-<level>.
Usage: python3 tools/tokens_to_css.py <out.css>"""
import json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t = json.load(open(os.path.join(ROOT, "tokens", "tokens.json")))
def var(name):
    parts = [re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-") for p in name.split("/")]
    out = []
    for i, p in enumerate(parts):
        nxt = parts[i + 1] if i + 1 < len(parts) else None
        if nxt and (nxt == p or nxt.startswith(p + "-")): continue
        out.append(p)
    return "--" + "-".join(out)
px = lambda v: "9999px" if v == 99999 else f"{v:g}px"
P = t["primitive"]; lines = [":root {", "  /* generated from tokens/tokens.json (Orbit · Snabbit Expert) — do not edit */"]
for fam, steps in P["color"].items():
    for k, v in steps.items(): lines.append(f"  {var(f'Color/{fam}/{k}')}: {v};")
for grp, pre in (("space", "Space"), ("width", "Width"), ("height", "Height"), ("borderRadius", "Border/Radius"), ("borderWidth", "Border/Width"), ("shadowOffset", "Shadow/Offset"), ("shadowBlur", "Shadow/Blur")):
    for k, v in P[grp].items(): lines.append(f"  {var(f'{pre}/{k}')}: {px(v)};")
def walk(v):
    if isinstance(v, list):
        for x in v: lines.append(f"  {var(x['name'])}: {x['value'] if isinstance(x['value'], str) else px(x['value'])};")
    else:
        for x in v.values(): walk(x)
walk(t["semantic"])
lines.append(f'  --font-sans: "{t["typography"]["fontFamily"]}", "Noto Sans Devanagari", system-ui, sans-serif;')
for s in t["typography"]["styles"]:
    n = var(s["name"]).replace("--", "--text-")
    lines.append(f"  {n}-size: {s['size']}px; {n}-line: {s['lineHeight']}px; {n}-weight: {s['weight']}; {n}-tracking: {s['letterSpacing']:g}px;")
for s in t["elevation"]["styles"]:
    lines.append(f"  {var(s['name'])}: " + ", ".join(f"{l['x']}px {l['y']}px {l['blur']}px {l['spread']}px {l['color']}" for l in s["layers"]) + ";")
for g in t["gradient"]:
    lines.append(f"  {var(g['name'])}: linear-gradient({'to right' if g['direction'] == 'left to right' else 'to bottom'}, " + ", ".join(x["value"] for x in g["stops"]) + ");")
lines.append("}")
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "site", "tokens.css")
open(out, "w").write("\n".join(lines) + "\n"); print(out, len(lines), "lines")

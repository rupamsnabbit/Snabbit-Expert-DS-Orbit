#!/usr/bin/env python3
"""tokens/tokens.json → Paper design tokens, in batches for Paper's create_tokens.

    python3 tools/tokens_to_paper.py <out-dir>      writes paper-0.json, paper-1.json, … (130 tokens each)

Names are the ones site/tokens.css uses (tools/tokens_to_css.py), so a Paper screen and the site read the same
variables: --color-bg-fill-brand, --space-400, --border-radius-300, --size-control-lg, --text-body-lg-semibold-size.
Primitives come first and semantic tokens after them, because Paper accepts an alias (var(--x)) only once --x exists.
Paper has no shadow or gradient token type: Shadow/* and the gradients are copied from the frame (CLAUDE.md, Paper).
--font-sans (Outfit) is left out: every Paper file already has it.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def var(name):
    parts = [re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-") for p in name.split("/")]
    out = []
    for i, p in enumerate(parts):
        nxt = parts[i + 1] if i + 1 < len(parts) else None
        if nxt and (nxt == p or nxt.startswith(p + "-")):
            continue
        out.append(p)
    return "--" + "-".join(out)


def px(v):
    return "9999px" if v == 99999 else f"{v:g}px"


def tokens(t):
    P, out = t["primitive"], []

    def add(name, typ, val, desc=None):
        d = {"name": name, "type": typ, "value": val}
        if desc:
            d["description"] = ("Orbit · " + desc)[:300]
        out.append(d)

    for fam in ["Neutral", "Primary"] + [f for f in P["color"] if f not in ("Neutral", "Primary")]:
        for k, v in P["color"][fam].items():
            add(var(f"Color/{fam}/{k}"), "color", v)
    for grp, pre, typ in (("space", "Space", "spacing"), ("width", "Width", "spacing"), ("height", "Height", "spacing"),
                          ("borderRadius", "Border/Radius", "radius"), ("borderWidth", "Border/Width", "spacing")):
        for k, v in P[grp].items():
            add(var(f"{pre}/{k}"), typ, px(v))
    for s in t["typography"]["styles"]:
        n = var(s["name"]).replace("--", "--text-")
        add(n + "-size", "fontSize", f"{s['size']}px")
        add(n + "-line", "lineHeight", f"{s['lineHeight']}px")
        add(n + "-weight", "fontWeight", s["weight"])
        add(n + "-tracking", "letterSpacing", f"{s['letterSpacing']:g}px")

    def desc(x):
        return x["name"] + ": " + x["description"] if x.get("description") else None

    for items in t["semantic"]["color"].values():
        for x in items:
            ref = x.get("ref")
            add(var(x["name"]), "color", f"var({var(ref)})" if ref and ref.startswith("Color/") else x["value"], desc(x))
    for sect, typ in (("space", "spacing"), ("size", "spacing"), ("border", "radius")):
        for x in t["semantic"][sect]:
            ty = "spacing" if "width" in x["name"].lower() else typ
            ref = x.get("ref")
            add(var(x["name"]), ty, f"var({var(ref)})" if ref else px(x["value"]), desc(x))
    return out


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    t = json.load(open(os.path.join(ROOT, "tokens", "tokens.json")))
    out = tokens(t)
    names = [o["name"] for o in out]
    assert len(names) == len(set(names)), "duplicate token names"
    os.makedirs(sys.argv[1], exist_ok=True)
    for i in range(0, len(out), 130):
        path = os.path.join(sys.argv[1], f"paper-{i // 130}.json")
        json.dump(out[i:i + 130], open(path, "w"), ensure_ascii=False)
        print(path, len(out[i:i + 130]))
    print(len(out), "tokens")


if __name__ == "__main__":
    main()

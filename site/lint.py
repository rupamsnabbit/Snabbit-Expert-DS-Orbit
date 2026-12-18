#!/usr/bin/env python3
"""Spec lint — the rules in CLAUDE.md, checked by machine.

Usage: python3 site/lint.py            # report, exit 1 on errors
       python3 site/lint.py --warn      # report, always exit 0

Checks
  E1  raw hex colour in a spec / pattern / foundation (tokens only)
  E9  live demo: raw hex, a variable Orbit does not have, or a demo without a spec · W4 spec without a live demo · W5 spec without Rules
  E2  raw millisecond value that is not a motion.* / timeout.* token value
  E3  Orbit token or style named in a component spec that is not in tokens/tokens.json
  E4  component spec missing a required section (Figma, Properties, Tokens)
  E5  built component page without a spec
  E6  page in site/nav.py not produced by build_all.sh (or vice versa)
  E7  generated site/*.html older than its source (run build_all.sh)
  E8  status line claims Reconciled / Stable without its evidence (Figma id / package version), or is missing
  W1  banned words in UI copy (OK, Submit, Continue as a bare label; the foundations/content.md § 9 list)
  W2  spec still says "pending motion foundation" / "sound register" placeholders
  W3  component spec without a Figma render in site/components/img/
"""
import re, sys, pathlib, json, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
WARN_ONLY = "--warn" in sys.argv
errors, warnings = [], []
def err(f, line, code, msg): errors.append((str(f.relative_to(ROOT)), line, code, msg))
def warn(f, line, code, msg): warnings.append((str(f.relative_to(ROOT)), line, code, msg))

tokens = json.loads((ROOT / "tokens/tokens.json").read_text())
MOTION_MS = {d["value"] for d in tokens["motion"]["duration"]} | {t["value"] for t in tokens["timeout"]["scale"] if t["value"]}
# palette hexes are allowed only in tokens/ and foundations/accessibility.md (which cites them by name)
ALLOW_HEX = {"tokens/DESIGN_TOKENS.md", "foundations/accessibility.md", "foundations/assets.md", "audit/BENCHMARK.md", "audit/FIGMA_AUDIT.md"}

# every Orbit name a spec may cite: primitives, semantics, text / effect / gradient styles
ORBIT = set()
for fam, steps in tokens["primitive"]["color"].items(): ORBIT |= {f"Color/{fam}/{k}" for k in steps}
for grp, pre in (("space", "Space"), ("width", "Width"), ("height", "Height"), ("borderRadius", "Border/Radius"), ("borderWidth", "Border/Width"), ("shadowOffset", "Shadow/Offset"), ("shadowBlur", "Shadow/Blur")):
    ORBIT |= {f"{pre}/{k}" for k in tokens["primitive"][grp]}
def _names(v):
    if isinstance(v, list): return {t["name"] for t in v}
    return set().union(*[_names(x) for x in v.values()])
ORBIT |= _names(tokens["semantic"]) | {s["name"] for s in tokens["typography"]["styles"]} | {s["name"] for s in tokens["elevation"]["styles"]} | {g["name"] for g in tokens["gradient"]}
ORBIT_RE = re.compile(r"`((?:Color|Space|Width|Height|Border|Size|Elevation|Shadow|Gradient|Body|Heading|Display)/[^`]+)`")

# foundations/content.md § 9 — the first two groups (system error language, marketing filler)
BANNED = r"\bOops\b|Error \d{3}|Something went wrong|Request failed|Network error|No internet connection|Failed to fetch|Invalid input|Verification failed|Try again later|Coming soon|Pro tip|Learn more|Know more|Don't miss out|Keep going!|Hurry!"
SPEC_SECTIONS = ["## Figma", "## Properties", "## Tokens"]
SKIP_SPECS = {"README.md"}

def scan(f, kind):
    text = f.read_text()
    rel = str(f.relative_to(ROOT))
    for i, line in enumerate(text.splitlines(), 1):
        # E1 raw hex
        # a hex beside a backticked token / palette name is documentation of the token, not a raw value
        if rel not in ALLOW_HEX and re.search(r"#[0-9A-Fa-f]{6}\b", line) and not re.search(r"`[A-Za-z]+(\.\d{2,3})?`", line):
            err(f, i, "E1", "raw hex colour — use a semantic token: " + line.strip()[:80])
        # E2 raw ms not on the scale (skip lines that already name a token, tables of the scale itself, and 'was N' history)
        if kind != "foundation":
            for m in re.finditer(r"(\d{2,5})\s?ms\b", line):
                v = int(m.group(1))
                if v not in MOTION_MS and "motion." not in line and "timeout." not in line and "was " not in line:
                    err(f, i, "E2", f"{v} ms is not a motion/timeout token value")
        # E3 Orbit names: a token or style cited in a component spec must exist in tokens.json
        if kind == "component":
            for m in ORBIT_RE.finditer(line):
                n = m.group(1)
                if n.endswith("/*") and any(o.startswith(n[:-1]) for o in ORBIT): continue   # a family: `Color/icon/*`
                if n not in ORBIT: err(f, i, "E3", f"`{m.group(1)}` is not an Orbit token or style in tokens/tokens.json")
        # W1 banned copy
        if re.search(r"\*\*(OK|Submit|Continue)\*\*(?! \(|\s*[·—-])", line) and "never" not in line.lower() and "not " not in line.lower() and "don" not in line.lower():
            warn(f, i, "W1", "bare label OK / Submit / Continue as a Button: " + line.strip()[:80])
        if rel != "foundations/content.md" and re.search(BANNED, line) and not re.search(r"never|no \*|no \b|banned|not |don't|instead of|→", line, re.I):
            warn(f, i, "W1", "banned copy (foundations/content.md § 9): " + line.strip()[:80])
        if re.search(r"pending (the )?motion foundation|into the motion foundation", line, re.I):
            warn(f, i, "W2", "motion placeholder — the foundation exists; cite the token")
    if kind == "component":
        for s in SPEC_SECTIONS:
            if not re.search("^" + re.escape(s) + r"\s*$", text, re.M): err(f, 0, "E4", f"missing section '{s}'")
        # E8 status line (GOVERNANCE.md §1)
        st = re.search(r"^Status: \*\*(Proposed|Reconciled|Stable|Deprecated)\*\*(.*)$", text, re.M)
        if not st: err(f, 0, "E8", "missing or malformed status line (Status: **Proposed** · …)")
        else:
            status, rest = st.group(1), st.group(2)
            if status in ("Reconciled", "Stable") and not re.search(r"Figma `\d+:\d+`", rest): err(f, 0, "E8", f"{status} without a Figma component id in the status line")
            if status == "Stable" and not re.search(r"`Snabbit\w+` \d+\.\d+\.\d+", rest): err(f, 0, "E8", "Stable without a package version in the status line")
            if status == "Stable" and not re.search(r"reviewed \d{4}-\d{2}-\d{2}", rest): err(f, 0, "E8", "Stable without a 'reviewed YYYY-MM-DD' date")

for f in sorted((ROOT / "components").glob("*.md")):
    if f.name in SKIP_SPECS: continue
    scan(f, "component")
for f in sorted((ROOT / "patterns").glob("*.md")): scan(f, "pattern")
for f in sorted((ROOT / "foundations").glob("*.md")): scan(f, "foundation")

# E5 / W3 spec ↔ built page ↔ render
specs = {f.stem for f in (ROOT / "components").glob("*.md")} - {"README"}
pages = {f.stem for f in (ROOT / "site/components").glob("*.html")}
for p in sorted(pages - specs): err(ROOT / f"site/components/{p}.html", 0, "E5", "built component page without a spec — run bash site/build_all.sh")
for s in sorted(specs):
    if not (ROOT / f"site/components/img/{s}.png").exists(): warn(ROOT / f"components/{s}.md", 0, "W3", "no Figma render in site/components/img/")

# E9 / W4 / W5 live demos and rules
demo_dir = ROOT / "site/components/demos"
css_vars = set(re.findall(r"(--[a-z0-9-]+)\s*:", (ROOT / "site/tokens.css").read_text())) if (ROOT / "site/tokens.css").exists() else set()
for d in sorted(demo_dir.glob("*.html")):
    if d.stem not in specs: err(d, 0, "E9", "live demo without a spec"); continue
    for i, line in enumerate(d.read_text().splitlines(), 1):
        if re.search(r"#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b(?![0-9A-Za-z_-])", re.sub(r"url\(#[^)]*\)|href=\"#[^\"]*\"|&#\w+;", "", line)) and "getElementById" not in line and "querySelector" not in line:
            err(d, i, "E9", "raw hex in a live demo: use the Orbit variable: " + line.strip()[:70])
        for v in re.findall(r"var\((--[a-z0-9-]+)", line):
            if css_vars and v.startswith(("--color-", "--space-", "--border-", "--size-", "--shadow-", "--text-", "--width-", "--height-", "--gradient-", "--elevation-")) and not v.endswith("-") and v not in css_vars:
                err(d, i, "E9", f"{v} is not an Orbit variable in site/tokens.css")
for s_ in sorted(specs):
    t = (ROOT / f"components/{s_}.md").read_text()
    if not (demo_dir / f"{s_}.html").exists(): warn(ROOT / f"components/{s_}.md", 0, "W4", "no live demo in site/components/demos/")
    if not re.search(r"^## Rules\s*$", t, re.M): warn(ROOT / f"components/{s_}.md", 0, "W5", "no '## Rules' section")

# E6 nav ↔ build
sys.path.insert(0, str(ROOT / "site")); import nav as _nav
nav_pages = {href for _, items in _nav.PAGES for href, _ in (items if items is not None else _nav.component_pages())}
build = (ROOT / "site/build_all.sh").read_text()
built = set(re.findall(r"site/([a-z0-9/-]+\.html)", build)) | {"index.html", "audit.html"} | {f"components/{s}.html" for s in specs}
for p in sorted(nav_pages - built): err(ROOT / "site/nav.py", 0, "E6", f"nav links to {p} but build_all.sh does not build it")
for p in sorted(built - nav_pages - {"index.html"}): warn(ROOT / "site/build_all.sh", 0, "E6", f"{p} is built but not in the nav")

# E7 stale generated pages
def mtime(p): return p.stat().st_mtime if p.exists() else 0
for s in specs:
    out = ROOT / f"site/components/{s}.html"
    if mtime(ROOT / f"components/{s}.md") > mtime(out): err(out, 0, "E7", "generated page older than its spec — run bash site/build_all.sh")
    if mtime(ROOT / f"site/components/demos/{s}.html") > mtime(out): err(out, 0, "E7", "generated page older than its live demo — run bash site/build_all.sh")
if mtime(ROOT / "tokens/tokens.json") > mtime(ROOT / "site/index.html"): err(ROOT / "site/index.html", 0, "E7", "older than tokens/tokens.json — run bash site/build_all.sh")
for m in re.finditer(r"build_doc\.py (\S+\.md) (site/\S+\.html)", build):
    src, out = ROOT / m.group(1), ROOT / m.group(2)
    if mtime(src) > mtime(out): err(out, 0, "E7", f"older than {m.group(1)} — run bash site/build_all.sh")

def show(rows, label):
    for f, line, code, msg in rows:
        loc = f"{f}:{line}" if line else f
        print(f"{label} {code}  {loc}  {msg}")
show(errors, "ERROR"); show(warnings, "warn ")
print(f"\n{len(errors)} error(s), {len(warnings)} warning(s) · {len(specs)} component specs · {len(ORBIT)} Orbit names")
sys.exit(0 if (WARN_ONLY or not errors) else 1)

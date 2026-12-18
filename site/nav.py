"""Shared site navigation. Every builder imports nav_html(depth).
The Components group is read from components/*.md (one page per spec; the label is the spec's H1)."""
import pathlib, re
_ROOT = pathlib.Path(__file__).resolve().parent.parent
def component_pages():
    out = []
    for f in sorted((_ROOT / "components").glob("*.md")):
        if f.name == "README.md": continue
        m = re.match(r"# (.+)", f.read_text())
        out.append((f"components/{f.stem}.html", m.group(1).strip() if m else f.stem))
    return out
PAGES = [
  ("Orbit foundations", [("orbit.html","Orbit · getting started"),("color.html","Colour"),("typography.html","Typography"),("spacing.html","Spacing"),("sizing.html","Sizing"),("border-radius.html","Border and radius"),("elevation.html","Elevation"),("grid-layout.html","Grid and layout"),("index.html","Tokens"),("icons.html","Icons")]),
  ("Expert app", [("principles.html","Principles"),("extending.html","Extending"),("assets.html","Assets"),("motion.html","Motion"),("type.html","Type · four scripts"),("accessibility.html","Accessibility"),("content.html","Content")]),
  ("Components",  None),
  ("Patterns",    [("pattern-new-job-alert.html","New job arrives"),("pattern-check-in-out.html","Check in · work · check out"),("pattern-payout.html","Payout"),("pattern-onboarding.html","Onboarding · go-live"),("pattern-error-recovery.html","When something goes wrong"),("pattern-permissions.html","Asking for permission"),("pattern-first-run.html","First run"),("pattern-earnings.html","Earnings"),("pattern-after-sos.html","After SOS"),("pattern-offline.html","Offline"),("pattern-notification-centre.html","Notifications · stories"),("pattern-referral.html","Referral")]),
  ("Research",    [("benchmark.html","Benchmark"),("audit.html","Figma audit"),("roadmap.html","Roadmap"),("governance.html","Governance"),("changelog.html","Changelog")]),
]
def nav_html(depth=0, current=None):
    pre = "../" * depth
    out = ['<nav class="sitenav" aria-label="Site">']
    for grp, items in PAGES:
        if items is None: items = component_pages()
        out.append(f'<div class="grp">{grp}</div>')
        for href, label in items:
            on = ' class="on"' if href == current else ''
            out.append(f'<a{on} href="{pre}{href}">{label}</a>')
    out.append('</nav>')
    return "".join(out)
NAV_CSS = """
.sitenav{display:flex;flex-direction:column;gap:2px;padding-bottom:16px;border-bottom:1px solid var(--border)}
.sitenav .grp{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--text-3);padding:10px 8px 4px;font-weight:500}
.sitenav a{display:block;padding:5px 8px;border-radius:6px;text-decoration:none;color:var(--text-body);font-size:13.5px;border:0}
.sitenav a:hover{background:var(--bg-2);color:var(--text)} .sitenav a.on{color:var(--brand-ink);background:var(--brand-wash);font-weight:500}
@media (max-width:900px){.sitenav{flex-direction:row;flex-wrap:nowrap;overflow-x:auto;gap:4px;border-bottom:0;padding-bottom:4px;min-width:0;max-width:100%}.sitenav a{white-space:nowrap;flex:none}.sitenav .grp{flex:none;padding:6px 4px 0 12px}.sitenav .grp:first-child{padding-left:8px}}
"""

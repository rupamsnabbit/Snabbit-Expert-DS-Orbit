# Snabbit Expert Design System

Mobile design system for the Snabbit Expert app (Compose Multiplatform). The system is **Orbit**, Snabbit Expert theme, read from Figma *Snabbit ODS Foundation* and *Snabbit ODS Components*.

```
tokens/
  DESIGN_TOKENS.md   Human-readable token contract (Orbit, Expert theme)
  tokens.json        Machine-readable copy of the Orbit tokens; Figma changes first, then this
CLAUDE.md / AGENTS.md  Agent instructions — read first in any tool
DECISIONS.md         Dated decisions: Orbit is the system, Outfit only, light only
foundations/
  icons.md           The Orbit icon set
  assets.md          Illustration/reward assets: soft-3D style lock, register, AI style prompt
  motion.md          Durations, easing, timeouts, reduced motion
  type.md            Four scripts: fallback faces, ×1.15, budgets, wrapping, font scale
  accessibility.md   Measured contrast, targets, focus, screen reader, the test pass
  content.md         How the app talks: register, actions, states, formats, spoken copy, four languages, vocabulary, banned words
principles/
  PRINCIPLES.md      Persona, 10 principles, reference case, acceptance checklist
  EXTENDING.md       Tiers, rule of three, reference-read procedure, brief template
components/          One spec per Orbit component page; a built page and a Figma render per spec under site/components/
patterns/            One flow per file (10)
GOVERNANCE.md · CHANGELOG.md · ROADMAP.md   Lifecycle, releases, what is done and left
briefs/              Tier 3 / change-to-core briefs
references/          Reference screenshots + reads
audit/               FIGMA_AUDIT.md · BENCHMARK.md · frames.json
site/
  build_doc.py       any markdown → page (principles.html, benchmark.html)
  build_audit.py     Figma audit → audit.html + audit/FIGMA_AUDIT.md
  principles.html · benchmark.html · audit.html   Generated
  template.html      Token site markup/styles (reads tokens.json at build time)
  build.py           tokens.json + template.html → index.html; components/*.md → components/*.html
  index.html         Generated. Open in a browser or publish.
```

Workflow: Orbit changes in Figma → re-read it into `tokens/tokens.json` or the component spec → `bash site/build_all.sh` → the site reflects it.
Keep `DESIGN_TOKENS.md` and `tokens.json` in sync.

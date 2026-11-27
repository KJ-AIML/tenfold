# Tenfold

**Ten independent AI designers, one brief, you pick.**

Ask a coding agent for an icon, a logo or a first-run screen and you get one answer that looks like every other AI answer. Tenfold is an agent skill that does what you would do with real freelancers: write one honest brief, hand ten designers a *different* starting idea and a *different* colour family, let each one work alone and look at its own renders at 32 and 16 px, then put all ten side by side so you choose.

## Why it is not just "run it ten times"
- **Variety is built in.** Every designer gets a fixed lens (an object or idea) and a fixed colour family, plus a ban list. In a first test without this, six of ten came out as the same wax seal and the owner rejected all ten.
- **Designers judge small.** A headless renderer turns their HTML and SVG into PNGs; the brief makes them check one colour, dark mode and 16 px before they polish.
- **The controller looks too.** It reads the renders, names the convergence, and reports weak spots (for example "reads as a mushroom at 256 px") instead of repeating each designer's own pitch.
- **A rejected round has a plan.** Diagnose the brief, ban the clichés, fix the lenses, run round two. If you hand over a reference style or component, one extra designer builds from it without copying it.

## What is in the box
```
skills/tenfold/
  SKILL.md                      the loop, the gotchas, what to do when you reject all ten
  references/brief-template.md  the brief every designer reads
  references/lenses.md          ten starter lenses, the clash check, how a lens carries into onboarding
  scripts/shot.swift            headless HTML/SVG -> PNG (macOS, WebKit)
  scripts/build_gallery.py      one page with all ten, icon at four sizes on light and dark, onboarding thumbnails
  scripts/build_compare.py      a shortlist side by side, bigger
```
Next step after you pick: [`firstlight`](https://github.com/KJ-AIML/firstlight) finishes the concept into a style guide and a complete onboarding.

## Install
Copy `skills/tenfold/` into your agent's skills directory (for Claude Code: `~/.claude/skills/`).

## Use
*"I need a new app icon and a first-run onboarding for my notes app. Hire ten freelancers, I will pick."*

## Requirements
- An agent that can dispatch parallel sub-agents (one call per designer).
- macOS for the bundled renderer (`swiftc`, WebKit); elsewhere any headless browser screenshot with the same arguments works (not bundled).
- Python 3 (standard library only) for the gallery and compare pages.

## Licence
MIT, see [LICENSE](LICENSE).

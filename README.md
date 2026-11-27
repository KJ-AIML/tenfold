# design-freelancers

Two agent skills for getting a **fun, distinctive icon and first-run screen** (or any small visual identity) out of an AI coding agent, the way you would hire freelancers: several designers work alone on the same brief, you look at the results side by side, pick one, and a lead designer finishes it into a reviewable UI package and style guide before any code is written.

| Skill | Use it when |
|---|---|
| [`freelancer-design-round`](skills/freelancer-design-round/SKILL.md) | You want several genuinely different options (ten designers in parallel), or a first round was samey or rejected, or you have a reference style to build one concept from |
| [`design-finish-ui`](skills/design-finish-ui/SKILL.md) | You picked a concept and want every screen and state, light and dark, a style guide with real tokens, a toolkit mapping and final artwork. It starts from two ready templates (a style-guide page and a three-screen onboarding that share one token block) |

## Why it works
- **Variety is made by the brief.** Every designer gets a fixed starting idea ("lens") and a fixed colour family; a ban list removes the clichés of an earlier round; one designer is a wildcard.
- **Designers look at their own work.** A headless renderer (`shot.swift`, macOS) turns HTML and SVG into PNGs; the brief makes them judge at 32 and 16 px, in one colour and on dark.
- **The controller checks the renders** and reports convergence and weak spots honestly before the owner chooses.
- **The finish keeps the product honest:** neutral UI uses the product's real tokens, the brand colour stays on the hero, every state has a review flag, and a table says what each element is drawn with.

## Install
Copy the two folders in `skills/` into your agent's skills directory (for Claude Code: `~/.claude/skills/`).

## Use
Say what you need, for example: *"I need a new app icon and a first-run onboarding for my notes app. Hire ten freelancers, I will pick."* The agent follows `freelancer-design-round`; after you pick, say *"finish it: every page and the style"* for `design-finish-ui`.

## Requirements
- An agent that can dispatch parallel sub-agents (one call per designer).
- macOS for the bundled renderer (`swiftc`, WebKit). Elsewhere, any headless browser screenshot with the same arguments works; it is not bundled.
- Python 3 for the gallery and compare pages (standard library only).

## Files
```
skills/freelancer-design-round/   SKILL.md, references/{brief-template,lenses}.md, scripts/{shot.swift,build_gallery.py,build_compare.py}
skills/design-finish-ui/          SKILL.md, references/{lead-designer-prompt,style-guide-checklist}.md, scripts/shot.swift,
                                  templates/{style-guide.template.html,onboarding.template.html,TEMPLATES.md}
```

## Licence
MIT, see [LICENSE](LICENSE).

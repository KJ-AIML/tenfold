---
name: design-finish-ui
description: Use when an owner has picked a design concept (an icon, a mark, an onboarding or other screens) and wants it finished before any code is written: every screen and state in light and dark, a style guide with real tokens, a table mapping each element to what the implementation toolkit can draw, and final artwork variants. Also use when a rough HTML prototype must become a production-quality spec.
---

# Design finish UI

## Overview

A concept is not a spec. This skill turns the owner's pick into a **complete, reviewable UI package** before any code: every page in every state (light and dark), one style-guide page, a token table that names the product's real tokens, and an element-by-element mapping to the implementation toolkit. One lead designer builds it; the controller looks at the renders and fixes the weak points before the owner sees it.

What made the result good: neutral UI reuses the **product's own tokens** (so the new screens match the existing ones), the brand colour is confined to the hero and the artwork, every component is shown in default / hover / pressed / focus / disabled, review flags reach every state, and the doc says plainly what the toolkit cannot draw and how it was avoided.

## When to use

- After `freelancer-design-round` (or any pick) and before writing an implementation plan.
- A prototype exists but its colours, copy or states do not match the real app.

Not for: choosing between concepts (use `freelancer-design-round`), or for a single icon tweak.

## The steps

1. **Gather the inputs** (read them yourself first): the approved design note (what each screen does, the calls made), the prototype and artwork, the product's real token file (colour pairs for light and dark, accents, radii) and one or two existing screens for conventions, the true-facts list and the copy rules.
2. **Check the prototype against the product.** Does it use colours the product does not have (a five-swatch row when the app has eight accents)? A feature the product cannot do (a button with no command behind it)? List these as corrections for the lead designer.
3. **Dispatch ONE lead designer agent** (strongest model, medium effort) with the prompt in `references/lead-designer-prompt.md`, filled in. It writes only inside its own `<name>-final/` folder, outside version control. It STARTS FROM `templates/` (see `templates/TEMPLATES.md`): the page structure, states and review flags stay the same, and only the tokens, the mark and the copy change.
4. **Apply the design system.** Every screen of the product that should match takes its colours only from the token block (neutral, accent, brand), with no new hex values in the screen code. The onboarding is built from the same token block as the style guide, so the two always agree. Re-skinning means editing that block.
5. **Review before the owner does.** Read at least: screen 1 settled, the screen with the main choice in light and dark, the densest screen, the style sheet, the icon sizes. Check copy against the true facts, contrast numbers against the stated ratios, that every state flag works, and that nothing needs an effect the toolkit cannot draw. Note the designer's admitted weak points and add your own.
6. **Show the owner** the two main pages (`onboarding.html`, `style.html`) opened, with short notes: what is good, what is weak, what you changed from the prototype. Do not commit the package to the repository until they have seen it.
7. **After approval:** copy the package (without scratch renders) into the repo's design folder, mark the design note Approved, then write the implementation plan (one task per independent piece, a branch each, tests named) and dispatch the builders.

## What the package must contain

See `references/style-guide-checklist.md` for the full list. Both pages start from `templates/style-guide.template.html` and `templates/onboarding.template.html` and share one token block. Keep their structure, states and flags; change only the tokens, the mark and the copy. In short: `onboarding.html` (all screens, hash flags for every state: still frame, dark, light, each choice, each error), `style.html`, `STYLE.md` (token table with the nearest real token, per-component toolkit primitive, the not-drawable list), final artwork (icon, mark for light, mark for dark with its contrast ratio, one-colour mark), `render/` PNGs of every state, a short README.

## Gotchas

| Problem | What to do |
|---|---|
| The renderer shows animations frozen at frame 0 | Every animated screen needs a settled-state flag; review those renders, and read the animation timings in the style guide |
| The brand colour leaks into every control | Brand colour only on the hero, the artwork and the first primary button; controls use the product's accent token |
| A dark variant fails contrast | State the ratio; change the artwork's colours, not the background |
| The prototype's copy invents numbers | Replace with the true facts or remove; mark placeholders as placeholders |
| Designer cannot remove scratch renders | Accept; copy only the named deliverables to the repo |
| Reduced-motion forgotten | Require "no animation, settled frame" in the guide and the page |

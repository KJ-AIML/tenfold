---
name: freelancer-design-round
description: Use when a product needs a new icon, logo, brand look, first-run screen or other visual identity and the owner wants several genuinely different options to choose from, when a first design round came back samey or was rejected, when the owner supplies a reference style or component to build a concept from, or when asked to "hire freelancers" or run ten designers in parallel.
---

# Freelancer design round

## Overview

Ten designers given the same soft brief return the same design. **Variety is made by the brief, not hoped for:** every designer gets one fixed starting idea (a "lens") and one fixed colour family, works alone in their own folder, and checks their work in a real render at 32 and 16 px. The controller then looks at the renders itself, tells the owner the truth about convergence and weak spots, and lets the owner pick.

Seen in practice: with soft lenses and a shared "calm, soft, seal" style line, 6 of 10 concepts were the same maroon wax seal and the owner rejected all ten. The fix was a brief that removed the shared style adjective, banned round one's clichés and fixed a different object and palette per designer.

## When to use

- A new icon, logo, brand mark, onboarding or empty-state look, with several options wanted.
- A round was rejected or looked samey: run round two (see "If the owner rejects all of them").
- The owner gives a reference page or component and says "build one in this style".

Not for: one small tweak, a single known direction (use `design-finish-ui`), or work that needs real brand research with a client.

## The loop

1. **Collect the truth.** What the product is and its true facts (every figure comes from the repo, a measurement or the owner's own words; keep a vague claim vague, for example "opens fast", and designers invent no numbers). What the implementation toolkit can draw (for example: rounded rects, solid and linear fills, opacity, simple transforms; no blur or filters), whether it can animate at all (if unknown, require only finite eased transitions and a settled still frame), and which assets are exempt (an app icon rendered once to a picture may use blur and radial gradients). What exists today and what is disliked. Taste references to carry **in spirit** (never the shapes) and a ban list of marks to not resemble.

   **Defaults when the owner did not say:** onboarding page area = the app's page area, else 960 x 640; current icon = "none supplied"; files designers may read = none beyond the brief; screens = three.
2. **Write `BRIEF.md`** from `references/brief-template.md`. It holds the facts, the style, the "fun and iconic" tests (the friend test: describable in one sentence over the phone; the silhouette test: one colour at 16 px still says it), the designer method, the deliverables and the hard rules.
3. **Assign lenses** (`references/lenses.md`): one distinct starting object per designer, one distinct colour family, and one wildcard whose lens is "none of the others; start from a feeling". Never give all designers the same style *form* (a genre or object such as "a calm seal" or "stationery"). A shared mood in the owner's own words ("warm and playful") may stay in the brief; the form may not. Then run the clash check in `references/lenses.md` (two lenses sharing a hue or a silhouette; a colour family close to a reference brand) and swap before dispatching.
4. **Set up the folder and the renderer.** Create `<root>/BRIEF.md` and `<root>/concepts/NN-name/render/` for each designer. Build the renderer once on macOS: `swiftc -O scripts/shot.swift -o <root>/tools/shot` (a headless WKWebView snapshot; no window opens). Usage: `shot <ABSOLUTE file.html|svg>[#fragment] <w> <h> <out.png> [scale]`. On other systems use any headless browser screenshot with the same arguments (for example a Playwright script that loads `file://<path>#<fragment>`, waits about a second and saves a PNG); it is not bundled here.
5. **Dispatch all designers in ONE message**, one Agent call each: the strongest model available, medium effort, prompt = "read BRIEF.md; your folder; your lens and colour family". Tell each: do not open other folders, render before you judge, read your own PNGs, iterate at least twice, final reply at most 100 words (folder, concept name, pitch, what did not work).
6. **Build the gallery** `python3 scripts/build_gallery.py <root> --title "..." [--baseline today.svg] [--names names.json]`, render it with `shot` and **look at the screenshot yourself**. Fix duplicate or process-word titles with `--names`.
7. **Report to the owner** in their language, short: one line per concept, the convergence groups, the weak points each designer admitted **plus what you saw in the render** (for example "reads as a mushroom at 256 px"), and a recommendation if asked. Ask for numbers or a mix ("icon from 03, onboarding from 01"). Open `index.html`.
8. **Shortlist of two or more:** `python3 scripts/build_compare.py <root> 01-x 06-y` and give the honest differences (what survives at 16 px, what has a story, what is generic or near a known brand) before they choose. After the pick, hand over to `design-finish-ui` (the second skill in this repository).

## If the owner rejects all of them

Say first that the brief failed, not the designers, and diagnose it: which shared line pulled them together, which constraint flattened them, which cliché repeated. Then either ask **one** open question ("what do you picture when you say fun and iconic? any app, toy or character, browser or not") or offer to just go with your fix. Round two: ban round one's clichés by name, remove the shared style adjective, relax constraints that only bind assets drawn in the app (not the rendered icon), keep fixed lenses, and say so.

## When the owner supplies a reference component or page

Do not copy it. Write `REFERENCE-<name>.md`: the tokens (colours, radii, type), how it is actually drawn, which pieces are vocabulary to borrow, and **which pieces break the product's rules** (infinite animation when idle CPU must be zero, blur the toolkit cannot draw, external fonts or scripts). Start ONE extra designer from it, with a lens that forbids what other designers already did.

## Gotchas

| Problem | What to do |
|---|---|
| A screenshot freezes CSS animation at its first frame | Require still-frame hash flags (`#1-still`, `#2-dark`) in every `onboarding.html`; the gallery thumbnails may show frame one, say so to the owner |
| Relative paths fail in the renderer | Use absolute paths |
| Parallel renders overload a shared machine | Tell designers to run one render at a time |
| Designers cannot delete (`__pycache__`, scratch) | Accept it; keep the work folder out of git |
| Two designers land on the same idea | Rename in the gallery (`--names`), tell the owner they are one choice |
| Self-reports are optimistic | View at least the icon sheet and screen 1 of every shortlisted concept yourself |
| Third parties' marks | The brief's ban list names them; check the final sheet against it |

## Quick reference

`BRIEF.md` → lenses → renderer → 10 designers in parallel → gallery → look → report → pick (or round two) → compare page → `design-finish-ui`.

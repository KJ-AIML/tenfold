# Brief template (copy to `<root>/BRIEF.md`, fill every [bracket])

```markdown
# Brief: a new icon and a first-run screen for [PRODUCT]

You are one of [N] freelance designers. Each of you works ALONE and in parallel on the same brief.
The owner will look at all results side by side and pick. Do not open any other designer's folder
[and do not open the previous round's folder]. Near-identical answers are a failure. Your "lens"
(in your prompt) fixes your STARTING IDEA and your COLOUR FAMILY. Follow the idea where it leads,
but those two are not negotiable: they are how [N] people stay different.

## What went wrong before (round two only)
[What the owner rejected and why you think so. Banned by name: the clichés that repeated.]

## The product
[Two sentences: what it is, who for, the owner's priorities.]
True facts you may use (use no others; invent no numbers):
- [fact, with its exact figure and where it comes from]
- ...

## The style the owner wants
What [reference A, B, C] share, to carry over in spirit, never the shapes:
- [one confident form, two or three elements at most]
- [colour is the star: a considered 2-3 colour field]
- [the owner's own mood words, such as warm or playful, if they gave any; never a shared form, genre or object]
Do NOT resemble: [named marks to avoid]. Avoid the generic AI look: [no indigo-to-violet gradient,
no glass cards, no sparkles, no pastel tile, ...].

## What "fun and iconic" has to mean
- The friend test: describable to a friend on the phone in one sentence; they can draw it.
- Personality: it makes someone smile. Not a neutral glyph.
- The silhouette alone, in one colour, still says it.

## The current icon (beat it)
[One line.]

## Method
1. Write 8 to 12 one-line concept sentences for your lens (object + what it does + the feeling). Pick three. Sketch them as quick SVG; look at each at 96, 32 and 16 px, in colour, in one colour, on a dark strip. Keep the one whose silhouette survives. Do this BEFORE polishing.
2. Judge at 1024, 256, 64, 32, 16 px. Fix the weakest size first.
3. One finish only (flat, or soft gradient, or lightly dimensional).
4. In the README, list the one-liners you dropped and why (one line each).

## Deliverables (all inside YOUR folder)
1. `icon.svg`: viewBox 0 0 1024 1024, [platform tile spec: e.g. 824 x 824 rounded square centred, 100 px margin, radius about 185]. [Which effects are allowed in the icon.] No text, no embedded raster, no shadow outside the tile.
2. `mark.svg`: the idea alone, transparent, no tile. Must be drawable by [toolkit]: [list]. No [list].
3. `mark-mono.svg`: one colour, `fill="currentColor"`, readable at 16 px.
4. `icon-sizes.html`: `icon.svg` at 256, 128, 64, 32, 16 on a light and a dark strip. Render it, LOOK, fix until 32 and 16 still read.
5. `onboarding.html`: ONE self-contained file (inline CSS/JS, no external fonts, scripts, images or network), [W x H] page area, exactly THREE screens, a Skip link on every screen, Back/Next, keyboard (Left/Right, Enter, Esc = skip), `#2` opens screen 2, and review flags such as `#1-still` for the settled frame. Screen 1 is the iconic moment (small FINITE animation). One screen has a real choice the product can act on, shown live. One screen proves [light/private/yours] with the true facts. Last screen ends with a clear primary button. Surfaces drawable in [toolkit]. Light theme required, dark via `prefers-color-scheme` a plus. Animation finite; respect `prefers-reduced-motion`; no infinite loops or running timers.
6. `README.md` (at most 300 words): concept name; the idea in two sentences; the friend-test sentence; why fun and iconic; the three screens, one line each; what a developer must build; dropped one-liners; honest weak points; what you would change; palette and why in one line.

## Hard rules
- Original work. Copy: plain, warm, specific, short. Banned words: [blazing, lightning, seamless, supercharge, unlock, elevate, next-generation, revolutionary]; no emoji; no "not just X, it's Y"; no invented numbers.
- You MAY read [named files] read-only. You may NOT edit outside your folder, run git, run a build, install anything, use the network, open apps or windows, delete recursively, or touch another designer's folder.

## How to see your work
Headless renderer: `TOOL <ABS file.html|svg>[#fragment] <w> <h> <out.png> [scale]` with TOOL = [absolute path to shot]. Absolute paths only. Run one render at a time. READ the PNG and critique it honestly. Keep renders in `render/`. At least three icon iterations and one pass per screen.

## Final reply (at most 100 words)
Folder path, concept name, one-line pitch, what did not work.
```

Per-designer prompt (short):

```
You are freelance designer NN of [N]. FIRST read [abs path]/BRIEF.md and follow it exactly.
YOUR FOLDER: [abs path]/concepts/NN-slug/ (a render/ folder exists).
YOUR LENS. Starting idea: [one object and what it does, with what to avoid]. Colour family (fixed): [hues, with what to avoid]. The one-colour silhouette at 16 px must still read.
```

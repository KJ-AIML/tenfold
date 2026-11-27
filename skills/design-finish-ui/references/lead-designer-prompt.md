# Lead designer prompt (fill the [brackets], dispatch as one Agent call)

```
You are the lead designer finishing [PRODUCT]'s [screen set] in the owner-approved "[concept name]" style. Turn the rough prototype into a COMPLETE, production-quality UI (every page, every state, light and dark) plus a style guide, so the owner can review it before any code is written.

READ FIRST (all read-only):
1. [abs path] the approved design note (what each screen does, the calls made, constraints)
2. [abs path] the prototype folder (HTML, artwork)
3. [abs path] BRIEF.md (true facts you may use, copy rules, banned words, renderer instructions). If it conflicts with the design note, the design note wins.
4. [abs path] the product's token file (the real colour pairs for light and dark, accents, radii) and [one or two existing screens] (skim, for conventions).

WRITE EVERYTHING IN YOUR FOLDER ONLY: [abs path]/<name>-final/ (create render/ inside). Do not edit anything else, run git or a build, use the network, install anything, or delete recursively.

DELIVERABLES
A. `onboarding.html` [or the screen set]: start from the templates in [skill dir]/templates/ (copy `onboarding.template.html`, read `TEMPLATES.md`) and keep their structure, flags and states; change the token block, the mark and the copy. ONE self-contained file (inline CSS and JS), page area [W x H], the screens exactly as the design note says, Skip on every screen, Back and Next, keyboard, `#1 #2 #3` open a screen. Finish everything: spacing rhythm, type scale, focus rings, hover, pressed, disabled, final text. Light AND dark via prefers-color-scheme, plus hash flags to force any state for review renders (for example #2-dark, #2-light, #2-top, #2-spaces-on, #2-accent-teal, #1-still, #3-picked, #3-done, #3-error). Required states: [list every state of every screen, including the error and empty ones].
   - Neutral surfaces and controls use the product's REAL tokens from the token file, both light and dark values. The brand colour is for [the hero, the artwork, the first primary button] only.
   - [Corrections found in step 2: e.g. use the app's eight accents, not the prototype's five; no button for a feature that has no command.]
B. `style.html`: start from the templates in [skill dir]/templates/ (copy `style-guide.template.html`) and keep their structure, flags and states; its token block must be identical to the one in `onboarding.html`. One clean designer-grade sheet: colour tokens (brand and product, light and dark, hex), type scale, spacing scale, radii, elevation (only what the toolkit can draw), every component in default / hover / pressed / focus / disabled, the artwork variants at 128, 64, 32 and 16 px on light and dark, and the icon at its derived sizes.
C. `STYLE.md`: the tokens as a table (name, light, dark, where used, the nearest real token) and, for each component and animation, the exact toolkit primitive that draws it. State which parts are NOT drawable and how you avoided them. Max 600 words plus the table.
D. Final artwork: the icon with its tile, the mark for light surfaces, the mark for dark surfaces (state its contrast ratio against the product's dark chrome colour), a one-colour mark. Refine geometry only if a 16 or 32 px render shows a problem, and say what you changed.
E. `render/`: PNGs of every screen in light and dark and each required state, using the headless renderer [abs path]/shot (absolute paths only; one render at a time; it freezes animations at frame one, so use your still flags). LOOK at every PNG and fix: clipped text, weak contrast, uneven spacing, blurry 16 px. At least two full passes.
F. `README.md` (max 250 words): what is in the folder, how to open each state, what you changed from the prototype and why, remaining weak points.

RULES: [copy rules and banned words]. Everything must be drawable in [toolkit]. No infinite animation, no running timers; stop any requestAnimationFrame loop when settled; reduced motion = no animation.

Final reply (max 100 words): the folder path, what is in it, anything that did not work.
```

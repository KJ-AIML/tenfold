# Style-guide package checklist

Use when reviewing the lead designer's folder (step 4) and when deciding the package is ready for the owner.

## Pages and states
- [ ] Every screen exists in light and dark.
- [ ] Every choice on every screen has a flag that forces it (each option, on and off, each accent).
- [ ] Every control has default, hover, pressed, focus and disabled; focus rings are real, not browser defaults.
- [ ] Every async or optional step has idle, working, done and error states with final text.
- [ ] The animated screen has a settled-frame flag and a reduced-motion rule; the animation is finite and its duration is written in the guide.
- [ ] Keyboard: Left, Right, Enter, Esc; the focus order is stated.

## Tokens
- [ ] Neutral surfaces, text, rules and controls use the product's own tokens (light and dark values, hex), not new greys.
- [ ] The brand colour appears only where the guide says (hero, artwork, first primary button).
- [ ] Accent swatches equal the product's real accents (same count, same order, hex from the product's definition).
- [ ] Type scale, spacing scale, radii and elevation are listed once and reused; elevation is only what the toolkit can draw (a border, optionally one low-alpha shadow).

## Mapping to the toolkit
- [ ] `STYLE.md` names, for every component and animation, the primitive that draws it (a div with a rounded corner and a fill, a path with an arc or curve, opacity, rotation, an eased tween that ends).
- [ ] A "not drawable" list (blur, filters, radial gradients, blend modes, external fonts) with how each was avoided.
- [ ] No element needs a web view or a running timer.

## Artwork
- [ ] Icon, mark for light, mark for dark, one-colour mark; each checked at 128, 64, 32, 16 px on light and dark.
- [ ] The dark mark's contrast ratio against the dark chrome colour is stated and passes (3:1 for graphics, 4.5:1 for text).
- [ ] Anything changed from the concept is listed with the reason.

## Copy
- [ ] Every number comes from the true-facts list or is marked as a placeholder.
- [ ] No banned words, no emoji, no feature that does not exist.

## Your own review
- [ ] You opened at least: screen 1 settled, the main choice in light and dark, the densest screen, the style sheet, the icon sizes sheet.
- [ ] You wrote down the designer's weak points and added yours.
- [ ] Nothing is committed to the repository yet.

# Templates

`style-guide.template.html` and `onboarding.template.html` hold the page structure, states, review flags and interaction code. For each product you change only the tokens, the mark and the copy.

## How to use them

1. Copy both files into `<name>-final/` as `style.html` and `onboarding.html`.
2. Edit the token block at the top of each file. Take the values from the product's real token file. The block must stay identical in both files, so edit one and paste it into the other.
3. Replace the placeholder mark and icon (search `REPLACE`) and every `[bracketed]` piece of copy. Use only facts from the true-facts list.
4. Delete states the product does not have, or add new ones. Each new state needs a hash flag. Keep the review flags.
5. Render every flag with the headless renderer. Add `still` to screen 1 and screen 3 renders, because the renderer freezes on the first animation frame. Look at each PNG.
6. Fill `STYLE.md` from the finished style page (token table, contrast numbers, toolkit primitives).

## Token groups

- **NEUTRAL**: `--chrome --page --rule --ink --ink-dim --field --card --card-edge --hover --selected --pressed --track --track-hover --knob --frame --warn --shade --lift`
- **ACCENT**: `--accent --accent-hover --accent-press --on-accent --accent-soft`, plus the swatches `--acc-1` to `--acc-8`
- **BRAND** (hero and artwork only): `--brand-a --brand-b --brand-c --on-brand --on-brand-hi --on-brand-lo --brand-pop`

Light values are set on `:root, .t-light` and dark values on `[data-theme=dark], .t-dark`. Write colours as `#RRGGBB`, because the scripts mix them.

## Hash flags

`onboarding.html#<flags>`, joined with `-`:

- `1` `2` `3`
- `light` `dark`
- `still` `at-<ms>` `reduced`
- `side` `top` `spaces-on` `accent-1` to `accent-8`
- `picked` `importing` `done` `error`
- `focus-next|back|skip|seg|switch|swatch|choose`
- `end`

Example: `#2-dark-top-accent-3`.

`style.html` has no flags. It always shows light and dark side by side, with every state of every component.

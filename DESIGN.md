# janmeet.pm: design rules (Editions)

The site is a small set of clothbound editions. A reader meets Janmeet's name and roles first,
then chooses a volume. Premium means restraint: a calm palette, careful type, real material
texture, and one memorable motion. This file documents what is in `index.html`. If you change a
rule here, change the CSS in the same commit.

## Hard rules

- **One showpiece.** Opening a volume (the book turns to its front board, then opens at the
  hinge to a title page, about 1.3 s) is the only theatrical motion. No scroll reveals, no
  hover animations on every element, no second animated feature.
- **Premium, not cartoonish** (owner, 2026-12-25). No mascots, eyes, bubbly or rounded display
  type, candy colours, plastic bevels or emoji-like icons.
- **The first screen places him in five seconds:** name, the one-line positioning, the current
  role (stealth), the Nugget role, and email, résumé and LinkedIn. Nothing on it needs a click.
- **One file, no build step.** Inline CSS, SVG and JS. Google Fonts is the only external
  rendering dependency.
- **Every colour is a token on `:root`.** Don't hardcode a hex in a rule.

## Palette

| token | role | value |
|---|---|---|
| `--sheet` | page and chapter paper | `#f4f5f1` |
| `--stone` | shelf ground | `#e4e4df` |
| `--ink` | primary text | `#1b2b30` |
| `--quiet` | secondary text | `#455355` |
| `--gilt` | foil lettering on cloth | `#f4dfae` |
| `--dye` (per volume) | bookcloth: `.ocean` `#253c4b`, `.wine` `#572f38`, `.pine` `#27423d` | |

Gold appears only as lettering and engraving on cloth. Body text stays ink on paper.

## Type

- **EB Garamond**: the name, volume titles, chapter headings, long reading text and the
  italic positioning line.
- **Albert Sans**: navigation, the introduction paragraph, links, labels and the meter's
  measurements.
- Titles on spines run vertically so six volumes stay generous touch targets on a phone.
  Long replacement titles must be checked at 375 px.

## Materials

Bookcloth is two directions of woven thread (CSS gradients) plus a tiled SVG grain. Titles are
pale gold with a shallow pressed edge. Each volume has its own geometric engraving, repeated on
spine, cover and title page. Keep the weave soft: heavy vertical banding reads as cheap.

## Motion

- The opening uses CSS perspective and a single eased sequence. The Contents menu skips it.
- `prefers-reduced-motion`: chapters open immediately and the meter needle stays still
  (stages highlight instead).
- Escape returns to the collection; browser back and forward move between chapters.

## The meter (Volume II)

An engraved 0 to 1,200 ms scale with a fine needle and four stage segments. Voice and Text
modes, and a Run turn control. The numbers are illustrative and the caption says so.

## Accessibility invariants

- Visible keyboard focus everywhere.
- Text contrast at least 4.5:1.
- Works at 375 px with no horizontal scroll.
- With JavaScript off, every chapter and both budgets are visible and the spines are links.

## Copy conventions

- "Built" only for hands-on work; "Led", "Designed", "Owned", "Shipped" are distinct.
- Never invent a metric, race time, grade or date.
- No em dashes in prose, no "not X but Y" lines, no one-line aphorism closers.

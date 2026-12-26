# janmeet.pm: design rules (Editions)

The site is a small set of clothbound editions. A reader meets Janmeet's name and roles first,
then chooses a volume. Premium means restraint: a calm palette, careful type, real material
texture, and one memorable motion. This file documents what is in `index.html`. If you change a
rule here, change the CSS in the same commit.

## Hard rules

- **One showpiece.** Opening a volume (the book turns to its front board, then opens at the
  hinge to a title page, about 1.3 s) is the only theatrical motion. No scroll reveals, no
  hover animations on every element, no second animated feature. Two quieter exceptions, both
  owner calls on 2026-12-26: the shelf hover (see Motion), and diagrams inside chapters that
  play once as they come into view (see Figures).
- **Premium, not cartoonish** (owner, 2026-12-25). No mascots, eyes, bubbly or rounded display
  type, candy colours, plastic bevels or emoji-like icons.
- **The first screen places him in five seconds:** name, the one-line positioning, the current
  role (stealth), the Nugget role, and email, résumé and LinkedIn. Nothing on it needs a click.
- **One file, no build step.** Inline CSS, SVG and JS. Google Fonts is the only external
  rendering dependency.
- **Text, ground and accent colours are tokens on `:root`.** Literal values are fine only for
  material shading: shadows, cloth weave, the lining and the title-page gradient.

## Palette

| token | role | value |
|---|---|---|
| `--stone` | shelf ground, the warm near-black the whole site sits on | `#14120f` |
| `--sheet` | chapter paper, nav panel | `#17140f` |
| `--ink` | primary text, warm ivory | `#ece4d4` |
| `--quiet` | secondary text | `#b3aa99` |
| `--rule` | link underlines and hairlines | `#8a8173` |
| `--accent` | focus rings, the meter's needle and live stage | `#e2a65b` |
| `--gilt` | foil lettering on cloth, the volume folio | `#f4dfae` |
| `--dye` (per volume) | bookcloth: `.ocean` `#253c4b`, `.wine` `#572f38`, `.pine` `#27423d` | |

The site is dark only (`color-scheme: dark`); there is no light mode to keep in step. Ground
is warm, never blue-black, so the cloth and gold read as objects in low light. Every text
colour must hold 4.5:1 on `--stone` (`--quiet` is about 8:1).

Gold appears as lettering and engraving on cloth and as the small volume folio. Amber
(`--accent`) is for state only: focus and the meter. Body text stays ivory on the dark ground.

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

The masthead mark is his own Bitmoji (`avatar.webp`), cut out onto the dark ground in a thin
gilt ring. Pointing at it crossfades to the waving pose (`avatar-wave.webp`), lifted 2px. His
call on 2026-12-26, over a photo cameo and a drawn toy figure, and against the earlier
no-mascot note, so keep it to the corner and keep it small.

## Motion

- The opening uses CSS perspective and a single eased sequence. The Contents menu skips it.
- Hover on the shelf (pointer devices only, and keyboard focus): the pointed-at volume is pulled
  out by its top edge (lifted, tilted toward the reader, a deeper shadow) while the other five
  shrink slightly and dim, about 0.5 s. It is the prelude to the opening, not a second showpiece;
  nothing else on the page animates on hover. Reduced motion keeps the dimming and drops the movement.
- `prefers-reduced-motion`: chapters open immediately and the meter needle stays still
  (stages highlight instead).
- Escape returns to the collection; browser back and forward move between chapters.

## Figures (Volume I)

Three engraved diagrams on `#1c1914` panels, each one illustrating its article: twelve rules
where four to nine are struck out, the per-minute cost curve drawing down, and a run through
eight workflow nodes with two skipped. Each plays once when about half of it is on screen and
resets when it leaves, so the next visit plays again. Their final state is the CSS default, so
without JavaScript, or with reduced motion, they appear finished. All three are illustrative and
their captions say so; none carries a number that could read as a result.

## The meter (Volume II)

An engraved 0 to 1,200 ms scale with a fine needle and four stage segments. Voice and Text
modes, and a Run turn control. It runs one turn by itself shortly after Volume II opens. The
numbers are illustrative and the caption says so.

## Accessibility invariants

- Visible keyboard focus everywhere.
- Text contrast at least 4.5:1.
- Works at 375 px with no horizontal scroll.
- With JavaScript off, every chapter and both budgets are visible and the spines are links.

## Copy conventions

- "Built" only for hands-on work; "Led", "Designed", "Owned", "Shipped" are distinct.
- Never invent a metric, race time, grade or date.
- No em dashes in prose, no "not X but Y" lines, no one-line aphorism closers.

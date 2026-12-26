#!/bin/sh
# Rebuilds og.png (1200x630) as a screenshot of the site's own first screen, so the card
# always matches the page. Run from the repo root:
#
#     sh tools/make-og.sh        # Volume III pulled off the shelf
#     sh tools/make-og.sh 1      # Volume I instead; 0 for the shelf at rest
#
# A screenshot has no pointer, so the shelf hover is staged: a throwaway copy of the page
# marks one volume `og-pull` and repeats the hover rules for that class. The copy sits in
# the repo root (relative assets resolve) and is deleted afterwards.
#
# Not part of the build: og.png is committed. Chrome needs a moment to fetch the fonts,
# hence virtual-time-budget.
set -e
VOL="${1:-3}"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TMP="$PWD/.og-render.html"
trap 'rm -f "$TMP"' EXIT

POSE='<style>.library .spine{transform-origin:50% 100%} .library .book.og-pull{z-index:2} .library .book.og-pull .spine{transform:perspective(900px) translateY(-1.6%) rotateX(-5deg) scale(1.04);filter:brightness(1.07);box-shadow:inset 0 1px 1px #ffffff4f,inset 0 -2px 2px #0007,0 2.6cqw 3.4cqw -1cqw #000d} .library:has(.og-pull) .book:not(.og-pull) .spine{transform:scale(.95);filter:brightness(.6) saturate(.85)}</style>'

awk -v vol="$VOL" -v pose="$POSE" '
  /<\/head>/ && vol > 0 { sub(/<\/head>/, pose "</head>") }
  {
    while (vol > 0 && match($0, /class="book /)) {
      n++
      head = substr($0, 1, RSTART + RLENGTH - 1); rest = substr($0, RSTART + RLENGTH)
      if (n == vol) { $0 = head "og-pull " rest; break }
      out = out head; $0 = rest
    }
    print out $0; out = ""
  }' index.html > "$TMP"

"$CHROME" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --window-size=1200,630 \
  --virtual-time-budget=6000 \
  --screenshot="$PWD/og.png" \
  "file://$TMP" 2>/dev/null
echo "og.png rebuilt"

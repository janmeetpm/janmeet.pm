#!/bin/sh
# Rebuilds og.png (1200x630) as a screenshot of the site's own first screen, so the card
# always matches the page. Run from the repo root:
#
#     sh tools/make-og.sh
#
# Not part of the build: og.png is committed. Chrome needs a moment to fetch the fonts,
# hence virtual-time-budget.
set -e
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --window-size=1200,630 \
  --virtual-time-budget=6000 \
  --screenshot="$PWD/og.png" \
  "file://$PWD/index.html" 2>/dev/null
echo "og.png rebuilt"

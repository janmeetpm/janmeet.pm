#!/usr/bin/env python3
"""Rebuilds favicon.ico (16, 32 and 48px) and apple-touch-icon.png (180px) from the masthead
Bitmoji, avatar.webp. Run from the repo root:

    python3 tools/make-favicon.py

Not part of the build; the outputs are committed. There is no PIL on this machine, so the
drawing happens in headless Chrome: a throwaway page holds avatar.webp as a data URI (a file://
image would taint the canvas), crops the head, downsamples in halving steps so 16px stays
legible, and writes PNG data URLs into the page, which --dump-dom hands back. The ICO holds
the PNGs as they are; every current browser reads PNG-in-ICO.

The tab icon is the head alone on a transparent ground (turban, face, beard), because the
shoulders are noise at 16px. The touch icon keeps the shoulders on the site's dark ground,
since iOS fills transparency with black and rounds the corners itself.
"""
import base64
import html
import json
import re
import struct
import subprocess
import tempfile
from pathlib import Path

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HEAD = (40, 33, 178)  # x, y, size of the head square in the 248px avatar

PAGE = """<!doctype html><html><body><img id=i src="data:image/webp;base64,%s"><pre id=o></pre>
<script>
function down(src, sx, sy, ss, size, ground) {
  let c = document.createElement('canvas'), w = ss;
  c.width = c.height = w; c.getContext('2d').drawImage(src, sx, sy, ss, ss, 0, 0, w, w);
  while (w / 2 >= size) {
    const n = document.createElement('canvas'); n.width = n.height = Math.round(w / 2);
    const x = n.getContext('2d'); x.imageSmoothingQuality = 'high';
    x.drawImage(c, 0, 0, n.width, n.height); c = n; w = n.width;
  }
  const out = document.createElement('canvas'); out.width = out.height = size;
  const x = out.getContext('2d'); x.imageSmoothingQuality = 'high';
  if (ground) {
    const g = x.createRadialGradient(size/2, size*.35, 0, size/2, size*.35, size*.75);
    g.addColorStop(0, '#2a241c'); g.addColorStop(1, '#110f0c');
    x.fillStyle = g; x.fillRect(0, 0, size, size);
  }
  x.drawImage(c, 0, 0, size, size);
  return out.toDataURL('image/png');
}
i.onload = () => {
  const [hx, hy, hs] = %s, out = {};
  for (const s of [16, 32, 48]) out[s] = down(i, hx, hy, hs, s, false);
  out.touch = down(i, 0, 0, i.naturalWidth, 180, true);
  document.getElementById('o').textContent = JSON.stringify(out);
};
</script></body></html>"""


def main() -> None:
    avatar = base64.b64encode(Path("avatar.webp").read_bytes()).decode()
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "favicon.html"
        page.write_text(PAGE % (avatar, json.dumps(list(HEAD))))
        dom = subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=4000",
             "--dump-dom", page.as_uri()],
            capture_output=True, text=True, check=True).stdout
    data = json.loads(html.unescape(re.search(r'<pre id="o">(.*?)</pre>', dom, re.S).group(1)))
    png = {k: base64.b64decode(v.split(",", 1)[1]) for k, v in data.items()}

    sizes = [16, 32, 48]
    header = struct.pack("<HHH", 0, 1, len(sizes))
    offset = len(header) + 16 * len(sizes)
    entries, blobs = b"", b""
    for s in sizes:
        blob = png[str(s)]
        entries += struct.pack("<BBBBHHII", s, s, 0, 0, 1, 32, len(blob), offset + len(blobs))
        blobs += blob
    Path("favicon.ico").write_bytes(header + entries + blobs)
    Path("apple-touch-icon.png").write_bytes(png["touch"])
    print("favicon.ico and apple-touch-icon.png rebuilt")


if __name__ == "__main__":
    main()

"""Draw the Ear Lab app icons: writes the SVG sources here and the PNGs into app/icons/, and renders app/og.png.

The motif is the app's Camelot wheel as a jog wheel: twelve cream segments on a black platter, the one that is live in
orange, and the play triangle in the hub. Colours are the tokens in ../DESIGN.md section 3. No VONI logo.

    py docs/design/icons/build_icons.py            # needs Pillow and Chrome (or set CHROME to another Chromium)
"""
import math, os, pathlib, subprocess, sys, tempfile
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
APP = HERE.parents[2] / "app"
CHROME = os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
BLACK, NIGHT, CREAM, ORANGE = "#0A0A0B", "#0D1726", "#FFEBAF", "#D96E01"

def pt(r, deg):
    a = math.radians(deg - 90)
    return f"{256 + r * math.cos(a):.2f} {256 + r * math.sin(a):.2f}"

def segment(r0, r1, mid, width, gap, fill):
    """One ring segment with parallel gaps: `gap` is the width of the slit in px, the same at both radii."""
    h1, h0 = width / 2 - math.degrees(gap / 2 / r1), width / 2 - math.degrees(gap / 2 / r0)
    big = 1 if width > 180 else 0
    return (f'<path fill="{fill}" d="M{pt(r1, mid - h1)}A{r1} {r1} 0 {big} 1 {pt(r1, mid + h1)}'
            f'L{pt(r0, mid + h0)}A{r0} {r0} 0 {big} 0 {pt(r0, mid - h0)}Z"/>')

def triangle(size, fill):
    """Play triangle centred on its centroid, with softened corners."""
    x, h = size * 0.866, size / 2
    return (f'<path fill="{fill}" stroke="{fill}" stroke-width="{size * .16:.1f}" stroke-linejoin="round" '
            f'd="M{256 - x / 3:.1f} {256 - h:.1f}L{256 + 2 * x / 3:.1f} 256L{256 - x / 3:.1f} {256 + h:.1f}Z"/>')

def wheel(k=1.0):
    """k scales the whole motif; the outer edge is the platter, 236 px at k = 1."""
    s = f'<circle cx="256" cy="256" r="{236 * k:.1f}" fill="{BLACK}"/>'
    for i in range(12):
        s += segment(round(116 * k, 1), round(212 * k, 1), i * 30, 30, 13 * k, ORANGE if i == 1 else CREAM)
    return s + triangle(92 * k, ORANGE)

def favicon():
    """At 32 px twelve segments turn to mush: one cream ring, the live segment in orange, the triangle.
    The black disc keeps the cream visible on a light tab bar."""
    return (f'<circle cx="256" cy="256" r="256" fill="{BLACK}"/>' + segment(136, 226, 210, 300, 40, CREAM)
            + segment(136, 226, 30, 60, 40, ORANGE) + triangle(132, ORANGE))

def svg(body, bg=None, radius=0):
    back = f'<rect width="512" height="512" rx="{radius}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">{back}{body}</svg>\n'

SOURCES = {
    "icon.svg": svg(wheel(), NIGHT, 112),               # rounded tile, transparent corners
    "icon-maskable.svg": svg(wheel(0.84), NIGHT),       # platter radius 198 < 204.8, the maskable safe zone
    "apple-touch-icon.svg": svg(wheel(0.92), NIGHT),    # square and opaque: iOS rounds it
    "favicon.svg": svg(favicon()),
}
PNGS = [("icon.svg", "icon-192.png", 192), ("icon.svg", "icon-512.png", 512), ("icon-maskable.svg", "icon-maskable-512.png", 512),
        ("apple-touch-icon.svg", "apple-touch-icon.png", 180), ("favicon.svg", "favicon-32.png", 32)]

def shoot(page, w, h, scale=1):
    """Screenshot a local file with headless Chrome and return it as a Pillow image."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        out = pathlib.Path(tmp) / "s.png"
        subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={tmp}/u",
                        "--default-background-color=00000000", f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                        "--virtual-time-budget=3000", f"--screenshot={out}", page.as_uri()], check=True, capture_output=True)
        im = Image.open(out); im.load()
        return im

def main():
    for name, text in SOURCES.items():
        (HERE / name).write_text(text, encoding="utf-8", newline="\n")
    big = {n: shoot(HERE / n, 512, 512, 2) for n in SOURCES}
    for src, name, size in PNGS:
        im = big[src].resize((size, size), Image.LANCZOS)
        if src in ("icon-maskable.svg", "apple-touch-icon.svg"):
            im = im.convert("RGB")
        im.save(APP / "icons" / name, optimize=True)
        print(name, im.size, im.mode, (APP / "icons" / name).stat().st_size, "bytes")
    og = HERE.parent / "og.html"
    if og.exists():
        shoot(og, 1200, 630).convert("RGB").save(APP / "og.png", optimize=True)
        print("og.png", (APP / "og.png").stat().st_size, "bytes")

if __name__ == "__main__":
    sys.exit(main())

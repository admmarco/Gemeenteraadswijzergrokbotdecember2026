# Maakt de app-iconen voor de installeerbare versie (vercel/icons/).
# Ontwerp: donkere achtergrond met een ring van de 17 SDG-kleuren, zoals het logo in de kop van de site.
# Alle iconen zijn "maskable": de ring blijft binnen de veilige zone, zodat Android ze rond of afgerond kan bijsnijden.
import math, os, sys
import cairocffi as cairo

P = sys.argv[1]; out = os.path.join(P, "vercel", "icons"); os.makedirs(out, exist_ok=True)
SDG = ["#E5243B","#DDA63A","#4C9F38","#C5192D","#FF3A21","#26BDE2","#FCC30B","#A21942","#FD6925",
       "#DD1367","#FD9D24","#BF8B2E","#3F7E44","#0A97D9","#56C02B","#00689D","#19486A"]
BG, CENTER = "#0b5d69", "#ffffff"

def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

def icon(size, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(s)
    c.set_source_rgb(*rgb(BG)); c.paint()
    cx = cy = size / 2; ro, ri = size * 0.34, size * 0.20      # binnen de veilige zone (40% straal)
    gap = math.radians(1.6); n = len(SDG); start = -math.pi / 2
    for i, col in enumerate(SDG):
        a0 = start + i * 2 * math.pi / n + gap / 2; a1 = start + (i + 1) * 2 * math.pi / n - gap / 2
        c.new_path(); c.arc(cx, cy, ro, a0, a1); c.arc_negative(cx, cy, ri, a1, a0); c.close_path()
        c.set_source_rgb(*rgb(col)); c.fill()
    c.arc(cx, cy, ri - size * 0.025, 0, 2 * math.pi); c.set_source_rgb(*rgb(CENTER)); c.fill()
    # kompasnaald (de 'wijzer'), schuin naar rechtsboven: bovenhelft accentkleur, onderhelft grijs
    L, W = size * 0.135, size * 0.042; ang = math.radians(45)
    ux, uy = math.sin(ang), -math.cos(ang); px, py = -uy, ux
    tip = (cx + ux * L, cy + uy * L); tail = (cx - ux * L, cy - uy * L)
    left = (cx + px * W, cy + py * W); right = (cx - px * W, cy - py * W)
    for pts, col in [((tip, left, right), BG), ((tail, left, right), "#9fb3b8")]:
        c.move_to(*pts[0]); c.line_to(*pts[1]); c.line_to(*pts[2]); c.close_path(); c.set_source_rgb(*rgb(col)); c.fill()
    c.arc(cx, cy, size * 0.016, 0, 2 * math.pi); c.set_source_rgb(*rgb(CENTER)); c.fill()
    s.write_to_png(path)

for n, sz in [("icon-192.png", 192), ("icon-512.png", 512), ("apple-touch-icon.png", 180), ("favicon-32.png", 32)]:
    icon(sz, os.path.join(out, n))
print("iconen:", sorted(os.listdir(out)))

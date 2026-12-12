"""Render the Giltwater scenario's coordinate map as a printable SVG.

Uses only the Python standard library. Run from the repository root:
    python3 tools/render_map.py
"""

from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "GILTWATER_MAP.svg"
SIDE = 34
DX = math.sqrt(3) * SIDE
X0, Y0 = 90, 105


def qr(name: str) -> tuple[int, int]:
    return ord(name[0]) - ord("A"), int(name[1:]) - 1


def xy(name: str) -> tuple[float, float]:
    q, r = qr(name)
    return X0 + DX * (q + r / 2), Y0 + 1.5 * SIDE * r


def adjacent(a: str, b: str) -> bool:
    aq, ar = qr(a)
    bq, br = qr(b)
    return (bq - aq, br - ar) in {
        (1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)
    }


def line_path(path: str) -> list[tuple[str, str]]:
    cells = path.split("–")
    edges = list(zip(cells, cells[1:]))
    assert all(adjacent(a, b) for a, b in edges), path
    return edges


terrains = {
    "woods": "E02 E05 H01 H05 I07 J02".split(),
    "hills": "H04 I04 J04 H08 I08".split(),
    "marsh": "E08 F08 G08".split(),
    "town": "C03 D03 D06 H03 I03 I06 J06 K03".split(),
    "city": "K05".split(),
    "fort": "G03 G06".split(),
}
colors = {
    "clear": "#f4eedc", "woods": "#bfd2af", "hills": "#d6c49b",
    "marsh": "#b8d1c5", "town": "#dec7a5", "city": "#c6b2a0",
    "fort": "#d4ad96",
}
terrain_of = {cell: kind for kind, cells in terrains.items() for cell in cells}

rail_paths = [
    "A03–B03–C03–D03–E03–F03–G03–H03–I03–J03–K03–L03",
    "A06–B06–C06–D06–E06–F06–G06–H06–I06–J06–K06–L06",
    "D03–D04–D05–D06", "I03–I04–I05–I06", "A03–A04",
    "L06–L05–K05–J05–J06",
]
rails = [edge for path in rail_paths for edge in line_path(path)]
river = [(f"F{r:02d}", f"G{r:02d}") for r in range(1, 9)]
river += [(f"F{r:02d}", f"G{r-1:02d}") for r in range(2, 9)]
assert all(adjacent(a, b) for a, b in river)
bridges = [("F03", "G03"), ("F06", "G06")]
fords = [("F02", "G02"), ("F07", "G07")]

sites = {
    "A04": "PORT", "B03": "WORKS", "B06": "COAL", "C03": "ENGINE",
    "D03": "DEPOT", "D05": "PUMP", "D06": "DEPOT", "I03": "DEPOT",
    "I06": "DEPOT", "J06": "COAL", "K03": "WORKS", "K05": "ENGINE",
    "K06": "PUMP", "L05": "PORT",
}


def polygon(name: str) -> str:
    x, y = xy(name)
    return " ".join(
        f"{x + SIDE * math.cos(math.radians(deg)):.1f},"
        f"{y + SIDE * math.sin(math.radians(deg)):.1f}"
        for deg in (-90, -30, 30, 90, 150, 210)
    )


def shared_edge(a: str, b: str) -> tuple[tuple[float, float], tuple[float, float]]:
    ax, ay = xy(a)
    bx, by = xy(b)
    vx, vy = bx - ax, by - ay
    length = math.hypot(vx, vy)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    px, py = -vy / length * SIDE / 2, vx / length * SIDE / 2
    return (mx - px, my - py), (mx + px, my + py)


parts = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="680" viewBox="0 0 1200 680">',
    '<rect width="1200" height="680" fill="#fffdf8"/>',
    '<text x="60" y="45" class="title">Giltwater Crossing</text>',
    '<text x="60" y="67" class="sub">10 km per hex · day turns · Coalition west / Accord east</text>',
    '<style>.title{font:700 28px Georgia,serif;fill:#2a2926}.sub{font:14px Arial,sans-serif;fill:#555}'
    '.coord{font:700 10px Arial,sans-serif;fill:#38403c;text-anchor:middle}'
    '.site{font:700 9px Arial,sans-serif;fill:#342d24;text-anchor:middle}'
    '.legend{font:14px Arial,sans-serif;fill:#333}.small{font:11px Arial,sans-serif;fill:#555}</style>',
]

for r in range(8):
    for q in range(12):
        name = f"{chr(ord('A')+q)}{r+1:02d}"
        kind = terrain_of.get(name, "clear")
        parts.append(
            f'<polygon points="{polygon(name)}" fill="{colors[kind]}" '
            'stroke="#9d998b" stroke-width="1"/>'
        )

for a, b in rails:
    ax, ay = xy(a)
    bx, by = xy(b)
    parts.append(
        f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" '
        'stroke="#7d4836" stroke-width="5" opacity=".76"/>'
    )
    parts.append(
        f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" '
        'stroke="#f7eee3" stroke-width="1.5" stroke-dasharray="3 4"/>'
    )

for a, b in river:
    (x1, y1), (x2, y2) = shared_edge(a, b)
    parts.append(
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        'stroke="#377eac" stroke-width="7" stroke-linecap="round"/>'
    )

for a, b in bridges:
    ax, ay = xy(a)
    bx, by = xy(b)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    parts.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="9" fill="#f5d482" stroke="#5b4631" stroke-width="2"/>')
    parts.append(f'<text x="{mx:.1f}" y="{my+3:.1f}" class="coord">B</text>')

for a, b in fords:
    ax, ay = xy(a)
    bx, by = xy(b)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    parts.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="7" fill="#f9f4e6" stroke="#377eac" stroke-width="2"/>')
    parts.append(f'<text x="{mx:.1f}" y="{my+3:.1f}" class="coord">F</text>')

for r in range(8):
    for q in range(12):
        name = f"{chr(ord('A')+q)}{r+1:02d}"
        x, y = xy(name)
        parts.append(f'<text x="{x:.1f}" y="{y-5:.1f}" class="coord">{name}</text>')
        if name in sites:
            parts.append(f'<text x="{x:.1f}" y="{y+9:.1f}" class="site">{escape(sites[name])}</text>')
        elif name in ("G03", "G06"):
            parts.append(f'<text x="{x:.1f}" y="{y+9:.1f}" class="site">FORT II</text>')

parts += [
    '<rect x="65" y="560" width="1050" height="93" rx="6" fill="#f4f1e8" stroke="#b8b1a3"/>',
    '<text x="85" y="587" class="legend">Terrain: clear · green woods · ochre hills · blue-green marsh · tan town · dark tan city · salmon fort</text>',
    '<text x="85" y="609" class="legend">Brown line = rail and road · blue border = Giltwater River · B = bridge · F = ford</text>',
    '<text x="85" y="635" class="small">See GILTWATER_SCENARIO.md for sea zones, counters, site output, and exact setup. This map is the printable land board.</text>',
    '</svg>',
]

OUT.write_text("\n".join(parts), encoding="utf-8")
print(OUT)

# Also write a raster preview when Pillow is available. The SVG remains the
# authoritative printable map and needs no third-party package.
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    pass
else:
    canvas = Image.new("RGB", (1200, 680), "#fffdf8")
    draw = ImageDraw.Draw(canvas)
    font_file = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    regular = ImageFont.truetype(str(font_file), 10) if font_file.exists() else ImageFont.load_default()
    small = ImageFont.truetype(str(font_file), 9) if font_file.exists() else ImageFont.load_default()
    legend_font = ImageFont.truetype(str(font_file), 14) if font_file.exists() else ImageFont.load_default()
    title_font = ImageFont.truetype(str(font_file), 28) if font_file.exists() else ImageFont.load_default()
    draw.text((60, 23), "Giltwater Crossing", fill="#2a2926", font=title_font)
    draw.text((60, 50), "10 km per hex · day turns · Coalition west / Accord east", fill="#555555", font=legend_font)
    for r in range(8):
        for q in range(12):
            name = f"{chr(ord('A')+q)}{r+1:02d}"
            x, y = xy(name)
            vertices = [
                (x + SIDE * math.cos(math.radians(deg)), y + SIDE * math.sin(math.radians(deg)))
                for deg in (-90, -30, 30, 90, 150, 210)
            ]
            draw.polygon(vertices, fill=colors[terrain_of.get(name, "clear")], outline="#9d998b")
    for a, b in rails:
        draw.line((xy(a), xy(b)), fill="#7d4836", width=5)
    for a, b in river:
        draw.line(shared_edge(a, b), fill="#377eac", width=7)
    for a, b in bridges:
        ax, ay = xy(a)
        bx, by = xy(b)
        mx, my = (ax + bx) / 2, (ay + by) / 2
        draw.ellipse((mx-9, my-9, mx+9, my+9), fill="#f5d482", outline="#5b4631", width=2)
        draw.text((mx, my), "B", fill="#38403c", font=regular, anchor="mm")
    for a, b in fords:
        ax, ay = xy(a)
        bx, by = xy(b)
        mx, my = (ax + bx) / 2, (ay + by) / 2
        draw.ellipse((mx-7, my-7, mx+7, my+7), fill="#f9f4e6", outline="#377eac", width=2)
        draw.text((mx, my), "F", fill="#38403c", font=regular, anchor="mm")
    for r in range(8):
        for q in range(12):
            name = f"{chr(ord('A')+q)}{r+1:02d}"
            x, y = xy(name)
            draw.text((x, y-5), name, fill="#38403c", font=regular, anchor="mm")
            label = sites.get(name, "FORT II" if name in ("G03", "G06") else "")
            if label:
                draw.text((x, y+10), label, fill="#342d24", font=small, anchor="mm")
    draw.rounded_rectangle((65, 560, 1115, 653), radius=6, fill="#f4f1e8", outline="#b8b1a3")
    draw.text((85, 573), "Terrain: clear · green woods · ochre hills · blue-green marsh · tan town · dark tan city · salmon fort", fill="#333333", font=legend_font)
    draw.text((85, 597), "Brown line = rail and road · blue border = Giltwater River · B = bridge · F = ford", fill="#333333", font=legend_font)
    draw.text((85, 627), "See GILTWATER_SCENARIO.md for sea zones, counters, site output, and exact setup.", fill="#555555", font=regular)
    preview = ROOT / "GILTWATER_MAP.png"
    canvas.save(preview)
    print(preview)

#!/usr/bin/env python3
"""Night Shift Operator: Retro-Futuristic Mission Patch.

Draws one original mission-patch illustration card as a standalone SVG:
a bold robot-head silhouette under a crescent moon, ringed by an orbit
arc, with crisp high-contrast lettering sized to stay legible at
sleeve-patch scale. Pure standard library, no external assets.

Usage:
    python3 main.py            # writes patch.svg next to this file
    python3 main.py out.svg    # writes to the given path
    python3 main.py -          # prints the SVG to stdout
"""

import math
import sys
from pathlib import Path

# --- Palette: deep-space navy, signal cream, alert coral, mint glow. ---
NAVY = "#101736"
NAVY_DEEP = "#0A0F2B"
CREAM = "#F4E9C8"
CORAL = "#FF5A47"
MINT = "#3EE6C4"
GOLD = "#FFC94D"

WIDTH = 900
HEIGHT = 900
CX = WIDTH // 2
CY = HEIGHT // 2


def star(cx, cy, r, fill):
    """Return a four-point sparkle star centred at (cx, cy)."""
    inner = r * 0.28
    points = []
    for i in range(8):
        angle = math.pi / 4 * i - math.pi / 2
        radius = r if i % 2 == 0 else inner
        points.append(f"{cx + radius * math.cos(angle):.1f},"
                      f"{cy + radius * math.sin(angle):.1f}")
    return f'<polygon points="{" ".join(points)}" fill="{fill}"/>'


def orbit_arc():
    """Dashed elliptical orbit ring tilted across the patch, with a satellite."""
    parts = [
        f'<ellipse cx="{CX}" cy="{CY + 10}" rx="330" ry="118" fill="none" '
        f'stroke="{MINT}" stroke-width="7" stroke-dasharray="26 18" '
        f'transform="rotate(-18 {CX} {CY + 10})"/>'
    ]
    # Satellite bead sitting on the orbit at its upper-right sweep.
    angle = math.radians(-52)
    sx = CX + 330 * math.cos(angle)
    sy = CY + 10 + 118 * math.sin(angle)
    tilt = math.radians(-18)
    rx = CX + (sx - CX) * math.cos(tilt) - (sy - CY - 10) * math.sin(tilt)
    ry = CY + 10 + (sx - CX) * math.sin(tilt) + (sy - CY - 10) * math.cos(tilt)
    parts.append(f'<circle cx="{rx:.0f}" cy="{ry:.0f}" r="17" fill="{GOLD}"/>')
    parts.append(f'<circle cx="{rx:.0f}" cy="{ry:.0f}" r="17" fill="none" '
                 f'stroke="{NAVY_DEEP}" stroke-width="5"/>')
    return "\n    ".join(parts)


def crescent_moon():
    """Crescent moon behind the robot's head, cut by an offset navy disc."""
    return (
        f'<circle cx="{CX + 118}" cy="{CY - 168}" r="104" fill="{GOLD}"/>\n'
        f'    <circle cx="{CX + 162}" cy="{CY - 196}" r="92" fill="{NAVY}"/>'
    )


def robot_head():
    """Bold, simple robot-head silhouette: dome, visor eyes, antenna, jaw grille."""
    head_x, head_y, head_w, head_h = CX - 150, CY - 150, 300, 270
    parts = [
        # Antenna stem and beacon.
        f'<line x1="{CX}" y1="{head_y - 6}" x2="{CX}" y2="{head_y - 78}" '
        f'stroke="{CREAM}" stroke-width="14" stroke-linecap="round"/>',
        f'<circle cx="{CX}" cy="{head_y - 96}" r="24" fill="{CORAL}"/>',
        f'<circle cx="{CX}" cy="{head_y - 96}" r="24" fill="none" '
        f'stroke="{NAVY_DEEP}" stroke-width="6"/>',
        # Ear pods.
        f'<rect x="{head_x - 42}" y="{head_y + 96}" width="42" height="92" '
        f'rx="16" fill="{CORAL}"/>',
        f'<rect x="{head_x + head_w}" y="{head_y + 96}" width="42" height="92" '
        f'rx="16" fill="{CORAL}"/>',
        # Head shell.
        f'<rect x="{head_x}" y="{head_y}" width="{head_w}" height="{head_h}" '
        f'rx="64" fill="{CREAM}"/>',
        f'<rect x="{head_x}" y="{head_y}" width="{head_w}" height="{head_h}" '
        f'rx="64" fill="none" stroke="{NAVY_DEEP}" stroke-width="10"/>',
        # Visor band.
        f'<rect x="{head_x + 34}" y="{head_y + 66}" width="{head_w - 68}" '
        f'height="88" rx="44" fill="{NAVY_DEEP}"/>',
    ]
    # Two glowing eyes inside the visor.
    for dx in (-62, 62):
        parts.append(
            f'<circle cx="{CX + dx}" cy="{head_y + 110}" r="25" fill="{MINT}"/>'
        )
        parts.append(
            f'<circle cx="{CX + dx - 8}" cy="{head_y + 101}" r="8" fill="#FFFFFF"/>'
        )
    # Jaw grille: three short vertical slots.
    for dx in (-46, 0, 46):
        parts.append(
            f'<rect x="{CX + dx - 9}" y="{head_y + 186}" width="18" height="48" '
            f'rx="9" fill="{NAVY}"/>'
        )
    # Cheek bolts.
    for dx in (-112, 112):
        parts.append(
            f'<circle cx="{CX + dx}" cy="{head_y + 210}" r="11" fill="{CORAL}"/>'
        )
    return "\n    ".join(parts)


def curved_text():
    """Patch lettering on circular paths: title above, motto below."""
    top_r = 368
    bottom_r = 368
    return f"""<defs>
      <path id="arc-top" d="M {CX - top_r} {CY} A {top_r} {top_r} 0 0 1 {CX + top_r} {CY}" fill="none"/>
      <path id="arc-bottom" d="M {CX - bottom_r} {CY} A {bottom_r} {bottom_r} 0 0 0 {CX + bottom_r} {CY}" fill="none"/>
    </defs>
    <text font-family="'Arial Black', Arial, sans-serif" font-size="57"
          font-weight="900" letter-spacing="6" fill="{CREAM}">
      <textPath href="#arc-top" startOffset="50%" text-anchor="middle">NIGHT SHIFT OPERATOR</textPath>
    </text>
    <text font-family="'Arial Black', Arial, sans-serif" font-size="44"
          font-weight="900" letter-spacing="10" fill="{GOLD}">
      <textPath href="#arc-bottom" startOffset="50%" text-anchor="middle">EST. 2026</textPath>
    </text>"""


def build_svg():
    """Assemble the full patch card and return it as an SVG string."""
    stars = "\n    ".join([
        star(CX - 268, CY - 238, 26, CREAM),
        star(CX - 318, CY - 84, 18, MINT),
        star(CX + 292, CY + 118, 20, CREAM),
        star(CX - 238, CY + 196, 16, GOLD),
        star(CX + 238, CY - 300, 15, MINT),
        star(CX - 150, CY - 300, 13, GOLD),
        star(CX + 312, CY - 190, 12, CREAM),
        star(CX - 300, CY + 70, 12, GOLD),
    ])
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}"
     viewBox="0 0 {WIDTH} {HEIGHT}" role="img"
     aria-label="Night Shift Operator retro-futuristic mission patch">
  <title>Night Shift Operator — Retro-Futuristic Mission Patch</title>
  <!-- Card backdrop -->
  <rect x="0" y="0" width="{WIDTH}" height="{HEIGHT}" fill="{NAVY_DEEP}"/>
  <!-- Patch body: stitched double ring -->
  <circle cx="{CX}" cy="{CY}" r="428" fill="{NAVY}"/>
  <circle cx="{CX}" cy="{CY}" r="428" fill="none" stroke="{CORAL}" stroke-width="10"/>
  <circle cx="{CX}" cy="{CY}" r="404" fill="none" stroke="{CREAM}"
          stroke-width="4" stroke-dasharray="14 10"/>
  <circle cx="{CX}" cy="{CY}" r="322" fill="{NAVY_DEEP}"/>
  <circle cx="{CX}" cy="{CY}" r="322" fill="none" stroke="{MINT}" stroke-width="5"/>
  <!-- Sky details -->
    {stars}
    {crescent_moon()}
  <!-- Emblem -->
    {orbit_arc()}
    {robot_head()}
  <!-- Lettering -->
    {curved_text()}
  <!-- Side rivets separating title and motto -->
  <circle cx="{CX - 368}" cy="{CY}" r="13" fill="{CORAL}"/>
  <circle cx="{CX + 368}" cy="{CY}" r="13" fill="{CORAL}"/>
</svg>
"""


def main(argv):
    svg = build_svg()
    if len(argv) > 1 and argv[1] == "-":
        sys.stdout.write(svg)
        return 0
    out = Path(argv[1]) if len(argv) > 1 else Path(__file__).with_name("patch.svg")
    out.write_text(svg, encoding="utf-8")
    print(f"Wrote {out} ({len(svg)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

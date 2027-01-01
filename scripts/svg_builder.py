"""Reusable programmatic SVG diagram builder for Java-Full-Stack-Product-Engineering.

Generates crisp, high-contrast, scalable SVG diagrams with:
- Consistent color palette & typography
- Rounded component boxes, badges, databases, queues, actors, UML classes, ER tables
- Orthogonal & straight connectors with proper arrowheads
- Accessible <title> and <desc> elements
- Automated XML validity check on save
"""

from __future__ import annotations

import html
import math
from pathlib import Path
import xml.etree.ElementTree as ET


# Engineering handbook light theme palette (crisp on white or dark GitHub/IDE backgrounds)
PALETTE = {
    "bg": "#FFFFFF",
    "surface": "#F8FAFC",
    "border": "#CBD5E1",
    "text": "#0F172A",
    "muted": "#475569",
    "subtle": "#64748B",
    "blue_fill": "#DBEAFE",
    "blue_stroke": "#2563EB",
    "blue_text": "#1E3A8A",
    "green_fill": "#DCFCE7",
    "green_stroke": "#16A34A",
    "green_text": "#14532D",
    "amber_fill": "#FEF3C7",
    "amber_stroke": "#D97706",
    "amber_text": "#78350F",
    "purple_fill": "#F3E8FF",
    "purple_stroke": "#7C3AED",
    "purple_text": "#4C1D95",
    "red_fill": "#FEE2E2",
    "red_stroke": "#DC2626",
    "red_text": "#7F1D1D",
    "teal_fill": "#CCFBF1",
    "teal_stroke": "#0D9488",
    "teal_text": "#134E4A",
    "slate_fill": "#F1F5F9",
    "slate_stroke": "#475569",
    "slate_text": "#0F172A",
    "arrow": "#334155",
}

FONT_SANS = "Segoe UI, Inter, -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "Consolas, 'Cascadia Mono', 'Fira Code', Menlo, monospace"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


class SvgCanvas:
    """Minimal, deterministic SVG layout builder."""

    def __init__(self, width: int, height: int, title: str, description: str = "", bg: str = "#FFFFFF") -> None:
        self.width = width
        self.height = height
        self.title = title
        self.description = description or title
        self.bg = bg
        self.elements: list[str] = []
        self.defs: list[str] = [
            f'<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{PALETTE["arrow"]}"/></marker>',
            f'<marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{PALETTE["blue_stroke"]}"/></marker>',
            f'<marker id="arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{PALETTE["green_stroke"]}"/></marker>',
            f'<marker id="arrow-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{PALETTE["red_stroke"]}"/></marker>',
            f'<marker id="arrow-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{PALETTE["amber_stroke"]}"/></marker>',
            f'<marker id="uml-triangle" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="10" markerHeight="10" orient="auto">'
            f'<path d="M 0 1 L 11 6 L 0 11 z" fill="#FFFFFF" stroke="{PALETTE["arrow"]}" stroke-width="1.5"/></marker>',
            f'<marker id="uml-diamond" viewBox="0 0 14 10" refX="0" refY="5" markerWidth="12" markerHeight="9" orient="auto">'
            f'<path d="M 0 5 L 7 1 L 14 5 L 7 9 z" fill="{PALETTE["arrow"]}"/></marker>',
            '<filter id="shadow" x="-4%" y="-6%" width="108%" height="114%">'
            '<feDropShadow dx="0" dy="1" stdDeviation="2" flood-color="#0F172A" flood-opacity="0.06"/></filter>',
        ]

    def raw(self, svg_fragment: str) -> None:
        self.elements.append(svg_fragment)

    def header(self, title: str, subtitle: str = "", y: int = 34) -> None:
        self.elements.append(
            f'<text x="{self.width / 2}" y="{y}" text-anchor="middle" font-family="{FONT_SANS}" '
            f'font-size="20" font-weight="700" fill="{PALETTE["text"]}">{esc(title)}</text>'
        )
        if subtitle:
            self.elements.append(
                f'<text x="{self.width / 2}" y="{y + 22}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="12.5" fill="{PALETTE["muted"]}">{esc(subtitle)}</text>'
            )

    def panel(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        fill: str = "#F8FAFC",
        stroke: str = "#CBD5E1",
        dashed: bool = False,
        label_color: str = "#334155",
        rx: float = 10,
    ) -> None:
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="1.4"{dash}/>'
        )
        if label:
            self.elements.append(
                f'<text x="{x + 12}" y="{y + 20}" font-family="{FONT_SANS}" font-size="11.5" '
                f'font-weight="700" letter-spacing="0.4" fill="{label_color}">{esc(label.upper())}</text>'
            )

    def box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        lines: list[str] | None = None,
        tone: str = "blue",
        rx: float = 8,
        title_size: float = 13,
        line_size: float = 11,
        mono_lines: bool = False,
        shadow: bool = True,
    ) -> None:
        fill = PALETTE.get(f"{tone}_fill", PALETTE["slate_fill"])
        stroke = PALETTE.get(f"{tone}_stroke", PALETTE["slate_stroke"])
        tcolor = PALETTE.get(f"{tone}_text", PALETTE["text"])
        filt = ' filter="url(#shadow)"' if shadow else ""
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="1.6"{filt}/>'
        )
        cx = x + w / 2
        lines = lines or []
        if not lines:
            self.elements.append(
                f'<text x="{cx}" y="{y + h / 2 + 4.5}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="{title_size}" font-weight="700" fill="{tcolor}">{esc(title)}</text>'
            )
            return

        total_text_h = title_size + 6 + len(lines) * (line_size + 4)
        start_y = y + (h - total_text_h) / 2 + title_size
        self.elements.append(
            f'<text x="{cx}" y="{start_y:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
            f'font-size="{title_size}" font-weight="700" fill="{tcolor}">{esc(title)}</text>'
        )
        lfont = FONT_MONO if mono_lines else FONT_SANS
        cur_y = start_y + 16
        for line in lines:
            self.elements.append(
                f'<text x="{cx}" y="{cur_y:.1f}" text-anchor="middle" font-family="{lfont}" '
                f'font-size="{line_size}" fill="{PALETTE["text"]}">{esc(line)}</text>'
            )
            cur_y += line_size + 4

    def database(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str = "",
        tone: str = "teal",
    ) -> None:
        fill = PALETTE.get(f"{tone}_fill", PALETTE["teal_fill"])
        stroke = PALETTE.get(f"{tone}_stroke", PALETTE["teal_stroke"])
        tcolor = PALETTE.get(f"{tone}_text", PALETTE["teal_text"])
        ry = 10
        self.elements.append(
            f'<path d="M {x} {y + ry} L {x} {y + h - ry} '
            f'A {w / 2} {ry} 0 0 0 {x + w} {y + h - ry} '
            f'L {x + w} {y + ry} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
        )
        self.elements.append(
            f'<ellipse cx="{x + w / 2}" cy="{y + ry}" rx="{w / 2}" ry="{ry}" '
            f'fill="#FFFFFF" fill-opacity="0.45" stroke="{stroke}" stroke-width="1.6"/>'
        )
        ty = y + h / 2 + (0 if subtitle else 6)
        self.elements.append(
            f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-family="{FONT_SANS}" '
            f'font-size="12.5" font-weight="700" fill="{tcolor}">{esc(title)}</text>'
        )
        if subtitle:
            self.elements.append(
                f'<text x="{x + w / 2}" y="{ty + 15}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="10.5" fill="{PALETTE["muted"]}">{esc(subtitle)}</text>'
            )

    def badge(self, x: float, y: float, text: str, tone: str = "slate", w: float | None = None) -> None:
        bw = w or max(54, len(text) * 6.8 + 16)
        fill = PALETTE.get(f"{tone}_fill", PALETTE["slate_fill"])
        stroke = PALETTE.get(f"{tone}_stroke", PALETTE["slate_stroke"])
        tcolor = PALETTE.get(f"{tone}_text", PALETTE["slate_text"])
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{bw}" height="20" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
        )
        self.elements.append(
            f'<text x="{x + bw / 2}" y="{y + 13.8}" text-anchor="middle" font-family="{FONT_SANS}" '
            f'font-size="10" font-weight="700" fill="{tcolor}">{esc(text)}</text>'
        )

    def arrow(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        label: str = "",
        color: str | None = None,
        marker: str = "arrow",
        dashed: bool = False,
        label_dx: float = 0,
        label_dy: float = -7,
        stroke_width: float = 1.6,
        both: bool = False,
    ) -> None:
        stroke = color or PALETTE["arrow"]
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        mstart = f' marker-start="url(#{marker})"' if both else ""
        self.elements.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{stroke_width}"{dash}{mstart} marker-end="url(#{marker})"/>'
        )
        if label:
            lx = (x1 + x2) / 2 + label_dx
            ly = (y1 + y2) / 2 + label_dy
            lw = len(label) * 6.1 + 10
            self.elements.append(
                f'<rect x="{lx - lw / 2}" y="{ly - 10}" width="{lw}" height="14" rx="3" fill="#FFFFFF" fill-opacity="0.92"/>'
            )
            self.elements.append(
                f'<text x="{lx}" y="{ly + 0.5}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="10.2" font-weight="600" fill="{PALETTE["muted"]}">{esc(label)}</text>'
            )

    def polyline_arrow(
        self,
        points: list[tuple[float, float]],
        label: str = "",
        label_pos: tuple[float, float] | None = None,
        color: str | None = None,
        marker: str = "arrow",
        dashed: bool = False,
        stroke_width: float = 1.6,
    ) -> None:
        stroke = color or PALETTE["arrow"]
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        pts = " ".join(f"{px},{py}" for px, py in points)
        self.elements.append(
            f'<polyline points="{pts}" fill="none" stroke="{stroke}" '
            f'stroke-width="{stroke_width}" stroke-linejoin="round"{dash} marker-end="url(#{marker})"/>'
        )
        if label and label_pos:
            lx, ly = label_pos
            lw = len(label) * 6.1 + 10
            self.elements.append(
                f'<rect x="{lx - lw / 2}" y="{ly - 10}" width="{lw}" height="14" rx="3" fill="#FFFFFF" fill-opacity="0.92"/>'
            )
            self.elements.append(
                f'<text x="{lx}" y="{ly + 0.5}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="10.2" font-weight="600" fill="{PALETTE["muted"]}">{esc(label)}</text>'
            )

    def text(
        self,
        x: float,
        y: float,
        content: str,
        size: float = 11.5,
        color: str | None = None,
        weight: str = "400",
        anchor: str = "start",
        mono: bool = False,
    ) -> None:
        font = FONT_MONO if mono else FONT_SANS
        fill = color or PALETTE["text"]
        self.elements.append(
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" '
            f'font-size="{size}" font-weight="{weight}" fill="{fill}">{esc(content)}</text>'
        )

    def uml_class(
        self,
        x: float,
        y: float,
        w: float,
        name: str,
        fields: list[str],
        methods: list[str],
        stereotype: str = "",
        tone: str = "blue",
    ) -> float:
        fill = PALETTE.get(f"{tone}_fill", PALETTE["blue_fill"])
        stroke = PALETTE.get(f"{tone}_stroke", PALETTE["blue_stroke"])
        tcolor = PALETTE.get(f"{tone}_text", PALETTE["blue_text"])
        hdr_h = 40 if stereotype else 28
        f_h = max(20, len(fields) * 15 + 10)
        m_h = max(20, len(methods) * 15 + 10)
        total_h = hdr_h + f_h + m_h

        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{total_h}" rx="6" fill="#FFFFFF" '
            f'stroke="{stroke}" stroke-width="1.5" filter="url(#shadow)"/>'
        )
        self.elements.append(
            f'<path d="M {x} {y + 6} Q {x} {y} {x + 6} {y} L {x + w - 6} {y} '
            f'Q {x + w} {y} {x + w} {y + 6} L {x + w} {y + hdr_h} L {x} {y + hdr_h} Z" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
        )
        if stereotype:
            self.text(x + w / 2, y + 14, f"<<{stereotype}>>", size=9.5, color=tcolor, weight="600", anchor="middle")
            self.text(x + w / 2, y + 30, name, size=12, color=tcolor, weight="700", anchor="middle")
        else:
            self.text(x + w / 2, y + 18.5, name, size=12, color=tcolor, weight="700", anchor="middle")

        cy = y + hdr_h + 15
        for f in fields:
            self.text(x + 8, cy, f, size=10, color=PALETTE["text"], mono=True)
            cy += 15
        sep_y = y + hdr_h + f_h
        self.elements.append(f'<line x1="{x}" y1="{sep_y}" x2="{x + w}" y2="{sep_y}" stroke="{stroke}" stroke-width="1"/>')
        cy = sep_y + 15
        for m in methods:
            self.text(x + 8, cy, m, size=10, color=PALETTE["text"], mono=True)
            cy += 15
        return total_h

    def er_table(
        self,
        x: float,
        y: float,
        w: float,
        table_name: str,
        columns: list[tuple[str, str, str]],
        tone: str = "teal",
    ) -> float:
        """Render an ER table. Each column is (key_tag, name, type)."""
        fill = PALETTE.get(f"{tone}_fill", PALETTE["teal_fill"])
        stroke = PALETTE.get(f"{tone}_stroke", PALETTE["teal_stroke"])
        tcolor = PALETTE.get(f"{tone}_text", PALETTE["teal_text"])
        hdr_h = 26
        body_h = max(24, len(columns) * 18 + 10)
        total_h = hdr_h + body_h
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{total_h}" rx="6" fill="#FFFFFF" '
            f'stroke="{stroke}" stroke-width="1.5" filter="url(#shadow)"/>'
        )
        self.elements.append(
            f'<path d="M {x} {y + 6} Q {x} {y} {x + 6} {y} L {x + w - 6} {y} '
            f'Q {x + w} {y} {x + w} {y + 6} L {x + w} {y + hdr_h} L {x} {y + hdr_h} Z" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
        )
        self.text(x + w / 2, y + 17, table_name, size=11.5, color=tcolor, weight="700", anchor="middle", mono=True)
        cy = y + hdr_h + 16
        for tag, col_name, col_type in columns:
            if tag:
                tag_color = PALETTE["amber_text"] if "PK" in tag else PALETTE["blue_text"]
                self.text(x + 8, cy, tag, size=9, color=tag_color, weight="700", mono=True)
            self.text(x + 36, cy, col_name, size=10, color=PALETTE["text"], weight="600", mono=True)
            self.text(x + w - 8, cy, col_type, size=9.5, color=PALETTE["subtle"], anchor="end", mono=True)
            cy += 18
        return total_h

    def legend(self, items: list[tuple[str, str]], y: float | None = None, x: float = 28) -> None:
        ly = y if y is not None else self.height - 28
        cx = x
        for label, tone in items:
            fill = PALETTE.get(f"{tone}_fill", PALETTE["slate_fill"])
            stroke = PALETTE.get(f"{tone}_stroke", PALETTE["slate_stroke"])
            self.elements.append(
                f'<rect x="{cx}" y="{ly - 9}" width="12" height="12" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
            )
            self.text(cx + 17, ly + 1, label, size=10.5, color=PALETTE["muted"], weight="600")
            cx += 28 + len(label) * 6.4

    def footer(self, note: str) -> None:
        self.text(self.width / 2, self.height - 10, note, size=9.5, color=PALETTE["subtle"], anchor="middle")

    def render(self) -> str:
        defs_xml = "\n    ".join(self.defs)
        body_xml = "\n  ".join(self.elements)
        return (
            f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}" role="img">\n'
            f'  <title>{esc(self.title)}</title>\n'
            f'  <desc>{esc(self.description)}</desc>\n'
            f'  <defs>\n    {defs_xml}\n  </defs>\n'
            f'  <rect x="0" y="0" width="{self.width}" height="{self.height}" fill="{self.bg}"/>\n'
            f'  {body_xml}\n'
            f'</svg>\n'
        )

    def save(self, path: str | Path) -> Path:
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        svg = self.render()
        # Verify well-formed XML before saving
        ET.fromstring(svg)
        out.write_text(svg, encoding="utf-8")
        return out


def rounded_points_arrow_offset(x1: float, y1: float, x2: float, y2: float, pad: float = 0.0) -> tuple[float, float, float, float]:
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy) or 1.0
    ux, uy = dx / dist, dy / dist
    return x1 + ux * pad, y1 + uy * pad, x2 - ux * pad, y2 - uy * pad

"""Deterministic SVG chart: kWh/year per road type for 1 km."""
from .core import compare


def chart_svg():
    rows = compare(1000)
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="400" viewBox="0 0 760 400">',
        '<rect width="760" height="400" fill="#171106"/>',
        '<text x="36" y="44" fill="#fff8ec" font-family="sans-serif" font-size="24" '
        'font-weight="bold">ARA 1086 — kWh/year per km by road type</text>',
    ]
    top = max(r["kwh_year"] for r in rows)
    for i, r in enumerate(rows):
        y = 84 + i * 74
        w = r["kwh_year"] / top * 400
        parts.append(f'<text x="36" y="{y + 22}" fill="#f0dfba" font-family="sans-serif" '
                     f'font-size="17">{r["road_type"]} ({r["led_watts"]} W)</text>')
        parts.append(f'<rect x="250" y="{y}" width="400" height="30" rx="15" fill="#ffffff" opacity="0.12"/>')
        parts.append(f'<rect x="250" y="{y}" width="{w:.1f}" height="30" rx="15" fill="#ffb340"/>')
        parts.append(f'<text x="662" y="{y + 22}" fill="#fff8ec" font-family="sans-serif" '
                     f'font-size="16" font-weight="bold">{r["kwh_year"]:.0f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"

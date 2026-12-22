from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "diagrams"
OUTPUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "panel": "#142334",
        "text": "#F0F6FC",
        "muted": "#9CAFC2",
        "accent": "#58B8F5",
        "grid": "#243648",
        "land": "#38546D",
    },
    "light": {
        "bg": "#F6F8FA",
        "panel": "#E3EDF6",
        "text": "#172534",
        "muted": "#52677A",
        "accent": "#0969DA",
        "grid": "#CDDCE8",
        "land": "#91ADC5",
    },
}

LANGUAGES = {
    "en": {
        "label": "GLOBAL EXPERIENCE",
        "title": "International professional experience",
        "subtitle": "Knowledge beyond borders. Collaboration across cultures.",
        "network": "PROFESSIONAL NETWORK",
        "origin": "ORIGIN",
        "collaboration": "COLLABORATION",
        "countries": [
            "Venezuela", "United States", "Guatemala",
            "Costa Rica", "Colombia", "Peru",
        ],
        "footer": "KNOWLEDGE · BALANCE · EVOLUTION",
    },
    "es": {
        "label": "EXPERIENCIA GLOBAL",
        "title": "Experiencia profesional internacional",
        "subtitle": "Conocimiento sin fronteras. Colaboración entre culturas.",
        "network": "RED PROFESIONAL",
        "origin": "ORIGEN",
        "collaboration": "COLABORACIÓN",
        "countries": [
            "Venezuela", "Estados Unidos", "Guatemala",
            "Costa Rica", "Colombia", "Perú",
        ],
        "footer": "CONOCIMIENTO · EQUILIBRIO · EVOLUCIÓN",
    },
}

# Schematic geographic illustration, not a precise map.
LAND = [
    "M90 126 L112 112 165 115 192 129 236 117 "
    "269 134 280 159 253 183 232 192 211 216 "
    "196 217 181 198 163 192 153 170 120 162 Z",

    "M174 193 L193 212 213 219 220 232 242 244 "
    "238 254 218 247 205 232 192 228 183 214 Z",

    "M243 239 L271 227 310 237 332 256 356 265 "
    "346 291 321 319 307 354 286 390 274 374 "
    "267 339 250 308 238 275 Z",
]

POINTS = [
    (216, 163),
    (200, 222),
    (225, 242),
    (254, 260),
    (266, 300),
]

ORIGIN = (286, 248)


def generate(lang, theme):
    t = THEMES[theme]
    l = LANGUAGES[lang]

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="800" height="440" viewBox="0 0 800 440" '
        'font-family="Arial, Helvetica, sans-serif" role="img">',
        f'<title>{escape(l["title"])}</title>',
        f'<desc>{escape(", ".join(l["countries"]))}</desc>',
        f'<rect width="800" height="440" rx="12" fill="{t["bg"]}"/>',
    ]

    def text(x, y, value, size=12, color="text",
             weight="normal", anchor="start", spacing=0):
        parts.append(
            f'<text x="{x}" y="{y}" '
            f'fill="{t[color]}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" '
            f'letter-spacing="{spacing}">'
            f'{escape(value)}</text>'
        )

    for x in range(0, 800, 40):
        parts.append(
            f'<path d="M{x} 0 V440" '
            f'stroke="{t["grid"]}" stroke-width=".6"/>'
        )

    for y in range(0, 440, 40):
        parts.append(
            f'<path d="M0 {y} H800" '
            f'stroke="{t["grid"]}" stroke-width=".6"/>'
        )

    text(32, 38, "YJR / " + l["label"], 11, "accent", spacing=2)
    text(32, 72, l["title"], 25, weight="bold")
    text(32, 96, l["subtitle"], 12, "muted")

    for shape in LAND:
        parts.append(
            f'<path d="{shape}" fill="{t["panel"]}" '
            f'stroke="{t["land"]}" stroke-width="1.5"/>'
        )

    ox, oy = ORIGIN

    for x, y in POINTS:
        cx = (ox + x) / 2 + 25
        cy = (oy + y) / 2 - 30

        parts.append(
            f'<path d="M{ox} {oy} Q{cx} {cy} {x} {y}" '
            f'fill="none" stroke="{t["accent"]}" '
            'stroke-width="1.5" stroke-dasharray="4 4" '
            'opacity=".8"/>'
        )

        parts.append(
            f'<circle cx="{x}" cy="{y}" r="8" '
            f'fill="{t["accent"]}" opacity=".16"/>'
        )

        parts.append(
            f'<circle cx="{x}" cy="{y}" r="4" '
            f'fill="{t["accent"]}"/>'
        )

    parts.extend([
        f'<circle cx="{ox}" cy="{oy}" r="14" '
        f'fill="{t["accent"]}" opacity=".18"/>',

        f'<circle cx="{ox}" cy="{oy}" r="8" '
        f'fill="none" stroke="{t["accent"]}"/>',

        f'<circle cx="{ox}" cy="{oy}" r="4" '
        f'fill="{t["text"]}"/>',

        f'<path d="M286 248 L329 220 H372" '
        f'stroke="{t["accent"]}" fill="none"/>',
    ])

    text(335, 211, "VENEZUELA", 10)

    parts.append(
        f'<rect x="416" y="121" width="352" height="264" '
        f'rx="9" fill="{t["panel"]}" stroke="{t["grid"]}"/>'
    )

    text(438, 149, l["network"], 11, "accent", spacing=2)

    for index, country in enumerate(l["countries"]):
        y = 178 + index * 32
        color = t["text"] if index == 0 else t["accent"]

        parts.append(
            f'<circle cx="444" cy="{y}" r="4" fill="{color}"/>'
        )

        text(459, y + 4, country, 14)

        status = l["origin"] if index == 0 else l["collaboration"]

        text(747, y + 4, status, 10, "muted", anchor="end")

    parts.append(
        f'<path d="M32 405 H768" stroke="{t["grid"]}"/>'
    )

    text(32, 425, l["footer"], 10, "muted", spacing=1)
    text(768, 425, "Y. J. RIVAS", 10, "muted", anchor="end")

    parts.append("</svg>")

    content = "\n".join(parts)
    ET.fromstring(content)

    path = OUTPUT / f"international-{lang}-{theme}.svg"
    path.write_text(content, encoding="utf-8")

    print(f"PASS: {path.name}")


for lang in LANGUAGES:
    for theme in THEMES:
        generate(lang, theme)

print("SUCCESS: Four international diagrams generated.")

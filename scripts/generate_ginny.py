from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import base64
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "projects" / "ginny"
ORIGINAL = OUTPUT / "ginny-optimized.webp"

if not ORIGINAL.is_file():
    raise SystemExit("ERROR: Original image not found.")

data = ORIGINAL.read_bytes()

with Image.open(ORIGINAL) as image:
    image.load()
    if image.format != "WEBP":
        raise SystemExit("ERROR: Invalid WebP.")
    width, height = image.size

encoded = base64.b64encode(data).decode("ascii")

print(f"PASS: Original image {width} x {height}")
print(f"Image size: {len(data) / 1024:.2f} KB")

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "panel": "#142334",
        "text": "#F0F6FC",
        "muted": "#9CAFC2",
        "accent": "#20D9DF",
        "border": "#24434D",
        "grid": "#183038",
    },
    "light": {
        "bg": "#F6F8FA",
        "panel": "#EAF4F5",
        "text": "#172534",
        "muted": "#52677A",
        "accent": "#087F8C",
        "border": "#A8C9CE",
        "grid": "#CDDCE8",
    },
}

LANGUAGES = {
    "en": {
        "label": "EXPERIMENTAL INITIATIVE",
        "subtitle": "Research / AI / Innovation",
        "description": [
            "Exploring the intersection of",
            "human creativity and machine",
            "intelligence.",
        ],
        "research": "RESEARCH AREAS",
        "areas": [
            "Local AI and language models",
            "Intelligent agents and automation",
            "Privacy-conscious AI applications",
        ],
        "status": "CONCEPT STAGE",
        "footer": "KNOWLEDGE WITHOUT BOUNDARIES",
    },
    "es": {
        "label": "INICIATIVA EXPERIMENTAL",
        "subtitle": "Investigación / IA / Innovación",
        "description": [
            "Explorando la intersección entre",
            "la creatividad humana y la",
            "inteligencia artificial.",
        ],
        "research": "ÁREAS DE INVESTIGACIÓN",
        "areas": [
            "IA local y modelos de lenguaje",
            "Agentes inteligentes y automatización",
            "Aplicaciones de IA orientadas a la privacidad",
        ],
        "status": "FASE CONCEPTUAL",
        "footer": "CONOCIMIENTO SIN FRONTERAS",
    },
}


def generate(lang, theme):
    t = THEMES[theme]
    l = LANGUAGES[lang]

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'xmlns:xlink="http://www.w3.org/1999/xlink" '
        'width="800" height="440" viewBox="0 0 800 440" '
        'font-family="Arial, Helvetica, sans-serif" role="img">',

        '<title>Ginny - Research and Innovation</title>',

        f'<rect x="1" y="1" width="798" height="438" '
        f'rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>',
    ]

    def text(x, y, value, size=12, color="text",
             weight="normal", anchor="start", spacing=0):
        parts.append(
            f'<text x="{x}" y="{y}" '
            f'font-size="{size}" fill="{t[color]}" '
            f'font-weight="{weight}" '
            f'text-anchor="{anchor}" '
            f'letter-spacing="{spacing}">'
            f'{escape(value)}</text>'
        )

    # Technical background grid
    for x in range(20, 800, 40):
        parts.append(
            f'<path d="M{x} 12 V428" '
            f'stroke="{t["grid"]}" opacity=".45" '
            'stroke-width=".5"/>'
        )

    for y in range(20, 440, 40):
        parts.append(
            f'<path d="M12 {y} H788" '
            f'stroke="{t["grid"]}" opacity=".45" '
            'stroke-width=".5"/>'
        )

    text(
        24, 30,
        "YJR LABS / " + l["label"],
        11, "accent", spacing=1.5
    )

    # Permanent white portrait background
    parts.append(
        '<rect x="24" y="52" width="310" height="326" '
        'rx="10" fill="#FFFFFF"/>'
    )

    parts.append(
        '<defs><clipPath id="portrait-clip">'
        '<rect x="24" y="52" width="310" height="326" rx="10"/>'
        '</clipPath></defs>'
    )

    # Original image, preserving aspect ratio
    parts.append(
        '<image x="32" y="60" width="294" height="310" '
        'preserveAspectRatio="xMidYMax meet" '
        'clip-path="url(#portrait-clip)" '
        f'xlink:href="data:image/webp;base64,{encoded}"/>'
    )

    parts.append(
        f'<rect x="24" y="52" width="310" height="326" '
        f'rx="10" fill="none" stroke="{t["border"]}"/>'
    )

    # Information panel
    parts.append(
        f'<rect x="354" y="52" width="422" height="326" '
        f'rx="10" fill="{t["panel"]}" '
        f'stroke="{t["border"]}"/>'
    )

    text(374, 98, "GINNY", 34, "text", "bold", spacing=6)
    text(374, 124, l["subtitle"], 14, "accent")

    for index, line in enumerate(l["description"]):
        text(374, 154 + index * 18, line, 13, "muted")

    parts.append(
        f'<path d="M374 210 H756" '
        f'stroke="{t["border"]}"/>'
    )

    text(374, 232, l["research"], 10, "accent", spacing=1.3)

    for index, area in enumerate(l["areas"]):
        y = 255 + index * 21

        parts.append(
            f'<circle cx="378" cy="{y - 4}" '
            f'r="2.5" fill="{t["accent"]}"/>'
        )

        text(390, y, area, 12)

    text(374, 331, "OLLAMA / LLMs / AI AGENTS", 11, "accent")
    text(374, 356, l["status"], 10, "muted", spacing=1)

    parts.append(
        f'<path d="M24 400 H776" '
        f'stroke="{t["border"]}"/>'
    )

    text(24, 422, l["footer"], 10, "muted", spacing=1)
    text(776, 422, "Y. J. RIVAS", 10, "accent", anchor="end")

    parts.append("</svg>")

    content = "\n".join(parts)

    ET.fromstring(content)

    path = OUTPUT / f"ginny-{lang}-{theme}.svg"
    path.write_text(content, encoding="utf-8")

    print(f"PASS: {path.name} ({path.stat().st_size / 1024:.2f} KB)")


for lang in LANGUAGES:
    for theme in THEMES:
        generate(lang, theme)

print("SUCCESS: Four Ginny presentations generated.")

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
        "line": "#243648",
    },
    "light": {
        "bg": "#F6F8FA",
        "panel": "#E3EDF6",
        "text": "#172534",
        "muted": "#52677A",
        "accent": "#0969DA",
        "line": "#CDDCE8",
    },
}

LANGUAGES = {
    "en": {
        "label": "PROFESSIONAL EVOLUTION",
        "title": "A journey beyond code",
        "footer": "KNOWLEDGE / BALANCE / EVOLUTION",
        "stages": [
            (
                "Hospitality & Tourism",
                "Waiter · Bartender · Hospitality · Tourism",
            ),
            (
                "Management & Business Operations",
                "Quality · Food services · Concessions · Projects",
            ),
            (
                "Writing & Professional Reinvention",
                "Ghostwriting · Digital content · Self-directed learning",
            ),
            (
                "Quality Engineering & DevOps",
                "Software · Automation · Infrastructure · Security",
            ),
            (
                "Computer Science & Education",
                "Computer Science · Engineering · University teaching",
            ),
        ],
    },
    "es": {
        "label": "EVOLUCIÓN PROFESIONAL",
        "title": "Una trayectoria más allá del código",
        "footer": "CONOCIMIENTO / EQUILIBRIO / EVOLUCIÓN",
        "stages": [
            (
                "Hotelería y Turismo",
                "Mesero · Bartender · Hotelería · Turismo",
            ),
            (
                "Gestión y Operaciones Empresariales",
                "Calidad · Gastronomía · Concesionarios · Proyectos",
            ),
            (
                "Escritura y Reinvención Profesional",
                "Escritura fantasma · Contenido digital · Autoaprendizaje",
            ),
            (
                "Ingeniería de Calidad y DevOps",
                "Software · Automatización · Infraestructura · Seguridad",
            ),
            (
                "Ciencias de la Computación y Educación",
                "Computación · Ingeniería · Docencia universitaria",
            ),
        ],
    },
}


def generate(lang, theme):
    c = THEMES[theme]
    t = LANGUAGES[lang]
    rows = []

    for i, (title, description) in enumerate(t["stages"]):
        y = 120 + i * 72

        rows.append(f"""
        <circle cx="60" cy="{y}" r="17"
            fill="{c['panel']}" stroke="{c['accent']}"/>

        <text x="60" y="{y + 4}" font-size="11"
            text-anchor="middle" fill="{c['accent']}">
            {i + 1:02d}
        </text>

        <text x="98" y="{y - 3}" font-size="19"
            font-weight="bold" fill="{c['text']}">
            {escape(title)}
        </text>

        <text x="98" y="{y + 20}" font-size="14"
            fill="{c['muted']}">
            {escape(description)}
        </text>
        """)

        if i < 4:
            rows.append(f"""
            <line x1="98" y1="{y + 38}"
                x2="765" y2="{y + 38}"
                stroke="{c['line']}"/>
            """)

    return f"""<svg xmlns="http://www.w3.org/2000/svg"
        width="800" height="480" viewBox="0 0 800 480">

        <title>{escape(t['title'])}</title>
        <desc>{escape(t['label'])}</desc>

        <rect width="800" height="480" rx="12"
            fill="{c['bg']}"/>

        <g font-family="Arial, Helvetica, sans-serif">

            <text x="35" y="35" font-size="11"
                letter-spacing="3" fill="{c['accent']}">
                YJR / {escape(t['label'])}
            </text>

            <text x="35" y="72" font-size="28"
                font-weight="bold" fill="{c['text']}">
                {escape(t['title'])}
            </text>

            <line x1="60" y1="120" x2="60" y2="408"
                stroke="{c['accent']}" stroke-width="1.5"/>

            {''.join(rows)}

            <text x="400" y="460" font-size="11"
                text-anchor="middle" letter-spacing="3"
                fill="{c['muted']}">
                {escape(t['footer'])}
            </text>
        </g>
    </svg>
    """


def main():
    generated = []

    for lang in LANGUAGES:
        for theme in THEMES:
            path = OUTPUT / f"career-{lang}-{theme}.svg"
            svg = generate(lang, theme)

            ET.fromstring(svg)
            path.write_text(svg, encoding="utf-8")
            ET.parse(path)

            generated.append(path)
            print(f"PASS: {path.relative_to(ROOT)}")

    if len(generated) != 4:
        raise RuntimeError("Expected exactly four SVG files")

    print("SUCCESS: 4 career diagrams generated and validated.")


if __name__ == "__main__":
    main()

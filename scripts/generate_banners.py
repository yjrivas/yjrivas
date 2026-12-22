from pathlib import Path
import base64
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "banners"

OUTPUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "panel": "#142334",
        "text": "#F0F6FC",
        "muted": "#9CAFC2",
        "accent": "#58B8F5",
        "grid": "#243648",
    },
    "light": {
        "bg": "#F6F8FA",
        "panel": "#E3EDF6",
        "text": "#172534",
        "muted": "#52677A",
        "accent": "#0969DA",
        "grid": "#CDDCE8",
    },
}

LANGUAGES = {
    "en": {
        "identity": "PERSONAL IDENTITY",
        "subtitle": "ENGINEERING / KNOWLEDGE / STRATEGY",
        "slogan": "Knowledge without boundaries.",
        "footer": "KNOWLEDGE / BALANCE / EVOLUTION",
    },
    "es": {
        "identity": "IDENTIDAD PERSONAL",
        "subtitle": "INGENIERÍA / CONOCIMIENTO / ESTRATEGIA",
        "slogan": "Conocimiento sin fronteras.",
        "footer": "CONOCIMIENTO / EQUILIBRIO / EVOLUCIÓN",
    },
}

def generate_banner(lang, theme):
    c = THEMES[theme]
    t = LANGUAGES[lang]

    logo_color = "white" if theme == "dark" else "black"

    logo_path = (
        ROOT / "assets" / "branding" / "production"
        / f"monogram-{logo_color}.png"
    )

    logo_data = base64.b64encode(
        logo_path.read_bytes()
    ).decode("ascii")

    return f"""<svg xmlns="http://www.w3.org/2000/svg"
        width="1200" height="320"
        viewBox="0 0 1200 320">

        <title>Yorvis Rivas</title>
        <desc>{t['slogan']}</desc>

        <defs>
            <linearGradient id="bg">
                <stop offset="0%" stop-color="{c['bg']}"/>
                <stop offset="100%" stop-color="{c['panel']}"/>
            </linearGradient>

            <pattern id="grid" width="32" height="32"
                patternUnits="userSpaceOnUse">
                <path d="M32 0H0V32" fill="none"
                    stroke="{c['grid']}" stroke-width="0.6"/>
            </pattern>
        </defs>

        <rect width="1200" height="320" rx="12"
            fill="url(#bg)"/>

        <rect width="1200" height="320" rx="12"
            fill="url(#grid)" opacity="0.5"/>

        <g fill="none" stroke="{c['accent']}"
            stroke-width="1.2" opacity="0.3">
            <path d="M850 0L750 100V220L850 320"/>
            <path d="M900 0L800 100V220L900 320"/>
            <path d="M950 0L850 100V220L950 320"/>
            <path d="M1000 0L900 100V220L1000 320"/>
            <path d="M1050 0L950 100V220L1050 320"/>
        </g>

        <path d="M25 70V25H150 M1050 295H1175V250"
            fill="none" stroke="{c['accent']}"
            stroke-width="2"/>

        <g font-family="Arial, Helvetica, sans-serif">

            <text x="60" y="65" font-size="14"
                letter-spacing="4" fill="{c['muted']}">
                YJR / {t['identity']}
            </text>

            <text x="56" y="142" font-size="65"
                font-weight="700" letter-spacing="5"
                fill="{c['text']}">YORVIS RIVAS</text>

            <text x="60" y="181" font-size="16"
                letter-spacing="2" fill="{c['accent']}">
                {t['subtitle']}
            </text>

            <line x1="60" y1="202" x2="700" y2="202"
                stroke="{c['accent']}"/>

            <text x="60" y="242" font-size="27"
                fill="{c['text']}">{t['slogan']}</text>

            <text x="60" y="285" font-size="12"
                letter-spacing="3" fill="{c['muted']}">
                {t['footer']}
            </text>

            <image
                x="880" y="40"
                width="240" height="240"
                preserveAspectRatio="xMidYMid meet"
                xmlns:xlink="http://www.w3.org/1999/xlink"
                xlink:href="data:image/png;base64,{logo_data}"
            />
        </g>
    </svg>
    """

def main():
    generated = []

    for lang in LANGUAGES:
        for theme in THEMES:
            path = OUTPUT / f"header-{lang}-{theme}.svg"

            svg = generate_banner(lang, theme)

            ET.fromstring(svg)

            path.write_text(svg, encoding="utf-8")

            ET.parse(path)

            generated.append(path)

            print(
                f"PASS: {path.relative_to(ROOT)} "
                f"({path.stat().st_size} bytes)"
            )

    if len(generated) != 4:
        raise RuntimeError("Expected exactly four banners")

    print("\nSUCCESS: 4 SVG banners generated and validated.")

if __name__ == "__main__":
    main()

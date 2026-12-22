from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "projects" / "labs"
OUTPUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "panel": "#142334",
        "text": "#F0F6FC",
        "muted": "#9CAFC2",
        "accent": "#58B8F5",
        "border": "#38546D",
        "grid": "#243648",
    },
    "light": {
        "bg": "#F6F8FA",
        "panel": "#E3EDF6",
        "text": "#172534",
        "muted": "#52677A",
        "accent": "#0969DA",
        "border": "#91ADC5",
        "grid": "#CDDCE8",
    },
}

LABS = [
    {
        "id": "computer-science",
        "number": "01",
        "symbol": "01",
        "en": (
            "Computer Science",
            "Algorithms and data structures",
            "Interactive learning and experimentation",
            "Java / Python / TypeScript",
        ),
        "es": (
            "Ciencias de la Computacion",
            "Algoritmos y estructuras de datos",
            "Aprendizaje interactivo y experimentacion",
            "Java / Python / TypeScript",
        ),
    },
    {
        "id": "software-engineering",
        "number": "02",
        "symbol": "</>",
        "en": (
            "Software Engineering",
            "Digital products and web development",
            "Applications and reusable components",
            "React / Next.js / Django",
        ),
        "es": (
            "Ingenieria de Software",
            "Productos digitales y desarrollo web",
            "Aplicaciones y componentes reutilizables",
            "React / Next.js / Django",
        ),
    },
    {
        "id": "quality-engineering",
        "number": "03",
        "symbol": "QA",
        "en": (
            "Quality Engineering",
            "Automation and software reliability",
            "API, functional and end-to-end testing",
            "Playwright / Postman / Pytest",
        ),
        "es": (
            "Ingenieria de Calidad",
            "Automatizacion y fiabilidad del software",
            "Pruebas API, funcionales y end-to-end",
            "Playwright / Postman / Pytest",
        ),
    },
    {
        "id": "devsecops",
        "number": "04",
        "symbol": ">_",
        "en": (
            "DevSecOps",
            "Infrastructure and secure delivery",
            "Security, automation and CI/CD",
            "Docker / AWS / GitHub Actions",
        ),
        "es": (
            "DevSecOps",
            "Infraestructura y entrega segura",
            "Seguridad, automatizacion y CI/CD",
            "Docker / AWS / GitHub Actions",
        ),
    },
    {
        "id": "education",
        "number": "05",
        "symbol": "ED",
        "en": (
            "Education & Knowledge",
            "Research and continuous learning",
            "Academic projects and educational tools",
            "Education / Research / Teaching",
        ),
        "es": (
            "Educacion y Conocimiento",
            "Investigacion y aprendizaje continuo",
            "Proyectos y herramientas educativas",
            "Educacion / Investigacion / Docencia",
        ),
    },
    {
        "id": "ai-innovation",
        "number": "06",
        "symbol": "AI",
        "en": (
            "AI & Innovation",
            "Local AI and intelligent agents",
            "Research and creative experimentation",
            "Ollama / LLMs / Ginny",
        ),
        "es": (
            "IA e Innovacion",
            "IA local y agentes inteligentes",
            "Investigacion y experimentacion creativa",
            "Ollama / LLMs / Ginny",
        ),
    },
]

ACCENTS = {
    "Computacion": "Computación",
    "experimentacion": "experimentación",
    "Ingenieria": "Ingeniería",
    "Automatizacion": "Automatización",
    "automatizacion": "automatización",
    "Educacion": "Educación",
    "Investigacion": "Investigación",
    "Innovacion": "Innovación",
}


def localize(value, lang):
    if lang == "es":
        for old, new in ACCENTS.items():
            value = value.replace(old, new)
    return value


def generate(lab, lang, theme):
    t = THEMES[theme]

    title, desc1, desc2, stack = [
        localize(value, lang)
        for value in lab[lang]
    ]

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="400" height="220" viewBox="0 0 400 220" '
        'font-family="Arial, Helvetica, sans-serif" role="img">',

        f'<title>{escape(title)}</title>',
        f'<desc>{escape(desc1 + ". " + desc2)}</desc>',

        f'<rect x="1" y="1" width="398" height="218" '
        f'rx="12" fill="{t["bg"]}" '
        f'stroke="{t["border"]}"/>',
    ]

    def text(x, y, value, size=12, color="text",
             weight="normal", anchor="start", spacing=0):
        parts.append(
            f'<text x="{x}" y="{y}" '
            f'fill="{t[color]}" font-size="{size}" '
            f'font-weight="{weight}" '
            f'text-anchor="{anchor}" '
            f'letter-spacing="{spacing}">'
            f'{escape(value)}</text>'
        )

    for x in range(20, 400, 40):
        parts.append(
            f'<path d="M{x} 12 V208" '
            f'stroke="{t["grid"]}" '
            'stroke-width=".5" opacity=".5"/>'
        )

    for y in range(20, 220, 40):
        parts.append(
            f'<path d="M12 {y} H388" '
            f'stroke="{t["grid"]}" '
            'stroke-width=".5" opacity=".5"/>'
        )

    parts.append(
        f'<rect x="20" y="20" width="48" height="48" '
        f'rx="9" fill="{t["panel"]}" '
        f'stroke="{t["border"]}"/>'
    )

    text(
        44, 50, lab["symbol"],
        17, "accent", "bold", "middle"
    )

    text(
        380, 31, "YJR LABS / " + lab["number"],
        10, "accent", anchor="end", spacing=1
    )

    text(
        380, 49,
        "PORTFOLIO ROADMAP" if lang == "en"
        else "PORTAFOLIO PREVISTO",
        9, "muted", anchor="end"
    )

    text(20, 99, title, 21, weight="bold")
    text(20, 125, desc1, 12, "muted")
    text(20, 144, desc2, 12, "muted")

    parts.append(
        f'<path d="M20 166 H380" '
        f'stroke="{t["border"]}" stroke-width=".8"/>'
    )

    text(20, 190, stack, 11, "accent")

    parts.append("</svg>")

    content = "\n".join(parts)

    ET.fromstring(content)

    path = OUTPUT / f'{lab["id"]}-{lang}-{theme}.svg'
    path.write_text(content, encoding="utf-8")

    print(f"PASS: {path.name}")


for lab in LABS:
    for lang in ("en", "es"):
        for theme in THEMES:
            generate(lab, lang, theme)

print("SUCCESS: 24 YJR Labs cards generated.")

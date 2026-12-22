from pathlib import Path
from base64 import b64encode
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "assets" / "icons"
TILES = ICONS / "tiles"

TILES.mkdir(parents=True, exist_ok=True)

GROUPS = [
    {
        "en": "Programming languages",
        "es": "Lenguajes de programación",
        "icons": ["python", "javascript", "typescript", "java"],
        "text": "Python · JavaScript · TypeScript · Java · SQL",
    },
    {
        "en": "Application development",
        "es": "Desarrollo de aplicaciones",
        "icons": ["django", "djangorest", "react", "nextjs"],
        "text": "Django · Django REST Framework · React · Next.js",
    },
    {
        "en": "Quality Engineering",
        "es": "Ingeniería de Calidad",
        "icons": ["playwright", "postman", "pytest", "vitest"],
        "text": "Playwright · Postman · Newman · Pytest · Vitest",
    },
    {
        "en": "DevOps & Infrastructure",
        "es": "DevOps e Infraestructura",
        "icons": [
            "docker", "githubactions", "aws",
            "linux", "nginx", "git"
        ],
        "text": "Docker · GitHub Actions · AWS · Linux · Nginx · Git",
    },
    {
        "en": "Data & Observability",
        "es": "Datos y Observabilidad",
        "icons": ["postgresql", "pandas", "sentry"],
        "text": "PostgreSQL · Pandas · Sentry",
    },
    {
        "en": "Mobile QA",
        "es": "QA Móvil",
        "icons": ["android"],
        "text": "Android · ADB",
    },
]

EXPLORING = [
    "kubernetes", "terraform", "wagtail", "ollama"
]

NAMES = {
    "python": "Python",
    "javascript": "JavaScript",
    "typescript": "TypeScript",
    "java": "Java",
    "django": "Django",
    "djangorest": "Django REST Framework",
    "react": "React",
    "nextjs": "Next.js",
    "playwright": "Playwright",
    "postman": "Postman",
    "pytest": "Pytest",
    "vitest": "Vitest",
    "docker": "Docker",
    "githubactions": "GitHub Actions",
    "aws": "AWS",
    "linux": "Linux",
    "nginx": "Nginx",
    "git": "Git",
    "postgresql": "PostgreSQL",
    "pandas": "Pandas",
    "sentry": "Sentry",
    "android": "Android",
    "kubernetes": "Kubernetes",
    "terraform": "Terraform",
    "wagtail": "Wagtail",
    "ollama": "Ollama",
}

required = {
    icon
    for group in GROUPS
    for icon in group["icons"]
} | set(EXPLORING)

missing = [
    name for name in sorted(required)
    if not (ICONS / f"{name}.svg").is_file()
]

if missing:
    raise SystemExit(f"ERROR: Missing icons: {missing}")

if len(required) != 26:
    raise SystemExit("ERROR: Expected 26 technology icons")


def generate_tile(name):
    source = ICONS / f"{name}.svg"
    root = ET.parse(source).getroot()

    namespace = "{http://www.w3.org/2000/svg}"

    root.set("x", "9")
    root.set("y", "9")
    root.set("width", "46")
    root.set("height", "46")

    tile = ET.Element(
        namespace + "svg",
        {
            "width": "64",
            "height": "64",
            "viewBox": "0 0 64 64",
        }
    )

    title = ET.SubElement(tile, namespace + "title")
    title.text = NAMES[name]

    ET.SubElement(
        tile,
        namespace + "rect",
        {
            "x": "1",
            "y": "1",
            "width": "62",
            "height": "62",
            "rx": "10",
            "fill": "#F6F8FA",
            "stroke": "#CDDCE8",
        }
    )

    tile.append(root)

    ET.register_namespace("", "http://www.w3.org/2000/svg")

    path = TILES / f"{name}.svg"

    ET.ElementTree(tile).write(
        path,
        encoding="utf-8",
        xml_declaration=True
    )

    ET.parse(path)

    print(f"PASS: Tile {name}")


for name in sorted(required):
    generate_tile(name)


def icon_row(names):
    return " ".join(
        f'<img src="./assets/icons/tiles/{name}.svg" '
        f'alt="{NAMES[name]}" '
        f'title="{NAMES[name]}" '
        f'width="38" height="38">'
        for name in names
    )


def build_section(lang):
    en = lang == "en"

    heading = (
        "## Technology ecosystem"
        if en else
        "## Ecosistema tecnológico"
    )

    lines = [
        heading,
        "",
        (
            "| Domain | Icons | Technologies |"
            if en else
            "| Área | Iconos | Tecnologías |"
        ),
        "| :--- | :--- | :--- |",
    ]

    for group in GROUPS:
        icons = icon_row(group["icons"])

        icons = icons.replace(
            'width="38" height="38"',
            'width="46" height="46"'
        )

        lines.append(
            f'| **{group[lang]}** | {icons} | {group["text"]} |'
        )

    security = (
        "Security & DevSecOps"
        if en else
        "Seguridad y DevSecOps"
    )

    lines.append(
        f"| **{security}** | — | Gitleaks · Zizmor |"
    )

    exploring_icons = icon_row(EXPLORING).replace(
        'width="38" height="38"',
        'width="46" height="46"'
    )

    lines.extend([
        "",
        "### Currently exploring" if en
        else "### Actualmente explorando",
        "",
        exploring_icons,
        "",
        "**Kubernetes · Terraform · Wagtail · Ollama**",
        "",
        (
            "Currently exploring local AI through Ollama, "
            "with an interest in large language models, "
            "privacy-conscious AI applications, "
            "and intelligent agents."
        ) if en else (
            "Actualmente exploro la inteligencia artificial "
            "local mediante Ollama, con interés en los modelos "
            "de lenguaje, las aplicaciones de IA orientadas "
            "a la privacidad y los agentes inteligentes."
        ),
        "",
        "",
    ])

    return "\n".join(lines)



FILES = {
    "README.md": (
        "en",
        "## Technology ecosystem",
        "## International professional experience",
    ),
    "README.es.md": (
        "es",
        "## Ecosistema tecnológico",
        "## Experiencia profesional internacional",
    ),
}

updates = {}

for filename, (lang, start_marker, end_marker) in FILES.items():
    path = ROOT / filename
    text = path.read_text(encoding="utf-8")

    if start_marker not in text or end_marker not in text:
        raise SystemExit(
            f"ERROR: Section boundaries not found in {filename}"
        )

    start = text.index(start_marker)
    end = text.index(end_marker, start)

    updates[path] = (
        text[:start]
        + build_section(lang)
        + text[end:]
    )

for path, text in updates.items():
    path.write_text(text, encoding="utf-8")
    print(f"PASS: {path.name} updated")

print("SUCCESS: 26 icon tiles and both README files updated.")

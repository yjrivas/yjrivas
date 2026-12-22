from pathlib import Path
from urllib.request import urlopen, Request
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "icons"
OUTPUT.mkdir(parents=True, exist_ok=True)

DEVICON = (
    "https://raw.githubusercontent.com/"
    "devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons"
)

SIMPLEICONS = (
    "https://raw.githubusercontent.com/"
    "simple-icons/simple-icons/781ea2f03e98ed37c848e83d76b443eaa0165213/icons"
)

ICONS = {
    # Programming languages
    "python": f"{DEVICON}/python/python-original.svg",
    "javascript": f"{DEVICON}/javascript/javascript-original.svg",
    "typescript": f"{DEVICON}/typescript/typescript-original.svg",
    "java": f"{DEVICON}/java/java-original.svg",

    # Backend and frontend
    "django": f"{DEVICON}/django/django-plain.svg",
    "djangorest": f"{DEVICON}/djangorest/djangorest-original.svg",
    "react": f"{DEVICON}/react/react-original.svg",
    "nextjs": f"{DEVICON}/nextjs/nextjs-original.svg",

    # Quality Engineering
    "playwright": f"{DEVICON}/playwright/playwright-original.svg",
    "postman": f"{DEVICON}/postman/postman-original.svg",
    "pytest": f"{DEVICON}/pytest/pytest-original.svg",
    "vitest": f"{DEVICON}/vitest/vitest-original.svg",

    # DevOps and infrastructure
    "docker": f"{DEVICON}/docker/docker-original.svg",
    "githubactions": f"{DEVICON}/githubactions/githubactions-original.svg",
    "aws": f"{DEVICON}/amazonwebservices/amazonwebservices-original.svg",
    "linux": f"{DEVICON}/linux/linux-original.svg",
    "nginx": f"{DEVICON}/nginx/nginx-original.svg",
    "git": f"{DEVICON}/git/git-original.svg",

    # Data and observability
    "postgresql": f"{DEVICON}/postgresql/postgresql-original.svg",
    "pandas": f"{DEVICON}/pandas/pandas-original.svg",
    "sentry": f"{DEVICON}/sentry/sentry-original.svg",

    # Mobile QA
    "android": f"{DEVICON}/android/android-original.svg",

    # Currently exploring
    "kubernetes": f"{DEVICON}/kubernetes/kubernetes-original.svg",
    "terraform": f"{DEVICON}/terraform/terraform-original.svg",
    "wagtail": f"{SIMPLEICONS}/wagtail.svg",
    "ollama": f"{SIMPLEICONS}/ollama.svg",
}


def validate_svg(content):
    if len(content) > 500_000:
        raise ValueError("SVG exceeds size limit")

    if b"<!DOCTYPE" in content.upper():
        raise ValueError("Unexpected DOCTYPE")

    root = ET.fromstring(content)

    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("Invalid SVG root")

    for element in root.iter():
        tag = element.tag.split("}")[-1].lower()

        if tag in {"script", "foreignobject"}:
            raise ValueError("Unexpected active content")

        for attr, value in element.attrib.items():
            attr = attr.split("}")[-1].lower()

            if attr.startswith("on"):
                raise ValueError("Unexpected event handler")

            if attr == "href" and not value.startswith("#"):
                raise ValueError("External reference")


def download(item):
    name, url = item
    path = OUTPUT / f"{name}.svg"

    try:
        request = Request(
            url,
            headers={"User-Agent": "YJR-Portfolio"},
        )

        with urlopen(request, timeout=30) as response:
            content = response.read(500_001)

        validate_svg(content)

        path.write_bytes(content)

        return name, True, f"{len(content)} bytes"

    except Exception as exc:
        return name, False, str(exc)


def main():
    results = []

    with ThreadPoolExecutor(max_workers=4) as executor:
        for name, success, detail in executor.map(
            download, ICONS.items()
        ):
            results.append(success)

            status = "PASS" if success else "FAIL"
            print(f"{status}: {name} - {detail}")

    print()
    print(f"Downloaded: {sum(results)}/{len(ICONS)}")

    if not all(results):
        raise SystemExit(1)

    print("SUCCESS: All icons downloaded and validated.")


if __name__ == "__main__":
    main()

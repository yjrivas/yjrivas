from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
import hashlib

ROOT = Path(__file__).resolve().parent.parent
BRANDING = ROOT / "assets" / "branding"
ORIGINALS = BRANDING / "originals"
OUTPUT = BRANDING / "production"

OUTPUT.mkdir(parents=True, exist_ok=True)

source = ORIGINALS / "monogram-original-white.png"

hashes = {
    path: hashlib.sha256(path.read_bytes()).hexdigest()
    for path in ORIGINALS.glob("*.png")
}

with Image.open(source) as original:
    image = original.convert("RGBA")

    if image.size != (1339, 1287):
        raise RuntimeError("Unexpected source dimensions")

    alpha = image.getchannel("A")

    # Remove external signature fragments.
    mask = Image.new("L", image.size, 0)
    draw = ImageDraw.Draw(mask)

    draw.ellipse(
        (23, 58, 1247, 1253),
        fill=255
    )

    clean_alpha = ImageChops.multiply(alpha, mask)

    bbox = clean_alpha.getbbox()

    if bbox is None:
        raise RuntimeError("Empty monogram")

    clean_alpha = clean_alpha.crop(bbox)

    print(f"Clean bounding box: {bbox}")
    print(f"Clean dimensions: {clean_alpha.size}")

    clean_alpha.thumbnail(
        (512, 512),
        Image.Resampling.LANCZOS
    )

    for name, color in (
        ("black", (0, 0, 0)),
        ("white", (255, 255, 255)),
    ):
        logo = Image.new(
            "RGBA",
            clean_alpha.size,
            color + (0,)
        )

        logo.putalpha(clean_alpha)

        canvas = Image.new(
            "RGBA",
            (544, 544),
            (0, 0, 0, 0)
        )

        position = (
            (canvas.width - logo.width) // 2,
            (canvas.height - logo.height) // 2,
        )

        canvas.alpha_composite(logo, position)

        path = OUTPUT / f"monogram-{name}.png"
        canvas.save(path, optimize=True)

        print(
            f"PASS: {path.name} | "
            f"{canvas.width} x {canvas.height} | "
            f"{path.stat().st_size / 1024:.2f} KB"
        )

for path, expected in hashes.items():
    actual = hashlib.sha256(path.read_bytes()).hexdigest()

    if actual != expected:
        raise RuntimeError(
            f"Original modified: {path.name}"
        )

print("PASS: Original images unchanged")
print("SUCCESS: Branding assets prepared")

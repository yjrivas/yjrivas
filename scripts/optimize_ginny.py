from pathlib import Path
from PIL import Image, ImageOps
import hashlib

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "projects" / "ginny"

SOURCE = ASSETS / "ginny-original.png"
OUTPUT = ASSETS / "ginny-optimized.webp"

original_hash = hashlib.sha256(SOURCE.read_bytes()).hexdigest()

with Image.open(SOURCE) as source:
    image = ImageOps.exif_transpose(source).convert("RGBA")

    original_dimensions = image.size

    image.thumbnail(
        (600, 640),
        Image.Resampling.LANCZOS
    )

    background = Image.new(
        "RGBA",
        image.size,
        "#FFFFFF"
    )

    background.alpha_composite(image)

    result = background.convert("RGB")

    result.save(
        OUTPUT,
        format="WEBP",
        quality=90,
        method=6
    )

with Image.open(OUTPUT) as optimized:
    optimized.load()

    assert optimized.format == "WEBP"
    assert optimized.mode == "RGB"

    print(f"Original dimensions: {original_dimensions}")
    print(f"Optimized dimensions: {optimized.size}")
    print("PASS: Opaque RGB image")

original_size = SOURCE.stat().st_size
optimized_size = OUTPUT.stat().st_size

reduction = (1 - optimized_size / original_size) * 100

assert hashlib.sha256(
    SOURCE.read_bytes()
).hexdigest() == original_hash

print(f"Original: {original_size / 1024:.2f} KB")
print(f"Optimized: {optimized_size / 1024:.2f} KB")
print(f"Reduction: {reduction:.2f}%")
print("PASS: Original image unchanged")
print("SUCCESS: Ginny optimized")

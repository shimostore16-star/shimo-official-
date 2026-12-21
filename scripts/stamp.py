from pathlib import Path
from PIL import Image, ImageOps

SIZE = 1080
INPUT_DIR = Path("inputs")
OUTPUT_DIR = Path("outputs")
FRAME_PATH = Path("assets/frame.png")

SUPPORTED_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def build_transparent_frame(raw_frame: Image.Image) -> Image.Image:
    frame = raw_frame.convert("RGBA").resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    px = frame.load()
    for y in range(SIZE):
        for x in range(SIZE):
            r, g, b, a = px[x, y]
            # تفريغ المنطقة البيضاء الداخلية حتى يظهر كامل المنتج
            if r >= 235 and g >= 235 and b >= 235:
                px[x, y] = (r, g, b, 0)
    return frame


def main() -> None:
    if not FRAME_PATH.exists():
        raise FileNotFoundError(f"Frame not found: {FRAME_PATH}")

    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with Image.open(FRAME_PATH) as raw_frame:
        frame = build_transparent_frame(raw_frame)

    files = sorted(
        p for p in INPUT_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS
    )

    if not files:
        print("No input images found in inputs/.")
        return

    for src in files:
        with Image.open(src) as raw_product:
            product = ImageOps.exif_transpose(raw_product).convert("RGBA")
            full_product = ImageOps.fit(
                product,
                (SIZE, SIZE),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.5),
            )

        canvas = Image.new("RGBA", (SIZE, SIZE), (255, 255, 255, 255))
        canvas.alpha_composite(full_product, (0, 0))
        canvas.alpha_composite(frame, (0, 0))

        out_path = OUTPUT_DIR / f"{src.stem}.png"
        canvas.convert("RGB").save(out_path, format="PNG")
        print(f"Stamped: {src.name} -> {out_path}")


if __name__ == "__main__":
    main()

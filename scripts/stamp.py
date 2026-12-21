from pathlib import Path
from PIL import Image, ImageOps

SIZE = 1080
INPUT_DIR = Path("inputs")
OUTPUT_DIR = Path("outputs")
FRAME_PATH = Path("assets/frame.png")

BOX_LEFT = 40
BOX_TOP = 40
BOX_RIGHT = 1040
BOX_BOTTOM = 1040

SUPPORTED_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def make_frame_transparent_center(raw_frame: Image.Image) -> Image.Image:
    frame = raw_frame.convert("RGBA").resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    pixels = frame.load()
    for y in range(SIZE):
        for x in range(SIZE):
            r, g, b, a = pixels[x, y]
            # تفريغ المنطقة البيضاء الداخلية مع الإبقاء على الحواف الداكنة
            if r >= 242 and g >= 242 and b >= 242:
                pixels[x, y] = (r, g, b, 0)
    return frame


def main() -> None:
    if not FRAME_PATH.exists():
        raise FileNotFoundError(f"Frame not found: {FRAME_PATH}")

    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with Image.open(FRAME_PATH) as raw_frame:
        frame = make_frame_transparent_center(raw_frame)

    box_w = BOX_RIGHT - BOX_LEFT
    box_h = BOX_BOTTOM - BOX_TOP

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
            fitted = ImageOps.fit(
                product,
                (box_w, box_h),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.5),
            )

        canvas = Image.new("RGBA", (SIZE, SIZE), (255, 255, 255, 255))
        canvas.alpha_composite(fitted, (BOX_LEFT, BOX_TOP))
        canvas.alpha_composite(frame, (0, 0))

        out_path = OUTPUT_DIR / f"{src.stem}.png"
        canvas.convert("RGB").save(out_path, format="PNG")
        print(f"Stamped: {src.name} -> {out_path}")


if __name__ == "__main__":
    main()

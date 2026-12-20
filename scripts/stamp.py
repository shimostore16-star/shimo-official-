from pathlib import Path
from PIL import Image, ImageOps

SIZE = 1080
INPUT_DIR = Path("inputs")
OUTPUT_DIR = Path("outputs")
FRAME_PATH = Path("assets/frame.png")

BOX_LEFT = 140
BOX_TOP = 148
BOX_RIGHT = 940
BOX_BOTTOM = 932

SUPPORTED_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def main() -> None:
    if not FRAME_PATH.exists():
        raise FileNotFoundError(f"Frame not found: {FRAME_PATH}")

    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with Image.open(FRAME_PATH) as raw_frame:
        frame = raw_frame.convert("RGBA").resize((SIZE, SIZE), Image.Resampling.LANCZOS)

    box_w = BOX_RIGHT - BOX_LEFT
    box_h = BOX_BOTTOM - BOX_TOP
    if box_w <= 0 or box_h <= 0:
        raise ValueError("Invalid product box coordinates.")

    files = sorted(
        p for p in INPUT_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS and not p.name.startswith(".")
    )

    if not files:
        print("No input images found in inputs/.")
        return

    for src in files:
        with Image.open(src) as raw_product:
            product = raw_product.convert("RGBA")
            fitted = ImageOps.contain(product, (box_w, box_h), Image.Resampling.LANCZOS)

        canvas = Image.new("RGBA", (SIZE, SIZE), (255, 255, 255, 255))
        x = BOX_LEFT + (box_w - fitted.width) // 2
        y = BOX_TOP + (box_h - fitted.height) // 2
        canvas.alpha_composite(fitted, (x, y))
        canvas.alpha_composite(frame, (0, 0))

        out_path = OUTPUT_DIR / f"{src.stem}.png"
        canvas.convert("RGB").save(out_path, format="PNG", optimize=True)
        print(f"Stamped: {src.name} -> {out_path}")


if __name__ == "__main__":
    main()

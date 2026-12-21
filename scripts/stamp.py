from pathlib import Path
from PIL import Image, ImageOps

SIZE = 1080
INPUT_DIR = Path("inputs")
OUTPUT_DIR = Path("outputs")

SUPPORTED_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def main() -> None:
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    files = sorted(
        p for p in INPUT_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS
    )

    if not files:
        print("No input images found in inputs/.")
        return

    for src in files:
        with Image.open(src) as raw_product:
            product = ImageOps.exif_transpose(raw_product).convert("RGB")
            fitted = ImageOps.fit(
                product,
                (SIZE, SIZE),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.5),
            )

        out_path = OUTPUT_DIR / f"{src.stem}.png"
        fitted.save(out_path, format="PNG", optimize=True)
        print(f"Stamped clean: {src.name} -> {out_path}")


if __name__ == "__main__":
    main()

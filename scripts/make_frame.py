from pathlib import Path
from PIL import Image, ImageDraw

SIZE = 1080
out = Path("assets/frame.png")
out.parent.mkdir(parents=True, exist_ok=True)

img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# إطار خارجي
draw.rectangle([24, 24, SIZE - 24, SIZE - 24], outline=(18, 24, 38, 255), width=14)

# شريط علوي (SHIMO | PRE-PAYMENT ONLY)
draw.rectangle([24, 24, SIZE - 24, 128], fill=(18, 24, 38, 255))

# شريط سفلي (INTERNATIONAL ORDER • QATAR)
draw.rectangle([24, SIZE - 128, SIZE - 24, SIZE - 24], fill=(18, 24, 38, 255))

img.save(out, format="PNG")
print("Created", out)
# trigger workflow

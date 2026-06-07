"""
Create logo.png — black circle only, transparent background.
Uses an alpha mask so NO Instagram gradient background survives.
"""
from PIL import Image, ImageDraw
import os

src = Image.open(r"C:\Users\jones\OneDrive\Escritorio\friends\WhatsApp Image 2026-06-07 at 11.22.36.jpeg")

# Measured circle in original 945x2048:
# center ~(472, 990), radius ~268 px
cx, cy, r = 472, 990, 268

# Crop a square just around the circle (tight, 4px margin)
m = 4
box = (cx - r - m, cy - r - m, cx + r + m, cy + r + m)
sq = src.crop(box)   # square containing the circle
sz = sq.size[0]       # width == height

# Build circular alpha mask
mask = Image.new("L", (sz, sz), 0)
draw = ImageDraw.Draw(mask)
draw.ellipse((m, m, sz - m, sz - m), fill=255)

# Apply mask → PNG with transparency
out = sq.convert("RGBA")
out.putalpha(mask)

out.save(r"C:\Users\jones\OneDrive\Escritorio\friends\logo.png")
print("logo.png saved:", out.size, "— pure black circle, transparent background")

# Also delete the old jpg
for f in ["logo.jpg", "logo_test_cy900.jpg", "logo_test_cy930.jpg", "logo_test_cy960.jpg"]:
    p = os.path.join(r"C:\Users\jones\OneDrive\Escritorio\friends", f)
    if os.path.exists(p): os.remove(p)

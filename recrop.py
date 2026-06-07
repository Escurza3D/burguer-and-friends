"""
Final re-crop: y_start=420, height=972 — calibrated on JOEY, badge excluded, price fully visible.
MONICA is already correct (945x972), copied as-is.
"""
from PIL import Image
import os, glob

folder = r"C:\Users\jones\OneDrive\Escritorio\friends"

Y_START = 420
CROP_H  = 972
Y_END   = Y_START + CROP_H  # 1392

jobs = [
    ("WhatsApp Image 2026-06-07 at 11.23.05 (5).jpeg",  "joey.jpg",      False),
    ("WhatsApp Image 2026-06-07 at 11.23.05 (4).jpeg",  "monica.jpg",    True),
    ("WhatsApp Image 2026-06-07 at 11.23.05 (3).jpeg",  "brooklyn.jpg",  False),
    ("WhatsApp Image 2026-06-07 at 11.23.05 (2).jpeg",  "rachel.jpg",    False),
    ("WhatsApp Image 2026-06-07 at 11.23.05 (1).jpeg",  "signature.jpg", False),
    ("WhatsApp Image 2026-06-07 at 11.23.05.jpeg",      "ross.jpg",      False),
    ("WhatsApp Image 2026-06-07 at 11.23.04.jpeg",      "phoebe.jpg",    False),
    ("WhatsApp Image 2026-06-07 at 11.23.03.jpeg",      "otros.jpg",     False),
    ("WhatsApp Image 2026-06-07 at 11.23.02.jpeg",      "raciones.jpg",  False),
]

for src_name, dst_name, already_cropped in jobs:
    src = os.path.join(folder, src_name)
    dst = os.path.join(folder, dst_name)
    if not os.path.exists(src):
        print(f"MISSING: {src_name}")
        continue
    img = Image.open(src)
    if already_cropped:
        img.save(dst, quality=92)
        print(f"OK (as-is): {dst_name} {img.size}")
    else:
        w, h = img.size
        cropped = img.crop((0, Y_START, w, min(Y_END, h)))
        cropped.save(dst, quality=92)
        print(f"OK: {dst_name} {cropped.size}")

# Remove test files
for f in glob.glob(os.path.join(folder, "test_joey_y*.jpg")):
    os.remove(f)
    print(f"Removed {os.path.basename(f)}")

# Also remove old helper textures that are no longer needed
for f in ["brick_texture.jpg", "brick_texture_r.jpg"]:
    p = os.path.join(folder, f)
    if os.path.exists(p):
        os.remove(p)

print("Done.")

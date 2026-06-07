from PIL import Image, ImageOps

img = Image.open(r"C:\Users\jones\OneDrive\Escritorio\friends\joey.jpg")

# Left strip is the cleanest — no Instagram UI overlays
# Start at y=200 to be safely below any header remnants
left = img.crop((3, 200, 155, 580))   # 152 x 380, pure brick

# Mirror it horizontally and join to get a wider tile that won't show seam
right = ImageOps.mirror(left)

tile = Image.new('RGB', (left.width + right.width, left.height))
tile.paste(left,  (0, 0))
tile.paste(right, (left.width, 0))

# 304 x 380 — brick wall texture, no Instagram UI
tile.save(r"C:\Users\jones\OneDrive\Escritorio\friends\brick_tile.jpg", quality=90)
print("Tile saved:", tile.size)

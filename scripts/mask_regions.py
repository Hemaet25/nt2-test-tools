# mask_regions.py – mask dynamic UI parts

from PIL import Image, ImageDraw

IGNORE_REGIONS = [
    (0.80, 0.00, 1.00, 0.10),   # top-right battery area
]

def apply_masks(img: Image.Image) -> Image.Image:
    w, h = img.size
    img = img.copy()
    dr = ImageDraw.Draw(img)

    for x0r, y0r, x1r, y1r in IGNORE_REGIONS:
        dr.rectangle(
            (int(w*x0r), int(h*y0r), int(w*x1r), int(h*y1r)),
            fill=(255, 255, 255)
        )

    return img

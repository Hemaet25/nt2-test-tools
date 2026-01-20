# utils_image_compare.py – pixel diff + SSIM (no alignment)

from PIL import Image, ImageChops
import numpy as np

try:
    from skimage.metrics import structural_similarity as ssim
    HAVE_SSIM = True
except:
    HAVE_SSIM = False


def compute_pixel_diff(a: Image.Image, b: Image.Image) -> float:
    a = a.convert("RGB")
    b = b.convert("RGB")

    if a.size != b.size:
        raise ValueError(f"Size mismatch: {a.size} vs {b.size}")

    diff = ImageChops.difference(a, b).convert("L")
    hist = diff.histogram()

    total_pixels = a.size[0] * a.size[1]
    total = sum(i * c for i, c in enumerate(hist))

    return total / (255.0 * total_pixels)


def compute_ssim_score(a: Image.Image, b: Image.Image) -> float:
    if not HAVE_SSIM:
        return -1.0

    if a.size != b.size:
        raise ValueError("Image sizes must match.")

    return ssim(
        np.array(a.convert("L")),
        np.array(b.convert("L")),
        data_range=255
    )

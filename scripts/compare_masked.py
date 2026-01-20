# compare_masked.py – masked pixel diff & SSIM (robust)

import os
from PIL import Image
from mask_regions import apply_masks
from utils_image_compare import compute_pixel_diff, compute_ssim_score


def compare_page(run_path, ref_path):
    """
    Compare runtime screenshot with reference image.
    - Automatically resizes reference if needed
    - Applies UI masks (battery, scrollbar, counters, etc.)
    - Returns (pixel_diff, ssim_score)
    """

    if not os.path.exists(run_path):
        raise FileNotFoundError(f"Runtime image not found: {run_path}")

    if not os.path.exists(ref_path):
        raise FileNotFoundError(f"Reference image not found: {ref_path}")

    # Always compare in RGB
    run = Image.open(run_path).convert("RGB")
    ref = Image.open(ref_path).convert("RGB")

    # 🔑 IMPORTANT FIX: allow size mismatch
    if run.size != ref.size:
        print(
            f"[CMP] Size mismatch → resizing reference "
            f"ref={ref.size}, run={run.size}"
        )
        ref = ref.resize(run.size, Image.BILINEAR)

    # Apply dynamic UI masks
    run_m = apply_masks(run.copy())
    ref_m = apply_masks(ref.copy())

    # Compute metrics
    pixel_diff = compute_pixel_diff(run_m, ref_m)
    ssim_score = compute_ssim_score(run_m, ref_m)

    return pixel_diff, ssim_score

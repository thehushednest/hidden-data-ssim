"""Compare two images with SSIM, MSE and PSNR.

python compare.py ORIGINAL.png OTHER.png
"""
import sys

import cv2 as cv
import numpy as np
from skimage.metrics import structural_similarity


def compare(path_a, path_b, size=500):
    images = []
    for path in (path_a, path_b):
        img = cv.imread(str(path))
        if img is None:
            raise ValueError(f"cannot read {path}")
        img = cv.resize(img, (size, size), interpolation=cv.INTER_AREA)
        images.append(cv.cvtColor(img, cv.COLOR_BGR2GRAY))
    a, b = images
    mse = float(np.mean((a.astype("float64") - b.astype("float64")) ** 2))
    psnr = float("inf") if mse == 0 else float(10 * np.log10(255 ** 2 / mse))
    return {"ssim": float(structural_similarity(a, b)), "mse": mse, "psnr": psnr}


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for name, value in compare(sys.argv[1], sys.argv[2]).items():
        print(f"{name.upper():5} {value:.6f}")

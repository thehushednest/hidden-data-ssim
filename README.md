# Spotting hidden data in images (2021)

Can you tell that a picture carries a hidden message? This compares an original with a changed copy using SSIM, MSE and PSNR.

This is work from 2021, shared as it was: a snapshot, not state of the art. The code was tidied up in 2026 so it runs on its own.

## Run it

```sh
pip install -r requirements.txt
python compare.py original.png other.png
```

## Results from 2021

The data was hidden in the lowest bit of each pixel (LSB steganography), in 50 images.

| File | What was compared |
|---|---|
| `results/min-vs-max-payload.csv` | 1 byte against a very large payload |
| `results/20-vs-21-byte-payload.csv` | 20 bytes against 21 bytes |

Average SSIM was about 0.996 with the large payload, and almost exactly 1 with the small ones. So the change is measurable, but tiny, and you need the original to compare with.

The original 2021 script for these tables is lost. `compare.py` is based on related code from the same project, so its scores may differ slightly. The images are not included.

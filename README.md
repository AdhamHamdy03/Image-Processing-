# Image Processing Practical Work (TP1–TP4)

A collection of Python scripts and Jupyter notebooks for image processing practicals. The exercises progress from pixel-level operations to filtering, image restoration, geometric transformations, and object analysis. The repository also contains the original TP handouts (PDF) and the images used by the notebooks.

## Projects

| Practical | Main files | What is implemented |
| --- | --- | --- |
| **TP1 — Image basics** | [`Tp1notebook.ipynb`](Tp1notebook.ipynb), [`AdhamIMAGE_TP1.py`](AdhamIMAGE_TP1.py), [`IMAGETP1.py`](IMAGETP1.py) | RGB channel extraction, negative and grayscale conversion, sepia, contrast and thresholding, flips and borders, pixelation, smoothing, sharpening, and Sobel edge detection. |
| **TP2 — Filtering and restoration** | [`TP2GC.ipynb`](TP2GC.ipynb) | Impulse-noise reduction with median filters, periodic-noise filtering in the Fourier domain, image blending, histogram equalization, text cleanup, and photo inpainting. [`TP2_Simon_Samaha_Images.ipynb`](TP2_Simon_Samaha_Images.ipynb) is a separate alternative TP2 notebook. |
| **TP3 — Image reconstruction and transforms** | [`TP3.ipynb`](TP3.ipynb) | Focus stacking using Laplacian sharpness, panorama stitching with ORB feature matching and homography, seam carving, simulated refocusing, wavelet denoising, and Gabor filters. [`TP_Gabor_Lena_FR.ipynb`](TP_Gabor_Lena_FR.ipynb) is a focused Gabor exercise. |
| **TP4 — Image analysis** | [`TP4.ipynb`](TP4.ipynb) | Photomaton-style rearrangement, color reduction and region-of-interest analysis, circle detection, and connected-component classification. The final cells discuss CNNs, feature maps, Grad-CAM, confusion matrices, and hyperparameters in text; they do not train a CNN. |

The exercise sheets are [`TP1 (1).pdf`](TP1%20%281%29.pdf), [`TP2.pdf`](TP2.pdf), [`TP3.pdf`](TP3.pdf), and [`TP4.pdf`](TP4.pdf). Most sample images are in [`image_ex/`](image_ex/), with a few in the repository root.

## Getting started

Use Python 3 and run the notebooks from this directory so their relative image paths resolve:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy pillow matplotlib opencv-python scipy scikit-image PyWavelets jupyter
jupyter lab
```

Open `Tp1notebook.ipynb`, `TP2GC.ipynb`, `TP3.ipynb`, or `TP4.ipynb` in Jupyter. The standalone TP1 script can be run with `python AdhamIMAGE_TP1.py`. Image displays are interactive, and some cells depend on variables created by earlier cells, so run each notebook from the top.

## Repository notes

- This is coursework and a set of experiments, not a packaged application. There is no single command that runs all four practicals.
- Some secondary or draft files have unresolved image paths: `IMAGETP1.py` expects `MonaLisa.jpg` and `aquitain.tif` in the root although they are in `image_ex/`; `Image.ipynb` uses paths from another folder; and `Untitled-1.ipynb` expects an absent `image.jpg`. Update those paths before running these files.
- `Untitled.ipynb`, `Untitled-1.ipynb`, `cours.py`, and `ma_base_de_donnees.db` are ancillary files rather than the main TP submissions.
- The notebooks include saved outputs, which increases repository size. Image ownership and reuse permissions are not documented here; check them before redistributing the image assets. No license file is included.

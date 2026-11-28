# Conformal Coverage Under Quantisation

Code and results for a conformal-style calibration and confidence-gating study
of FP32, FP16 and INT8 OpenVINO exports of YOLOv8n under input degradation.

Status: manuscript in preparation (shared with co-author for review).
Draft manuscript: [PDF](paper/seroo_skaltsas_conformal_coverage_2026.pdf)
## What this study does

- Evaluates 3 deployment configurations x 8 input conditions (clean, 3 Gaussian
  blur levels, JPEG 90/70/50, Gaussian noise) on 200 COCO val2017 test images.
- Compares three nonconformity scores at 80%, 90% and 95% nominal coverage.
- Uses 1,000 clean calibration images, 100 repeated calibration selections from
  a 1,500-image pool, and 5,000 image-cluster bootstrap resamples.
- Runs a 3x3 grid over confidence filters and matching IoUs.
- Evaluates the Score A confidence gate offline (precision, recall, false-positive
  rejection).

Coverage here is measured over matched detections only. It is not detection
precision, recall or a safety guarantee.

## Repository layout

| Folder | Contents |
|---|---|
| `notebooks/` | `Phase2_Conformal_Revision.ipynb`: the full pipeline |
| `src/` | `threshold.py`: the exact threshold rule used |
| `manifests/` | Image groups, calibration selections, seeds, degradation settings |
| `results/tables/` | Result tables (01-07) |
| `results/figures/` | Figures |
| `logs/` | Environment, runtime-precision and dataset audit records |

## Reproducing the results

1. Install the packages in `requirements.txt`.
2. Download COCO val2017 images and `instances_val2017.json` from the official
   COCO site, and the COCO128 dataset used for INT8 quantisation calibration.
3. Open `notebooks/Phase2_Conformal_Revision.ipynb` and edit the paths in the
   first cells to match your machine, then run the cells in order.

Model exports, prediction caches and COCO images are not included.

## Environment

Intel Core i5-1135G7 CPU, Windows, no GPU. Versions are recorded in `logs/`.

## Licence

Code: MIT. Ultralytics YOLO is AGPL-3.0 licensed and is not redistributed here.
COCO data are subject to the COCO terms of use.

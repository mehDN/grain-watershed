# Grain & Microstructure Size Analyzer for SEM Images

**Adapted for WC-Co Cemented Carbides Research**  
Based on Mehdi Nourazar's papers:
- *Carbon trapping at the solid–liquid interface in cemented carbides* (Computational Materials Science, 2026)
- *Premelting in dissolution of cemented carbides* (Physical Review Materials, 2025)

---

## 📋 Overview

This repository contains `grains_watershed.py` — a robust Python tool that **automatically detects and measures the size of every individual grain / microstructure** in SEM / microscopy images (e.g. your WC-Co image.png).

The code is an evolution of the OpenCV + Canny edge detection workflow described in the papers, combined with watershed segmentation for accurate separation of touching grains, inspired by the computer vision methods used for interface and particle tracking.

### Key Features
- Uses **Canny edge detection** + **Watershed + Distance Transform** (more reliable than simple contours for real microstructures)
- Measures for **each grain**:
  - Area (μm²)
  - Equivalent Circular Diameter (standard grain size metric)
  - Bounding box width & height
  - Circularity
- Easy scale calibration (`--scale` in μm/pixel)
- Outputs:
  - `grain_sizes.csv` (detailed statistics)
  - `annotated_image.png` (grains labeled with ID + size)
  - Visual boundary overlay
- Fully aligned with the methodology in Nourazar's work (Canny, OpenCV, particle dimension tracking)

---

## 📁 Files

- `grains_watershed.py` — Main analysis script (adapted from `mm.py` + papers)
- `image.png` — Example WC-Co microstructure image with 10 μm scale bar
- `annotated_image.png` — Output with labeled grains
- `grain_sizes.csv` — Full measurement results
- `README.md` — This file

---

## 🚀 Quick Start

```bash
cd /home/workdir/attachments

# Run on the example image
python3 grains_watershed.py -i image.png --scale 0.052 --min_area 800

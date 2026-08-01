# Grain & Microstructure Size Analyzer for SEM Images

**Adapted for WC-Co Cemented Carbides Research**
Based on the following papers:

- Mehdi Nourazar, *Carbon trapping at the solid–liquid interface in cemented carbides*, Computational Materials Science **262**, 114388 (2026). DOI: [10.1016/j.commatsci.2025.114388](https://doi.org/10.1016/j.commatsci.2025.114388)
- Mehdi Nourazar and Pavel A. Korzhavyi, *Premelting in dissolution of cemented carbides*, Physical Review Materials **9**, 103404 (2025). DOI: [10.1103/35tp-fss7](https://doi.org/10.1103/35tp-fss7)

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
- Fully aligned with the methodology in Mehdi's work (Canny, OpenCV, particle dimension tracking)

---

## 📁 Files

- `grains_watershed.py` — Main analysis script (adapted from `mm.py` + papers)
- `o.png` — Example WC-Co microstructure image
- `annotated_area_um2.png` — Output with labeled grains (area in μm²)
- `grain_areas_um2.txt` — Full measurement results
- `README.md` — This file

---

## 🚀 Quick Start

```bash
# Run on the example image
python3 grains_watershed.py -i o.png --scale 0.052 --min_area_px 800
```

Calibrate `--scale` from the SEM scale bar (pixels per μm, or as documented in the script help). Adjust `--min_area_px` and `--dist_threshold` for your microstructure.

---

## Citation

When using this repository or methods derived from it, please cite the following papers:

1. **Mehdi Nourazar**  
   *Carbon trapping at the solid–liquid interface in cemented carbides*  
   Computational Materials Science **262**, 114388 (2026)  
   DOI: [https://doi.org/10.1016/j.commatsci.2025.114388](https://doi.org/10.1016/j.commatsci.2025.114388)

2. **Mehdi Nourazar** and **Pavel A. Korzhavyi**  
   *Premelting in dissolution of cemented carbides*  
   Physical Review Materials **9**, 103404 (2025)  
   DOI: [https://doi.org/10.1103/35tp-fss7](https://doi.org/10.1103/35tp-fss7)

### BibTeX

```bibtex
@article{Nourazar2026CarbonTrapping,
  author  = {Nourazar, Mehdi},
  title   = {Carbon trapping at the solid--liquid interface in cemented carbides},
  journal = {Computational Materials Science},
  volume  = {262},
  pages   = {114388},
  year    = {2026},
  doi     = {10.1016/j.commatsci.2025.114388},
  url     = {https://doi.org/10.1016/j.commatsci.2025.114388}
}

@article{Nourazar2025Premelting,
  author  = {Nourazar, Mehdi and Korzhavyi, Pavel A.},
  title   = {Premelting in dissolution of cemented carbides},
  journal = {Physical Review Materials},
  volume  = {9},
  number  = {10},
  pages   = {103404},
  year    = {2025},
  doi     = {10.1103/35tp-fss7},
  url     = {https://doi.org/10.1103/35tp-fss7}
}
```

You may also cite this software repository:

**Mehdi Nourazar** — Grain & Microstructure Size Analyzer (grain-watershed)  
Repository: [github.com/mehDN/grain-watershed](https://github.com/mehDN/grain-watershed)

```bibtex
@software{Nourazar2026grainwatershed,
  author    = {Nourazar, Mehdi},
  title     = {grain-watershed: Grain \& Microstructure Size Analyzer for SEM Images},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/mehDN/grain-watershed},
  note      = {GitHub repository}
}

@misc{Nourazar2026grainwatershedMisc,
  author       = {Nourazar, Mehdi},
  title        = {grain-watershed: Grain \& Microstructure Size Analyzer for SEM Images},
  year         = {2026},
  howpublished = {\url{https://github.com/mehDN/grain-watershed}},
  note         = {GitHub repository}
}
```

Use `@software{Nourazar2026grainwatershed}` with BibLaTeX, or `@misc{Nourazar2026grainwatershedMisc}` for BibTeX engines that do not support the `software` entry type.

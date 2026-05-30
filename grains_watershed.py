# grains_watershed.py
# Fixed version - pure OpenCV watershed grain analysis
# Labels show: Grain_ID : Area_µm²

import cv2
import numpy as np
import argparse
import os

def main():
    ap = argparse.ArgumentParser(description="Grain size analysis with Watershed - Areas in µm²")
    ap.add_argument("-i", "--image", required=True, help="Path to input microstructure image")
    ap.add_argument("-s", "--scale", type=float, default=1.0, help="Pixels per µm (calibrate from scale bar)")
    ap.add_argument("-o", "--output", default="grain_areas_um2.txt", help="Output text file")
    ap.add_argument("-m", "--min_area_px", type=int, default=300, help="Minimum grain area in pixels")
    ap.add_argument("--dist_threshold", type=float, default=0.35, help="Distance transform threshold (0.0-1.0)")
    args = vars(ap.parse_args())

    # Load image
    image = cv2.imread(args["image"])
    if image is None:
        print(f"❌ Error: Could not load {args['image']}")
        return

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    # Threshold (Otsu)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # Morphology cleanup
    kernel = np.ones((3, 3), np.uint8)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=2)

    # Distance transform
    dist = cv2.distanceTransform(thresh, cv2.DIST_L2, 5)
    dist = cv2.normalize(dist, None, 0, 1.0, cv2.NORM_MINMAX)

    # Markers
    _, sure_fg = cv2.threshold(dist, args["dist_threshold"], 1.0, cv2.THRESH_BINARY)
    sure_fg = np.uint8(sure_fg * 255)

    sure_bg = cv2.dilate(thresh, kernel, iterations=3)
    unknown = cv2.subtract(sure_bg, sure_fg)

    # Connected components
    ret, markers = cv2.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown == 255] = 0

    # Watershed
    markers = cv2.watershed(image.copy(), markers)

    # Annotated image
    annotated = image.copy()

    # Output file header
    with open(args["output"], "w") as f:
        f.write("Grain_ID\tArea_um2\tEquiv_Diameter_um\tWidth_um\tHeight_um\tAspect_Ratio\n")

    grain_count = 0
    scale = args["scale"]                    # px per µm
    px_to_um2 = 1.0 / (scale ** 2)

    for label in np.unique(markers):
        if label in (-1, 0):                 # watershed lines / background
            continue

        mask = np.zeros(gray.shape, dtype="uint8")
        mask[markers == label] = 255

        # Find contours - fixed for OpenCV 3/4 compatibility
        cnts = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cnts = cnts[0] if len(cnts) == 2 else cnts[1]

        if not cnts:
            continue

        c = max(cnts, key=cv2.contourArea)
        area_px = cv2.contourArea(c)

        if area_px < args["min_area_px"]:
            continue

        grain_count += 1

        # Compute metrics
        area_um2 = area_px * px_to_um2
        equiv_diam_um = 2 * np.sqrt(area_um2 / np.pi)
        x, y, w, h = cv2.boundingRect(c)
        width_um = w / scale
        height_um = h / scale
        aspect = width_um / height_um if height_um > 0 else 1.0

        # Write results
        with open(args["output"], "a") as f:
            f.write(f"{grain_count}\t{area_um2:.2f}\t{equiv_diam_um:.2f}\t{width_um:.2f}\t{height_um:.2f}\t{aspect:.3f}\n")

        # Draw contour and label
        cv2.drawContours(annotated, [c], -1, (0, 255, 0), 2)

        M = cv2.moments(c)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            label_text = f"{grain_count}:{area_um2:.1f}µm²"
            cv2.putText(annotated, label_text, (cx - 35, cy + 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 255), 2)

    # Save annotated image
    annotated_path = "annotated_area_um2.png"
    cv2.imwrite(annotated_path, annotated)

    print(f"✅ Successfully processed {grain_count} grains")
    print(f"   Results saved to: {args['output']}")
    print(f"   Annotated image saved to: {annotated_path}")
    print(f"   Scale used: {scale} px/µm")

if __name__ == "__main__":
    main()

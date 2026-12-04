"""inspect_image.py: load an image, validate it, and report what is in memory.

Usage: python scripts/inspect_image.py <path-to-image>
"""
import sys
from pathlib import Path

import cv2


def load_image(path):
    """Load an image exactly as stored. Exit with a clear error if anything is wrong."""
    # TODO 1: if the file does not exist -> print an error, exit with code 1
    if not Path(path).exists():
        print(f"ERROR: file not found at {path}")
        sys.exit(1)
    # TODO 2: load it with OpenCV, keeping the file EXACTLY as stored (Concept 2!)
    img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    # TODO 3: if loading failed -> print a DIFFERENT error, exit with code 1
    if img is None:
        print(f"ERROR: no image data could be found at {path}")
        sys.exit(1)
    # TODO 4: return the image
    return img


def describe_type(img):
    """Return 'grayscale', 'colour (BGR)', 'colour + alpha (BGRA)' or 'unsupported'."""
    # TODO 5: use img.ndim and img.shape  (recall-bank Concept 2, Q7 logic)
    if img.ndim == 2:
        return "grayscale"
    elif img.ndim == 3:
        if img.shape[2] == 3:
            return "colour (BGR)"
        elif img.shape[2] == 4:
            return "colour + alpha (BGRA)"
    return "unsupported"


def main():
    # TODO 6: if the user did NOT give exactly one path -> print usage, exit with code 2
    if len(sys.argv) != 2:
        print(f"Usage: this script requires exactly one argument: the path to an image file.")
        sys.exit(2)
    path = sys.argv[1]
    img = load_image(path)
    # TODO 7: print the report: file, type, width x height, shape, dtype, memory, min/max/mean
    print(f"File:{path}")
    print(f"type:{describe_type(img)}")
    print(f"width x height:{img.shape[1]}*{img.shape[0]}")
    print(f"shape: {img.shape}")
    print(f"dtype: {img.dtype}")
    print(f"memory: {img.nbytes}bytes ({img.nbytes/1000000:.2f}MB)")
    print(f"min: {img.min()}, max:{img.max()}, mean:{img.mean():.2f}")
    
    

if __name__ == "__main__":
    main()
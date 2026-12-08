from pathlib import Path
import cv2
import sys

path = "data/raw/photo.jpeg"
path_out = "data/samples/blackpatch.png"

if not Path(path).exists():
    print(f"error: file not found at {path}")
    sys.exit(1)
    
img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
if img is None:
    print(f"error: failed to load image at {path}")
    sys.exit(1)
    


crop = img[10:200, 10:200]
crop[:] = 0
ok = cv2.imwrite(path_out, img)

if not ok:
    print(f"error:failed to write image to {path_out}")
    sys.exit(1)


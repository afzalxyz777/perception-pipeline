import numpy as np
import cv2
from pathlib import Path
import sys

path_in = "data/raw/photo.jpeg"
path_bad_out = "data/samples/bright_bad.png"
path_out_good = "data/samples/bright_good.png"

if not Path(path_in).exists():
    print(f"error: file not found at {path_in}")
    sys.exit(1)

img = cv2.imread(path_in, cv2.IMREAD_UNCHANGED)

if img is None:
    print(f"error: failed to load image at {path_in}")
    sys.exit(1)
    
bad = img + 100
good = img.astype(np.int16)
good_out = good + 100
clip = np.clip(good_out,0,255)
final = clip.astype(np.uint8)

ok = cv2.imwrite(path_bad_out, bad)

if not ok:
    print(f"error: failed to write image to {path_bad_out}")
    sys.exit(1)
    
ok1 = cv2.imwrite(path_out_good, final)

if not ok1:
    print(f"error: failed to write image to {path_out_good}")
    sys.exit(1)
    

    
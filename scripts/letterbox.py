import sys
from pathlib import Path
import numpy as np
import cv2
from perception.preprocess import letterbox


def main():
    path_in = "data/raw/photo.jpeg"
    path_out = "data/samples/letterbox.png"
    
    if not Path(path_in).exists():
        print(f"error: file not found at {path_in}")
        sys.exit(1)
        
    img = cv2.imread(path_in, cv2.IMREAD_UNCHANGED)
    if img is None:
        print(f"error: failed to load image at {path_in}")
        sys.exit(1)
        
    padded, scale, left, top = letterbox(img, 640)
    
    print(f"padded shape: {padded.shape}")
    print(f"scale: {scale}")
    print(f"left: {left}")
    print(f"top: {top}")
    
    ok = cv2.imwrite(path_out, padded)
    if not ok:
        print(f"error: failed to write image to {path_out}")
        sys.exit(1)
        
    img_new = np.zeros((480,1280,3), dtype = np.uint8)
    padded, scale, left, top=letterbox(img_new, 640)
    print(f"padded shape: {padded.shape}")
    print(f"scale: {scale}")
    print(f"left: {left}")
    print(f"top: {top}")
        
if __name__ == "__main__":
    main()
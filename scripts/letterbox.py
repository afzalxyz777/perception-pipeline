import sys
from pathlib import Path
import numpy as np
import cv2

def letterbox(img, size):
    H,W = img.shape[:2]
    scale = min(size/W, size/H)
    new_w = int(round(W*scale))
    new_h = int(round(H*scale))
    left = (size-new_w)//2
    right = (size-new_w)-left
    top = (size-new_h)//2
    bottom = (size-new_h)-top
    resized = cv2.resize(img, (new_w,new_h), interpolation=cv2.INTER_AREA)
    padded = cv2.copyMakeBorder(resized, top, bottom, left,right, cv2.BORDER_CONSTANT, value=(114,114,114))
    return padded, scale, left, top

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
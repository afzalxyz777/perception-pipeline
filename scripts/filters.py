import numpy as np
import cv2
from pathlib import Path
import sys

def main():
    path_in = "data/raw/photo.jpeg"
    path_out = "data/samples/blur.png"
    path_out_sobel = "data/samples/sobel.png"
    path_out_binary127 = "data/samples/binary127.png"
    path_out_binary240 = "data/samples/binary240.png"
    
    if not Path(path_in).exists():
        print(f"error: file not found at {path_in}")
        sys.exit(1)
        
    img = cv2.imread(path_in, cv2.IMREAD_UNCHANGED)
    
    if img is None:
        print(f"error: failed to load image at {path_in}")
        sys.exit(1)
        
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    blurred = cv2.GaussianBlur(gray, (45,45), 0) 
    
    ok = cv2.imwrite(path_out, blurred)
    
    if not ok:
        print(f"error: failed to write image to {path_out}")
        sys.exit(1)
        
    sobel = cv2.Sobel(gray, cv2.CV_16S, 1, 0, ksize=3)
    
    print(f"dtype of sobel: {sobel.dtype}")
    print(f"min of sobel: {sobel.min()}")
    print(f"max of sobel: {sobel.max()}")
    
    sobel_abs = np.abs(sobel)
    sobel_clip = np.clip(sobel_abs,0 ,255)
    sobel_uint8 = sobel_clip.astype(np.uint8)
    
    ok = cv2.imwrite(path_out_sobel, sobel_uint8)
    
    if not ok:
        print(f"error: failed to write image to {path_out_sobel}")
        sys.exit(1)
        
    _, binary127 = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    ok = cv2.imwrite(path_out_binary127, binary127)
    if not ok:
        print(f"error: failed to write image to {path_out_binary127}")
        sys.exit(1)
    
    _, binary240 = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY)
    ok = cv2.imwrite(path_out_binary240, binary240)
    if not ok:
        print(f"error: failed to write image to {path_out_binary240}")
        sys.exit(1)
        
    print(f"gray max: {gray.max()}")
        
if __name__ == "__main__":
    main()
        

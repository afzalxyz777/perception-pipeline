import sys
import os
import cv2
from pathlib import Path
def load_image(path):
    if  Path(path).is_dir():
        print(f"error: {path} is a directory")
        sys.exit(1)
    if not Path(path).exists():
        print(f"error:file does not exist at {path}")
        sys.exit(1)
        
    img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    
    if img is None:
        print(f"error:failed to load image at {path}")
        sys.exit(1)
        
    return img
        
def main():
    if len(sys.argv) != 2:
        print(f"usage python {sys.argv[0]} <image_path>")
        sys.exit(2)
        
    path = sys.argv[1]
    img = load_image(path)
    
    print(f"image.shape: {img.shape}")
    
if __name__ == "__main__":
    main()
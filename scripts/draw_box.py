import cv2
import numpy as np
import sys
from pathlib import Path

def box_to_original(box,scale,left,top):
    x1, y1, x2, y2 = box
    x1 = int(round((x1-left)/scale))
    y1 = int(round((y1-top)/scale))
    x2 = int(round((x2-left)/scale))
    y2 = int(round((y2-top)/scale))
    
    return x1,y1,x2,y2
    

def main():
    path_in = "data/raw/photo.jpeg"
    path_out = "data/samples/box.png"
    
    if not Path(path_in).exists():
        print(f"error:file not found at {path_in}")
        sys.exit(1)
        
    img = cv2.imread(path_in, cv2.IMREAD_UNCHANGED)
    if img is None:
        print(f"error: failed to load image at {path_in}")
        sys.exit(1)
        
    vis = img.copy()
    cv2.rectangle(vis, pt1 = (100,50), pt2 = (300, 200), color = (0,255,0), thickness = 3)
    cv2.putText(vis, "paper", (100, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    
    lb_box = (140,25,240,100)
    x1, y1, x2, y2 = box_to_original(lb_box, 0.5, 90, 0)
    print(x1, y1, x2, y2)
    cv2.rectangle(vis, pt1 =(x1,y1), pt2= (x2,y2), color = (0,0,255), thickness = 1)
    
        
    ok = cv2.imwrite(path_out, vis)
    if not ok:
        print(f"error:failed to write image at {path_out}")
        sys.exit(1)
        
    
if __name__ == "__main__":
    main()
        
    
        
    
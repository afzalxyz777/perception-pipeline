import numpy as np
import cv2
import sys
from pathlib import Path

path_in = "data/raw/photo.jpeg"

if not Path(path_in).exists():
    print(f"error: file not found at {path_in}")
    sys.exit(1)
    
img = cv2.imread(path_in, cv2.IMREAD_UNCHANGED)

if img is None:
    print(f"error:failed to load image at {path_in}")
    sys.exit(1)
    
converted_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

scaled_img = converted_img.astype(np.float32)/255

mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
std = np.array([0.229, 0.224, 0.225], dtype=np.float32)

norm = (scaled_img-mean)/std

    
print(f"norm shape:{norm.shape}")
print(f"norm dtype:{norm.dtype}")
print(f"norm nbytes:{norm.nbytes}")
print(f"norm min:{norm.min()}")
print(f"norm max:{norm.max()}")
print(f"channel 0 min:{norm[:,:,0].min()}")
print(f"channel 0 max:{norm[:,:,0].max()}") 
print(f"channel 1 min:{norm[:,:,1].min()}")
print(f"channel 1 max:{norm[:,:,1].max()}")
print(f"channel 2 min:{norm[:,:,2].min()}")
print(f"channel 2 max:{norm[:,:,2].max()}")
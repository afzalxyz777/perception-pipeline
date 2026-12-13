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
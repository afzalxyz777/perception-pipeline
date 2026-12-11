import numpy as np
import cv2

a = np.array([200], dtype = np.uint8)
b = np.array([100], dtype = np.uint8)
c = np.array([[30]], dtype = np.uint8)
d = np.array([[50]], dtype = np.uint8)
#print(np.array([300], dtype = np.uint8))

x = cv2.add(a,b)
y = cv2.subtract(a,b)
z = a + b
f = cv2.subtract(c,d)
g = c-d
print(f)
print(g)
print(x,y,z)
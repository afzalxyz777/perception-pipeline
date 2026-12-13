import numpy as np
from perception.preprocess import letterbox

def test_tall_image():
    img = np.zeros((1280, 918, 3), dtype=np.uint8)
    padded, scale, left, top = letterbox(img, 640)
    output_shape = (640, 640, 3)
    assert padded.shape == output_shape
    assert scale == 0.5
    assert left == 90
    assert top == 0
    
def test_wide_image():
    img = np.zeros((480, 1280, 3), dtype = np.uint8)
    padded, scale, left, top = letterbox(img, 640)
    assert padded.shape == (640, 640, 3)
    assert scale == 0.5
    assert left == 0
    assert top == 200
    
def test_padding_color():
    img = np.zeros((1280, 480, 3), dtype = np.uint8)
    padded, scale, left, top = letterbox(img, 640)
    assert left > 0
    assert np.all(padded[:, :left, :] == 114)
    
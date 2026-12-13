from perception.boxes import box_to_original

def test_left_padding():
    box = (140, 25, 240, 100)
    scale = 0.5
    left = 90
    top = 0
    expected_output = (100, 50, 300, 200)
    assert box_to_original(box, scale, left, top) == expected_output
    
    
def test_top_padding():
    box = (140, 25, 240, 100)
    scale = 0.5
    left = 0
    top = 50
    expected_output = (280, -50, 480, 100)
    assert box_to_original(box, scale, left, top) == expected_output
    
def test_rounding():
    box = (0, 0, 100, 100)
    scale = 0.6
    left = 0
    top = 0
    expected_output = (0, 0, 167, 167)
    assert box_to_original(box, scale, left, top) == expected_output
    
def test_no_letterbox():
    box = (10, 20, 30, 40)
    scale = 1.0
    left = 0
    top = 0
    expected_output = (10, 20, 30, 40)
    assert box_to_original(box, scale, left, top) == expected_output
def box_to_original(box,scale,left,top):
    x1, y1, x2, y2 = box
    x1 = int(round((x1-left)/scale))
    y1 = int(round((y1-top)/scale))
    x2 = int(round((x2-left)/scale))
    y2 = int(round((y2-top)/scale))
    
    return x1,y1,x2,y2
def clip_range(start, stop, length):
    clip_start = max(start, 0)
    clip_start = min(clip_start, length)
    clip_stop = max(stop, 0)
    clip_stop = min(clip_stop, length)
    return clip_start, clip_stop

print(clip_range(550, 650, 640))
print(clip_range(-30, 70, 640))
print(clip_range(100, 200, 640))
print(clip_range(-50, -10, 640))
print(clip_range(700, 800, 640))
print(clip_range(30, -5, 640))
print(clip_range(-5, 700, 640))
print(clip_range(700, -5, 640))

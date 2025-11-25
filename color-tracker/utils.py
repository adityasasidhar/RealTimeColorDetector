# utils.py
import cv2
import numpy as np

def resize_frame(frame, width=None, height=None):
    if width is None and height is None:
        return frame
    h, w = frame.shape[:2]
    if width is not None:
        r = width / float(w)
        dim = (width, int(h * r))
    else:
        r = height / float(h)
        dim = (int(w * r), height)
    return cv2.resize(frame, dim, interpolation=cv2.INTER_AREA)

def ensure_range(val, minv=0, maxv=255):
    return max(minv, min(maxv, int(val)))

def draw_text(img, text, org=(10, 30), scale=0.7, color=(0,255,0), thickness=2):
    cv2.putText(img, text, org, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness)

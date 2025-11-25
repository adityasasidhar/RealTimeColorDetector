# detect.py
import cv2
import numpy as np

def hsv_mask(frame, lower_hsv, upper_hsv):
    """Return binary mask for HSV range."""
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower_hsv, upper_hsv)
    return mask

def clean_mask(mask, kernel_size=5):
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=1)
    return mask

def find_contours(mask, min_area=500):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    filtered = []
    for c in contours:
        area = cv2.contourArea(c)
        if area >= min_area:
            filtered.append((c, area))
    # sort by area descending
    filtered.sort(key=lambda x: x[1], reverse=True)
    return [c for c, a in filtered]

def hsv_mask_red(frame):
    """Special handling for red (wraps around HSV wheel)"""
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Lower red range
    mask1 = cv2.inRange(hsv, np.array([0, 100, 100]), np.array([10, 255, 255]))
    
    # Upper red range
    mask2 = cv2.inRange(hsv, np.array([160, 100, 100]), np.array([179, 255, 255]))
    
    # Combine both masks
    mask = cv2.bitwise_or(mask1, mask2)
    return mask

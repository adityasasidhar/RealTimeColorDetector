# test_cases.py
import cv2
import numpy as np
from detect import hsv_mask, clean_mask, find_contours

def test_no_objects():
    """Test when no objects are detected"""
    print("Test 1: No objects present...")
    
    # Create a blank blue frame
    blank_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    blank_frame[:] = (200, 100, 50)  # Blue background
    
    # Look for green objects
    mask = hsv_mask(blank_frame, np.array([40, 50, 50]), np.array([80, 255, 255]))
    mask = clean_mask(mask)
    contours = find_contours(mask, min_area=500)
    
    assert len(contours) == 0, "Should find 0 contours"
    print("✓ Passed: Handles no objects correctly\n")

def test_multiple_objects():
    """Test with multiple same-color objects"""
    print("Test 2: Multiple objects...")
    
    # Create frame with 3 green circles
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    cv2.circle(frame, (100, 100), 40, (0, 255, 0), -1)
    cv2.circle(frame, (300, 200), 40, (0, 255, 0), -1)
    cv2.circle(frame, (500, 300), 40, (0, 255, 0), -1)
    
    mask = hsv_mask(frame, np.array([40, 50, 50]), np.array([80, 255, 255]))
    mask = clean_mask(mask)
    contours = find_contours(mask, min_area=500)
    
    assert len(contours) == 3, f"Should find 3 contours, found {len(contours)}"
    print("✓ Passed: Detects multiple objects correctly\n")

def test_small_objects_filtered():
    """Test that tiny noise is filtered out"""
    print("Test 3: Filter small objects...")
    
    # Create frame with 1 large circle and 3 tiny dots
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    cv2.circle(frame, (300, 240), 50, (0, 255, 0), -1)  # Large
    cv2.circle(frame, (100, 100), 5, (0, 255, 0), -1)   # Tiny
    cv2.circle(frame, (500, 100), 5, (0, 255, 0), -1)   # Tiny
    
    mask = hsv_mask(frame, np.array([40, 50, 50]), np.array([80, 255, 255]))
    mask = clean_mask(mask)
    contours = find_contours(mask, min_area=500)
    
    assert len(contours) == 1, f"Should filter small objects, found {len(contours)}"
    print("✓ Passed: Filters small noise correctly\n")

if __name__ == "__main__":
    print("="*50)
    print("Running Tests...")
    print("="*50 + "\n")
    
    test_no_objects()
    test_multiple_objects()
    test_small_objects_filtered()
    
    print("="*50)
    print("All tests passed! ✓")
    print("="*50)
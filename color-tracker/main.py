import cv2
import argparse
import numpy as np
import time
import json
from capture import CameraStream
from detect import hsv_mask, clean_mask, find_contours
from tracker import CentroidTracker
from visualize import draw_contours_and_boxes, draw_tracks
from utils import resize_frame, draw_text

DEFAULT_WIDTH = 640

def nothing(x):
    """Callback function for trackbars (does nothing)"""
    pass

def get_color_preset(color_name):
    """
    Get predefined HSV ranges for common colors.
    
    Args:
        color_name: 'red', 'green', or 'blue'
    
    Returns:
        Tuple of (lower_hsv, upper_hsv, min_area)
    """
    presets = {
        'red': (np.array([0, 100, 100]), np.array([10, 255, 255]), 500),
        'green': (np.array([40, 50, 50]), np.array([80, 255, 255]), 500),
        'blue': (np.array([90, 50, 50]), np.array([130, 255, 255]), 500),
    }
    return presets.get(color_name.lower())

def save_config(lower, upper, min_area, filename='config.json'):
    """
    Save current HSV configuration to JSON file.
    
    Args:
        lower: Lower HSV threshold (numpy array)
        upper: Upper HSV threshold (numpy array)
        min_area: Minimum contour area
        filename: Output JSON filename
    """
    config = {
        'lower_hsv': lower.tolist(),
        'upper_hsv': upper.tolist(),
        'min_area': int(min_area)
    }
    try:
        with open(filename, 'w') as f:
            json.dump(config, f, indent=4)
        print(f"✓ Configuration saved to {filename}")
        print(f"  Lower HSV: {lower}")
        print(f"  Upper HSV: {upper}")
        print(f"  Min Area: {min_area}")
    except Exception as e:
        print(f"✗ Error saving config: {e}")

def load_config(filename='config.json'):
    """
    Load HSV configuration from JSON file.
    
    Args:
        filename: Input JSON filename
    
    Returns:
        Tuple of (lower_hsv, upper_hsv, min_area) or None if failed
    """
    try:
        with open(filename, 'r') as f:
            config = json.load(f)
        lower = np.array(config['lower_hsv'])
        upper = np.array(config['upper_hsv'])
        min_area = config['min_area']
        print(f"✓ Configuration loaded from {filename}")
        print(f"  Lower HSV: {lower}")
        print(f"  Upper HSV: {upper}")
        print(f"  Min Area: {min_area}")
        return lower, upper, min_area
    except FileNotFoundError:
        print(f"✗ Config file not found: {filename}")
        return None
    except Exception as e:
        print(f"✗ Error loading config: {e}")
        return None

def create_hsv_trackbars(window="Trackbars", preset=None):
    """
    Create trackbar window for HSV tuning.
    
    Args:
        window: Window name
        preset: Optional tuple of (lower_hsv, upper_hsv, min_area)
    """
    cv2.namedWindow(window)
    
    # Set default or preset values
    if preset:
        lower, upper, min_area = preset
        h_low, s_low, v_low = lower
        h_high, s_high, v_high = upper
    else:
        h_low, s_low, v_low = 0, 50, 50
        h_high, s_high, v_high = 10, 255, 255
        min_area = 500
    
    # Create trackbars with initial values
    cv2.createTrackbar("H_low", window, int(h_low), 179, nothing)
    cv2.createTrackbar("S_low", window, int(s_low), 255, nothing)
    cv2.createTrackbar("V_low", window, int(v_low), 255, nothing)
    cv2.createTrackbar("H_high", window, int(h_high), 179, nothing)
    cv2.createTrackbar("S_high", window, int(s_high), 255, nothing)
    cv2.createTrackbar("V_high", window, int(v_high), 255, nothing)
    cv2.createTrackbar("MinArea", window, min_area, 5000, nothing)

def read_hsv_from_trackbars(window="Trackbars"):
    """
    Read current HSV values from trackbars.
    
    Args:
        window: Trackbar window name
    
    Returns:
        Tuple of (lower_hsv, upper_hsv, min_area)
    """
    h_low = cv2.getTrackbarPos("H_low", window)
    s_low = cv2.getTrackbarPos("S_low", window)
    v_low = cv2.getTrackbarPos("V_low", window)
    h_high = cv2.getTrackbarPos("H_high", window)
    s_high = cv2.getTrackbarPos("S_high", window)
    v_high = cv2.getTrackbarPos("V_high", window)
    min_area = cv2.getTrackbarPos("MinArea", window)
    
    lower = np.array([h_low, s_low, v_low])
    upper = np.array([h_high, s_high, v_high])
    return lower, upper, min_area

def set_trackbar_values(window, lower, upper, min_area):
    """
    Set trackbar positions to specific values.
    
    Args:
        window: Trackbar window name
        lower: Lower HSV threshold
        upper: Upper HSV threshold
        min_area: Minimum area value
    """
    cv2.setTrackbarPos("H_low", window, int(lower[0]))
    cv2.setTrackbarPos("S_low", window, int(lower[1]))
    cv2.setTrackbarPos("V_low", window, int(lower[2]))
    cv2.setTrackbarPos("H_high", window, int(upper[0]))
    cv2.setTrackbarPos("S_high", window, int(upper[1]))
    cv2.setTrackbarPos("V_high", window, int(upper[2]))
    cv2.setTrackbarPos("MinArea", window, min_area)

def print_controls():
    """Print keyboard controls to console"""
    print("\n" + "="*60)
    print("COLOR OBJECT TRACKER - CONTROLS")
    print("="*60)
    print("  'q' - Quit program")
    print("  's' - Save current HSV config to config.json")
    print("  'l' - Load HSV config from config.json")
    print("  'h' - Show this help message")
    print("="*60 + "\n")

def main(args):
    """
    Main program loop.
    
    Args:
        args: Command line arguments
    """
    # Print welcome message and controls
    print("\n🎥 Starting Color Object Tracker...")
    print_controls()
    
    # Initialize camera stream
    print(f"📹 Opening camera (source: {args.src})...")
    cap = CameraStream(src=args.src, width=DEFAULT_WIDTH).start()
    
    # Wait a moment for camera to initialize
    time.sleep(1.0)
    
    # Check if camera opened successfully
    test_frame = cap.read()
    if test_frame is None:
        print("✗ ERROR: Cannot read from camera!")
        print("  Try a different camera source: python main.py --src 1")
        print("  Or check camera permissions in System Preferences")
        return
    print("✓ Camera opened successfully")
    
    # Load preset or config file
    preset = None
    if args.color:
        preset = get_color_preset(args.color)
        if preset:
            print(f"✓ Loaded '{args.color}' color preset")
        else:
            print(f"✗ Unknown color preset: {args.color}")
    elif args.load_config:
        loaded = load_config(args.config_file)
        if loaded:
            preset = loaded
    
    # Create trackbar window
    create_hsv_trackbars(preset=preset)
    
    # Initialize tracker
    ct = CentroidTracker(max_distance=50)
    
    # FPS tracking variables
    fps_start_time = time.time()
    fps_counter = 0
    fps_display = 0
    
    print("✓ Starting main loop... (Press 'h' for help)\n")
    
    while True:
        # Read frame
        frame = cap.read()
        if frame is None:
            print("✗ Warning: Lost camera connection")
            break
        
        # Resize for performance
        frame = resize_frame(frame, width=DEFAULT_WIDTH)
        
        # Get current HSV thresholds from trackbars
        lower, upper, min_area = read_hsv_from_trackbars()
        
        # Apply color detection
        mask = hsv_mask(frame, lower, upper)
        mask = clean_mask(mask, kernel_size=5)
        contours = find_contours(mask, min_area=max(1, min_area))
        
        # Calculate centroids for tracking
        centroids = []
        for c in contours:
            M = cv2.moments(c)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                centroids.append(np.array([cx, cy]))
        
        # Update tracker
        tracked = ct.update(centroids)
        
        # Calculate FPS
        fps_counter += 1
        if (time.time() - fps_start_time) > 1:
            fps_display = fps_counter
            fps_counter = 0
            fps_start_time = time.time()
        
        # Visualize results
        out_frame = frame.copy()
        out_frame, boxes = draw_contours_and_boxes(out_frame, contours, color=(0, 255, 0))
        out_frame = draw_tracks(out_frame, tracked)
        
        # Draw info overlay
        draw_text(out_frame, f"Objects: {len(contours)}", org=(10, 20), color=(0, 255, 0))
        draw_text(out_frame, f"FPS: {fps_display}", org=(10, 50), color=(255, 255, 0))
        draw_text(out_frame, f"Press 'h' for help", org=(10, 80), color=(255, 255, 255), scale=0.5)
        
        # Show windows
        cv2.imshow("Mask", mask)
        cv2.imshow("Detection", out_frame)
        
        # Handle keyboard input
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            print("\n👋 Quitting...")
            break
        
        elif key == ord('s'):
            print("\n💾 Saving configuration...")
            save_config(lower, upper, min_area, args.config_file)
            print()
        
        elif key == ord('l'):
            print("\n📂 Loading configuration...")
            loaded = load_config(args.config_file)
            if loaded:
                lower_new, upper_new, min_area_new = loaded
                set_trackbar_values("Trackbars", lower_new, upper_new, min_area_new)
                print("✓ Trackbars updated with loaded config\n")
            else:
                print("✗ Could not load config\n")
        
        elif key == ord('h'):
            print_controls()
    
    # Cleanup
    cap.stop()
    cv2.destroyAllWindows()
    print("✓ Cleanup complete. Goodbye!\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description='Real-time color object tracker using HSV thresholding',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Basic usage with default camera
  python main.py --src 1            # Use external camera
  python main.py --color red        # Start with red preset
  python main.py --color green      # Start with green preset
  python main.py --load-config      # Load saved config.json
  
Color presets available: red, green, blue
        """
    )
    
    parser.add_argument(
        "--src", 
        type=int, 
        default=0, 
        help="Camera source index (default: 0)"
    )
    
    parser.add_argument(
        "--color", 
        type=str, 
        default=None,
        choices=['red', 'green', 'blue'],
        help="Use color preset (red, green, or blue)"
    )
    
    parser.add_argument(
        "--config-file",
        type=str,
        default="config.json",
        help="Config file path (default: config.json)"
    )
    
    parser.add_argument(
        "--load-config",
        action="store_true",
        help="Load HSV config from file on startup"
    )
    
    args = parser.parse_args()
    
    try:
        main(args)
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user (Ctrl+C)")
        cv2.destroyAllWindows()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        cv2.destroyAllWindows()
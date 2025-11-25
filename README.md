# 🎨 Real-Time Color Object Tracker

A computer vision project that detects and tracks colored objects in real-time using OpenCV and HSV color space filtering. Built with Python, featuring live HSV tuning, multi-object tracking, and persistent configuration.

![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)
![OpenCV](https://img.shields.io/badge/opencv-4.8+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

---

## 📸 Demo

### Detection Pipeline
![Raw Input](docs/screenshot_1_raw.png)
*Raw webcam input with colored object with HSV-based binary mask showing detected regions*

![Final Detection](docs/screenshot_2_detection.png)
*Real-time tracking with bounding boxes and persistent IDs*

---

## ✨ Features

- 🎯 **Real-time color detection** using HSV color space thresholding
- 🎚️ **Live trackbar controls** for interactive HSV range tuning
- 🔢 **Multi-object tracking** with persistent IDs across frames
- ⚡ **Performance optimized** with threaded camera capture (25-30 FPS)
- 💾 **Save/Load configurations** - preserve your perfect settings
- 🎨 **Color presets** for red, green, and blue objects
- 📊 **Real-time statistics** including FPS counter and object count
- 🧹 **Morphological filtering** to remove noise and false positives

---

## 📋 Requirements

- **Python**: 3.10 or higher
- **Operating System**: macOS, Linux, or Windows
- **Hardware**: Webcam or external camera
- **Dependencies**:
  - opencv-python (4.8+)
  - numpy (1.24+)

---

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/OoONANCY/RealTimeColorDetector.git
cd color-tracker
```

### 2. Create Virtual Environment
```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify Installation
```bash
python test_cases.py
```

Expected output:
```
==================================================
Running Tests...
==================================================
...
All tests passed! ✓
==================================================
```

---

## 🎮 Usage

### Basic Usage

```bash
python main.py
```

This will:
- Open your default webcam (camera 0)
- Create two windows: **Mask** (binary mask) and **Detection** (annotated video)
- Create a **Trackbars** window for HSV tuning

### Advanced Usage

```bash
# Use external camera
python main.py --src 1

# Start with red color preset
python main.py --color red

# Start with green color preset
python main.py --color green

# Start with blue color preset
python main.py --color blue

# Load saved configuration
python main.py --load-config

# Use custom config file
python main.py --config-file my_settings.json

# Combine options
python main.py --src 1 --color green
```

### View All Options
```bash
python main.py --help
```

---

## ⌨️ Keyboard Controls

| Key | Action |
|-----|--------|
| **q** | Quit the program |
| **s** | Save current HSV settings to `config.json` |
| **l** | Load HSV settings from `config.json` |
| **h** | Display help/controls in terminal |

---

## 🎨 Tuning HSV Color Ranges

### Understanding HSV

**HSV Color Space** separates color information from brightness:
- **Hue (H)**: 0-179 - The actual color (red, green, blue, etc.)
- **Saturation (S)**: 0-255 - Color intensity (0=gray, 255=vivid)
- **Value (V)**: 0-255 - Brightness (0=black, 255=bright)

### Starting Values for Common Colors

#### 🔴 Red Objects
```
H_low:  0    H_high: 10
S_low:  100  S_high: 255
V_low:  100  V_high: 255
MinArea: 500
```
*Note: Red wraps around the HSV wheel. You may need to detect 0-10 AND 160-179*

#### 🟢 Green Objects
```
H_low:  40   H_high: 80
S_low:  50   S_high: 255
V_low:  50   V_high: 255
MinArea: 500
```

#### 🔵 Blue Objects
```
H_low:  90   H_high: 130
S_low:  50   S_high: 255
V_low:  50   V_high: 255
MinArea: 500
```

### Step-by-Step Tuning Guide

1. **Hold your colored object** in front of the camera
2. **Look at the Mask window** - your object should appear WHITE
3. **Adjust H_low and H_high** to isolate the color hue
4. **Increase S_low** if you see too much background noise
5. **Increase V_low** if shadows are being detected
6. **Adjust MinArea** to filter out small noise spots
7. **Press 's'** to save your perfect settings!

### Tuning Tips

✅ **Good Detection:**
- Object is solid WHITE in mask window
- Minimal background noise
- Bounding box fits object snugly
- ID number stays consistent

❌ **Poor Detection:**
- Object has holes or gaps (increase morphology kernel)
- Too much background detected (increase S_low and V_low)
- Object not detected (widen H range or check lighting)
- Multiple small spots (increase MinArea)

---

## 🧪 Running Tests

### Unit Tests
```bash
python test_cases.py
```

This tests:
- ✅ No objects present (program doesn't crash)
- ✅ Multiple objects detection
- ✅ Small object filtering

### Manual Testing Checklist

Run `python main.py` and verify:

- [ ] Webcam opens successfully
- [ ] Trackbars adjust mask in real-time
- [ ] Object gets bounding box when detected
- [ ] ID persists when object moves
- [ ] New ID assigned when object removed and reintroduced
- [ ] FPS counter shows >20 FPS
- [ ] Press 's' saves config without errors
- [ ] Press 'l' loads config and updates trackbars
- [ ] Press 'q' quits cleanly

---

## 🔬 How It Works

### Detection Pipeline

```
1. Camera Capture (threaded)
   ↓
2. Frame Preprocessing (resize for speed)
   ↓
3. BGR → HSV Conversion
   ↓
4. Binary Mask (inRange thresholding)
   ↓
5. Morphological Operations (remove noise)
   ↓
6. Contour Detection
   ↓
7. Filter by Area (remove small noise)
   ↓
8. Calculate Centroids
   ↓
9. Centroid Tracking (match across frames)
   ↓
10. Visualization (boxes, IDs, stats)
```

### Why HSV?

**Problem with RGB/BGR:**
- Color and brightness are mixed
- Shadows affect all channels equally
- Hard to isolate specific colors

**HSV Solution:**
- **Hue** isolates pure color
- **Saturation** filters out grayish regions
- **Value** handles brightness separately
- More robust to lighting changes

### Tracking Algorithm

**Centroid Tracking:**
1. Calculate center point of each detected object
2. Match to previous frame using nearest-neighbor
3. Assign persistent ID if distance < threshold (50px)
4. Create new ID for unmatched objects
5. Drop IDs that disappear

---

## 🎓 Educational Value

### Computer Vision Concepts Demonstrated

- ✅ Color space conversion (BGR ↔ HSV)
- ✅ Image thresholding and masking
- ✅ Morphological operations (opening/closing)
- ✅ Contour detection and analysis
- ✅ Centroid calculation using moments
- ✅ Object tracking algorithms
- ✅ Real-time video processing
- ✅ Threading for performance optimization

### Skills Developed

- Python programming
- OpenCV library usage
- Algorithm implementation
- Performance optimization
- Modular code design
- Git version control
- Technical documentation
- Testing and debugging

---


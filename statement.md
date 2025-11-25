# **statement.md**

## **1. Problem Statement**

The goal of this project is to build a **Real-Time Color Detection and Tracking System** using a webcam.
The application should detect objects of a specific color (e.g., red) in real time, highlight them using bounding boxes, track their movement across frames, and provide basic analytics such as centroid position and movement direction.

The system uses computer vision techniques such as **color thresholding**, **contour detection**, **bounding box generation**, and **centroid tracking**, all implemented using **OpenCV**.

---

## **2. Scope of the Project**

This project focuses on implementing a simple, modular, and visually demonstrable application with the following scope:

* Only **one color** will be detected at a time (e.g., red).
* Detection is based on **HSV thresholding**.
* Tracking is implemented using **centroid-based tracking**.
* The system uses only a **webcam feed** (no file-based input).
* UI includes overlays like bounding boxes, labels, and trajectories.
* HSV values can be tuned using **trackbars**.
* No dataset, ML model, or training is required.
* No cloud or advanced GPU functions—only basic OpenCV.



---

## **3. Target Users**

This project is intended for:

* **Students learning computer vision**
  They can understand real-time processing concepts easily.

* **Researchers prototyping CV ideas**
  Allows quick testing of color-based segmentation.

* **Developers building robotics or IoT demos**
  Useful for object localization or gesture control.

* **Educators or workshop instructors**
  Perfect as a hands-on introduction to vision pipelines.

---

## **4. High-Level Features**

The application provides the following major features:

### ✔ **1. Real-Time Color Detection**

* Converts frames to HSV color space.
* Performs thresholding using lower and upper HSV bounds.
* Generates a binary mask for the selected color.

### ✔ **2. Contour Detection & Bounding Boxes**

* Detects contours of color-matched regions.
* Draws bounding boxes around detected objects.
* Displays centroid position.

### ✔ **3. Object Tracking**

* Tracks the centroids across frames.
* Draws motion paths or trajectories.
* Can detect movement direction (optional).

### ✔ **4. Adjustable HSV Range (Trackbars)**

* Users can tune HSV values live.
* Helps detect different lighting conditions.

### ✔ **5. Performance Optimizations**

* Frame resizing for smoother performance.
* FPS counter overlay.

### ✔ **6. Modular Code Structure**

* Separated into multiple files:

  * `color_detector.py`
  * `tracker.py`
  * `utils.py`
  * `main.py`


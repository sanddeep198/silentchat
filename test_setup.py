# test_setup.py
# ============================================================
# SILENTCHAT SETUP VERIFICATION
# Tests all required packages and built-in modules
# ============================================================

import sys

print("=" * 70)
print("SILENTCHAT PROJECT - SETUP VERIFICATION")
print("=" * 70)
print(f"Python Version: {sys.version}")
print(f"Python Location: {sys.executable}")
print("=" * 70)

success_count = 0
total_tests = 10  # Updated to include Tkinter and JSON tests

# ============================================================
# TEST 1: OpenCV (Camera & Image Processing)
# ============================================================
# Purpose: Access webcam, read video frames, display images
# Used in: All communication screens, gesture capture tools
# ============================================================
try:
    import cv2
    print("✓ OpenCV installed:", cv2.__version__)
    print("  → Provides: Camera access, image processing")
    success_count += 1
except ImportError as e:
    print("✗ OpenCV FAILED:", e)

# ============================================================
# TEST 2: MediaPipe (Hand Detection AI)
# ============================================================
# Purpose: Detect hands in images, extract 21 landmark points
# Used in: All gesture recognition features
# Key landmarks: fingertips, knuckles, wrist (x,y,z coordinates)
# ============================================================
try:
    import mediapipe as mp
    print("✓ MediaPipe installed:", mp.__version__)
    print("  → Provides: Hand detection, 21 landmark extraction")
    success_count += 1
except ImportError as e:
    print("✗ MediaPipe FAILED:", e)

# ============================================================
# TEST 3: NumPy (Numerical Arrays)
# ============================================================
# Purpose: Store landmark coordinates as arrays [x1,y1,z1,...x21,y21,z21]
# Used in: ML model input, data preprocessing
# ============================================================
try:
    import numpy as np
    print("✓ NumPy installed:", np.__version__)
    print("  → Provides: Array operations for landmark data")
    success_count += 1
except ImportError as e:
    print("✗ NumPy FAILED:", e)

# ============================================================
# TEST 4: Scikit-learn (Machine Learning)
# ============================================================
# Purpose: Random Forest classifier to recognize gestures
# Used in: Training models, predicting gestures from landmarks
# Document specifies: "MUST-HAVE for gesture classification"
# ============================================================
try:
    import sklearn
    from sklearn.ensemble import RandomForestClassifier
    print("✓ Scikit-learn installed:", sklearn.__version__)
    print("  → Provides: Random Forest classifier for gestures")
    success_count += 1
except ImportError as e:
    print("✗ Scikit-learn FAILED:", e)

# ============================================================
# TEST 5: Joblib (Model Persistence)
# ============================================================
# Purpose: Save trained ML models to disk, load them later
# Used in: Saving custom gesture models, loading basic model
# ============================================================
try:
    import joblib
    print("✓ Joblib installed:", joblib.__version__)
    print("  → Provides: Save/load ML models to disk")
    success_count += 1
except ImportError as e:
    print("✗ Joblib FAILED:", e)

# ============================================================
# TEST 6: Pillow/PIL (Picture Communication)
# ============================================================
# Purpose: Load picture images for picture communication mode
# Used in: Picture buttons, image gallery, custom pictures
# ============================================================
try:
    from PIL import Image
    import PIL
    print("✓ Pillow installed:", PIL.__version__)
    print("  → Provides: Load/display pictures for communication")
    success_count += 1
except ImportError as e:
    print("✗ Pillow FAILED:", e)

# ============================================================
# TEST 7: pyttsx3 (Offline Text-to-Speech)
# ============================================================
# Purpose: Convert text messages to spoken audio (offline)
# Used in: Speaking gesture messages, picture messages
# Document specifies: "MUST-HAVE - offline TTS"
# ============================================================
try:
    import pyttsx3
    engine = pyttsx3.init()
    print("✓ pyttsx3 installed and initialized")
    print("  → Provides: Offline text-to-speech audio output")
    success_count += 1
except Exception as e:
    print("✗ pyttsx3 FAILED:", e)
    print("  → Note: Some warnings are normal, check if it initialized")

# ============================================================
# TEST 8: Pygame (Emergency Alarm Sounds)
# ============================================================
# Purpose: Play emergency alarm, beep sounds
# Used in: Emergency system, audio feedback
# ============================================================
try:
    import pygame
    pygame.mixer.init()
    print("✓ Pygame installed:", pygame.__version__)
    print("  → Provides: Emergency alarm, sound effects")
    success_count += 1
except ImportError as e:
    print("✗ Pygame FAILED:", e)

# ============================================================
# TEST 9: Tkinter (User Interface) - BUILT-IN
# ============================================================
# Purpose: Create all GUI screens, buttons, windows
# Used in: EVERYTHING - all 15+ screens in your layout document
# Document specifies: "MUST-HAVE - offline, built-in, simple"
# ============================================================
try:
    import tkinter as tk
    from tkinter import ttk
    # Test if Tkinter actually works
    root = tk.Tk()
    root.withdraw()  # Don't show window
    root.destroy()
    print("✓ Tkinter available (built-in)")
    print("  → Provides: ALL UI screens, buttons, layouts")
    success_count += 1
except ImportError as e:
    print("✗ Tkinter FAILED:", e)
    print("  → CRITICAL: Your Python may lack Tkinter (rare issue)")

# ============================================================
# TEST 10: JSON (Data Storage) - BUILT-IN
# ============================================================
# Purpose: Save user profiles, gesture data, settings
# Used in: User accounts, custom gestures, app settings
# Document specifies: "Simple, human-readable, no database"
# ============================================================
try:
    import json
    # Test JSON functionality
    test_data = {"user": "test", "gestures": [1, 2, 3]}
    json_str = json.dumps(test_data)
    loaded = json.loads(json_str)
    print("✓ JSON available (built-in)")
    print("  → Provides: User data storage, settings files")
    success_count += 1
except Exception as e:
    print("✗ JSON FAILED:", e)

# ============================================================
# RESULTS SUMMARY
# ============================================================
print("=" * 70)
print(f"RESULTS: {success_count}/{total_tests} components working")
print("=" * 70)

if success_count == total_tests:
    print("✓✓✓ ALL TESTS PASSED! ✓✓✓")
    print("Your environment is ready for Phase 1: Camera Module")
else:
    print("✗✗✗ SOME TESTS FAILED ✗✗✗")
    print("Please fix failed components before proceeding")
    print("Share the error messages and I'll help you fix them")

# ============================================================
# BONUS: Quick Camera Hardware Test
# ============================================================
print("\n" + "=" * 70)
print("BONUS TEST: Camera Hardware")
print("=" * 70)
try:
    import cv2
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        ret, frame = cap.read()
        if ret:
            height, width, channels = frame.shape
            print(f"✓ Camera detected and working!")
            print(f"  → Resolution: {width}x{height}")
            print(f"  → Color channels: {channels}")
        else:
            print("✗ Camera opens but cannot read frames")
            print("  → Try: Close other apps using camera (Zoom, Skype)")
        cap.release()
    else:
        print("✗ Cannot access camera")
        print("  → Try: Check camera permissions in system settings")
        print("  → Try: Unplug/replug external webcam")
except Exception as e:
    print("✗ Camera test error:", e)

print("=" * 70)
print("SETUP VERIFICATION COMPLETE")
print("=" * 70)
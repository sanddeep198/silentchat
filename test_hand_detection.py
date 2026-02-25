# test_hand_detection.py
# ============================================================
# HAND DETECTION TEST
# ============================================================
# This tests if MediaPipe can detect your hand and extract landmarks.
# You should see green dots and lines drawn on your hand.
# ============================================================

import cv2
import numpy as np
from utils.camera import CameraHandler
from utils.hand_detector import HandDetector

print("=" * 60)
print("HAND DETECTION TEST")
print("=" * 60)

# Step 1: Initialize camera and hand detector
print("\n[1] Initializing camera and hand detector...")
camera = CameraHandler(flip_horizontal=True)
detector = HandDetector(
    static_image_mode=False,  # Video mode for real-time
    max_num_hands=1,          # Detect only one hand
    min_detection_confidence=0.5,  # 50% confidence threshold
    min_tracking_confidence=0.5
)

# Step 2: Start camera
print("\n[2] Starting camera...")
if not camera.start_camera():
    print("✗ Failed to start camera")
    exit(1)

print("✓ Camera started")

# Step 3: Detection loop
print("\n[3] Starting hand detection...")
print("=" * 60)
print("INSTRUCTIONS:")
print("  - Hold your RIGHT hand in front of camera")
print("  - You should see GREEN dots and lines on your hand")
print("  - Try different hand positions")
print("  - Press 'q' to quit")
print("  - Press 'i' to see landmark info")
print("=" * 60)

window_name = "SilentChat - Hand Detection Test"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, 640, 480)

frame_count = 0
detection_count = 0
show_info = False  # Toggle for showing landmark details

while True:
    # Get frame from camera
    success, frame = camera.get_frame()
    if not success:
        print("✗ Failed to get frame")
        break
    
    frame_count += 1
    
    # Detect hands in this frame
    detected, landmarks, annotated_frame = detector.detect_hands(frame)
    
    if detected:
        detection_count += 1
        
        # Add detection info overlay
        cv2.putText(annotated_frame, "HAND DETECTED", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Get landmark array (for ML model later)
        landmark_array = detector.get_landmark_array()
        cv2.putText(annotated_frame, f"Landmarks: {landmark_array.shape}", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Show sample landmark values if 'i' pressed
        if show_info and landmarks:
            # Show wrist position (landmark 0)
            wrist = landmarks[0]
            cv2.putText(annotated_frame, 
                       f"Wrist: x={wrist['x']:.2f} y={wrist['y']:.2f}", 
                       (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
            
            # Show thumb tip position (landmark 4)
            thumb = landmarks[4]
            cv2.putText(annotated_frame, 
                       f"Thumb: x={thumb['x']:.2f} y={thumb['y']:.2f}", 
                       (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
            
            # Show index finger tip position (landmark 8)
            index = landmarks[8]
            cv2.putText(annotated_frame, 
                       f"Index: x={index['x']:.2f} y={index['y']:.2f}", 
                       (10, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
    else:
        # No hand detected
        cv2.putText(annotated_frame, "NO HAND DETECTED", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        cv2.putText(annotated_frame, "Hold hand in front of camera", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Show detection statistics
    if frame_count > 0:
        detection_rate = (detection_count / frame_count) * 100
        cv2.putText(annotated_frame, f"Detection rate: {detection_rate:.1f}%", 
                   (10, 450), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Show controls
    cv2.putText(annotated_frame, "q=quit | i=toggle info", 
               (400, 450), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
    
    # Display frame
    cv2.imshow(window_name, annotated_frame)
    
    # Handle key presses
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        print(f"\n[QUIT] Test ended")
        break
    elif key == ord('i'):
        show_info = not show_info
        print(f"[INFO] Landmark info: {'ON' if show_info else 'OFF'}")
    
    # Check window close button
    if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
        print(f"\n[QUIT] Window closed")
        break

# Step 4: Cleanup
print("\n[4] Cleaning up...")
camera.stop_camera()
detector.close()
cv2.destroyAllWindows()

# Step 5: Show results
print("\n" + "=" * 60)
print("✓ HAND DETECTION TEST COMPLETED")
print("=" * 60)
print(f"Total frames: {frame_count}")
print(f"Hands detected: {detection_count}")
if frame_count > 0:
    print(f"Detection rate: {(detection_count/frame_count)*100:.1f}%")
print("\nWhat we learned:")
print("  - MediaPipe can detect hands in real-time")
print("  - 21 landmarks extracted per hand")
print("  - Landmark array shape: (63,) for ML model")
print("\nReady for Phase 3: Gesture Data Collection")
# test_gesture_with_audio.py - FIXED VERSION
# ============================================================
# FIXES:
# 1. Non-blocking audio (uses threading)
# 2. Clear confirmation logic
# 3. Better visual feedback
# ============================================================

import cv2
import joblib
import time
import threading
from utils.camera import CameraHandler
from utils.hand_detector import HandDetector
from utils.audio import AudioManager

print("=" * 70)
print("GESTURE RECOGNITION WITH AUDIO - FIXED VERSION")
print("=" * 70)

# Load model
print("\nLoading model...")
model_data = joblib.load('models/gesture_models/basic_model.pkl')
model = model_data['model']
gestures = model_data['gestures']
print(f"✓ Model loaded (Accuracy: {model_data['accuracy'] * 100:.1f}%)")

# Initialize systems
camera = CameraHandler(flip_horizontal=True)
detector = HandDetector(min_detection_confidence=0.7)
audio = AudioManager()

if not camera.start_camera():
    print("✗ Failed to start camera")
    exit(1)

print("\n" + "=" * 70)
print("HOW IT WORKS:")
print("  1. Show gesture clearly")
print("  2. Hold steady for 1.5 seconds")
print("  3. Wait for 'CONFIRMED!' on screen")
print("  4. Computer will speak")
print("  5. Change to next gesture")
print("\nConfirmation requirements:")
print("  - Confidence must be ≥ 70%")
print("  - Must hold for full 1.5 seconds")
print("  - Same gesture throughout hold period")
print("\nPress 'q' to quit")
print("=" * 70)

window_name = "Gesture + Audio Test"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, 900, 700)

# Tracking variables
current_gesture = None
gesture_start_time = None
last_spoken_gesture = None
speaking_in_progress = False

# Configuration
HOLD_TIME = 1.5
CONFIDENCE_THRESHOLD = 70

def speak_async(gesture_name):
    """Speak in background thread to avoid blocking."""
    global speaking_in_progress
    speaking_in_progress = True
    audio.speak_gesture(gesture_name, wait=True)
    speaking_in_progress = False

frame_count = 0

while True:
    success, frame = camera.get_frame()
    if not success:
        break
    
    frame_count += 1
    detected, landmarks, annotated = detector.detect_hands(frame)
    
    if detected:
        landmark_array = detector.get_landmark_array()
        
        # Predict
        prediction = model.predict([landmark_array])[0]
        confidence = model.predict_proba([landmark_array]).max() * 100
        
        # Reset if gesture changed
        if prediction != current_gesture:
            current_gesture = prediction
            gesture_start_time = time.time()
            print(f"\n[New gesture detected: {prediction}]")
        
        # Calculate hold duration
        hold_duration = time.time() - gesture_start_time if gesture_start_time else 0
        hold_progress = min((hold_duration / HOLD_TIME) * 100, 100)
        
        # Check confirmation criteria
        confidence_ok = confidence >= CONFIDENCE_THRESHOLD
        hold_ok = hold_duration >= HOLD_TIME
        not_spoken = prediction != last_spoken_gesture
        
        is_confirmed = confidence_ok and hold_ok and not_spoken
        
        # Color coding
        if is_confirmed:
            main_color = (0, 255, 0)  # Green - confirmed
        elif confidence_ok:
            main_color = (255, 255, 0)  # Yellow - good confidence, keep holding
        else:
            main_color = (0, 165, 255)  # Orange - low confidence
        
        # Display prediction
        cv2.putText(annotated, f"Gesture: {prediction}", (20, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, main_color, 3)
        
        # Display confidence
        conf_text = f"Confidence: {confidence:.1f}%"
        conf_color = (0, 255, 0) if confidence_ok else (0, 165, 255)
        cv2.putText(annotated, conf_text, (20, 120),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, conf_color, 2)
        
        # Display hold progress bar
        bar_width = 400
        bar_height = 30
        bar_x = 20
        bar_y = 150
        
        # Background bar
        cv2.rectangle(annotated, (bar_x, bar_y), 
                     (bar_x + bar_width, bar_y + bar_height),
                     (100, 100, 100), -1)
        
        # Progress bar
        progress_width = int((hold_progress / 100) * bar_width)
        bar_color = (0, 255, 0) if hold_ok else (255, 255, 0)
        cv2.rectangle(annotated, (bar_x, bar_y),
                     (bar_x + progress_width, bar_y + bar_height),
                     bar_color, -1)
        
        # Progress text
        cv2.putText(annotated, f"Hold: {hold_progress:.0f}%", (bar_x + 5, bar_y + 22),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Confirmation status
        if is_confirmed and not speaking_in_progress:
            cv2.putText(annotated, "CONFIRMED! SPEAKING...", (20, 230),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
            
            # Speak in background
            if not speaking_in_progress:
                thread = threading.Thread(target=speak_async, args=(prediction,))
                thread.start()
                last_spoken_gesture = prediction
                print(f"✓ Confirmed: {prediction} → Speaking: {audio.gesture_messages[prediction]}")
        
        elif speaking_in_progress:
            cv2.putText(annotated, "SPEAKING...", (20, 230),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
        
        elif not confidence_ok:
            cv2.putText(annotated, "LOW CONFIDENCE - adjust hand", (20, 230),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)
        
        elif not hold_ok:
            cv2.putText(annotated, "HOLD STEADY...", (20, 230),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 0), 2)
        
        # Requirements checklist
        y_offset = 300
        cv2.putText(annotated, "Requirements:", (20, y_offset),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        check_conf = "✓" if confidence_ok else "✗"
        check_hold = "✓" if hold_ok else "✗"
        check_new = "✓" if not_spoken else "✗"
        
        cv2.putText(annotated, f"{check_conf} Confidence ≥ 70%", (20, y_offset + 35),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, conf_color, 1)
        cv2.putText(annotated, f"{check_hold} Hold ≥ 1.5 sec", (20, y_offset + 65),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, bar_color, 1)
        cv2.putText(annotated, f"{check_new} New gesture", (20, y_offset + 95),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
    else:
        # No hand detected
        cv2.putText(frame, "NO HAND DETECTED", (20, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
        cv2.putText(frame, "Show hand clearly in frame", (20, 120),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        annotated = frame
        
        # Reset
        current_gesture = None
        gesture_start_time = None
        last_spoken_gesture = None
    
    # Instructions at bottom
    cv2.putText(annotated, "Press 'q' to quit | 'r' to reset last gesture", 
               (20, 650), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
    
    cv2.imshow(window_name, annotated)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('r'):
        last_spoken_gesture = None
        print("[Reset - can speak last gesture again]")
    
    if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
        break

# Cleanup
camera.stop_camera()
detector.close()
audio.cleanup()
cv2.destroyAllWindows()

print("\n✓ Test complete")
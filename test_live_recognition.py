# test_live_recognition.py
# ============================================================
# TEST TRAINED MODEL WITH LIVE CAMERA
# ============================================================

import cv2
import joblib
import numpy as np
from utils.camera import CameraHandler
from utils.hand_detector import HandDetector

print("=" * 70)
print("LIVE GESTURE RECOGNITION TEST")
print("=" * 70)

# Load trained model
print("\nLoading trained model...")
model_data = joblib.load('models/gesture_models/basic_model.pkl')
model = model_data['model']
gestures = model_data['gestures']
accuracy = model_data['accuracy']

print(f"✓ Model loaded (Accuracy: {accuracy * 100:.1f}%)")
print(f"  Recognizes: {', '.join(gestures)}")

# Initialize camera and detector
camera = CameraHandler(flip_horizontal=True)
detector = HandDetector(min_detection_confidence=0.7)

if not camera.start_camera():
    print("✗ Failed to start camera")
    exit(1)

print("\n" + "=" * 70)
print("INSTRUCTIONS:")
print("  - Perform any of the 9 gestures")
print("  - Model will predict and show confidence")
print("  - Press 'q' to quit")
print("=" * 70)

window_name = "Live Gesture Recognition"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, 800, 600)

while True:
    success, frame = camera.get_frame()
    if not success:
        break
    
    # Detect hand
    detected, landmarks, annotated = detector.detect_hands(frame)
    
    if detected:
        # Get landmark array
        landmark_array = detector.get_landmark_array()
        
        # Predict gesture
        prediction = model.predict([landmark_array])[0]
        confidence = model.predict_proba([landmark_array]).max() * 100
        
        # Display prediction
        color = (0, 255, 0) if confidence > 70 else (0, 255, 255)
        
        cv2.putText(annotated, f"Gesture: {prediction}", (20, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
        cv2.putText(annotated, f"Confidence: {confidence:.1f}%", (20, 100),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        
        if confidence < 70:
            cv2.putText(annotated, "Low confidence - adjust gesture", (20, 150),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 165, 255), 2)
    else:
        cv2.putText(frame, "No hand detected", (20, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        annotated = frame
    
    cv2.imshow(window_name, annotated)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    
    if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
        break

camera.stop_camera()
detector.close()
cv2.destroyAllWindows()

print("\n✓ Test complete")
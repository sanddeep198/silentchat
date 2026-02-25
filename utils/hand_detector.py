# utils/hand_detector.py
# ============================================================
# HAND DETECTION MODULE USING MEDIAPIPE
# ============================================================
# Purpose: Detect hands in camera frames and extract 21 landmarks
#
# Key Responsibilities:
# 1. Initialize MediaPipe Hands model
# 2. Process frames to detect hands
# 3. Extract 21 landmark coordinates (x, y, z)
# 4. Draw landmarks on frames for visualization
# 5. Convert landmarks to flat array for ML model
#
# Used By: All gesture recognition features
# ============================================================

import cv2
import mediapipe as mp
import numpy as np


class HandDetector:
    """
    Detects hands using Google's MediaPipe and extracts landmark coordinates.
    
    Think of this as a "hand finder" - it looks at images and tells you
    where the hand is and what shape it's making.
    """
    
    def __init__(self, 
                 static_image_mode=False,
                 max_num_hands=1,
                 min_detection_confidence=0.5,
                 min_tracking_confidence=0.5):
        """
        Initialize the hand detector with MediaPipe.
        
        Parameters:
        -----------
        static_image_mode : bool
            False = video mode (faster, tracks hands between frames)
            True = image mode (slower, detects from scratch each frame)
            For real-time video, use False
        
        max_num_hands : int
            Maximum number of hands to detect (1 or 2)
            For SilentChat, we use 1 (single hand gestures)
        
        min_detection_confidence : float (0.0 to 1.0)
            Minimum confidence for hand detection (default 0.5 = 50%)
            Lower = detects hands more easily (but more false positives)
            Higher = only detects clear hands (but might miss some)
        
        min_tracking_confidence : float (0.0 to 1.0)
            Minimum confidence for tracking hands between frames
            Only used when static_image_mode=False
        """
        # Initialize MediaPipe Hands solution
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils  # For drawing landmarks
        self.mp_drawing_styles = mp.solutions.drawing_styles  # For landmark colors
        
        # Create the hands detector object
        self.hands = self.mp_hands.Hands(
            static_image_mode=static_image_mode,
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        
        # Store detection results from last frame
        self.results = None
        self.landmarks = None  # Will store 21 landmark coordinates
        
        print("[HandDetector] Initialized")
        print(f"  - Mode: {'Image' if static_image_mode else 'Video (tracking)'}")
        print(f"  - Max hands: {max_num_hands}")
        print(f"  - Detection confidence: {min_detection_confidence}")
    
    
    def detect_hands(self, frame):
        """
        Detect hands in a frame and extract landmarks.
        
        Parameters:
        -----------
        frame : numpy array
            The image from camera (BGR format from OpenCV)
        
        Returns:
        --------
        tuple : (hand_detected, landmarks, annotated_frame)
            hand_detected : bool - True if at least one hand found
            landmarks : list or None - 21 landmark coordinates if detected
            annotated_frame : numpy array - frame with landmarks drawn on it
        
        Example:
        --------
        detector = HandDetector()
        success, frame = camera.get_frame()
        detected, landmarks, annotated = detector.detect_hands(frame)
        if detected:
            print(f"Hand found! Wrist at: {landmarks[0]}")
        """
        # MediaPipe requires RGB format, OpenCV gives BGR
        # So we convert: BGR → RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame with MediaPipe
        # This is where the AI magic happens - it finds hands!
        self.results = self.hands.process(frame_rgb)
        
        # Make a copy of frame to draw on (keeps original frame clean)
        annotated_frame = frame.copy()

        if self.results.multi_hand_landmarks:
            # Use first detected hand
            hand_landmarks = self.results.multi_hand_landmarks[0]
            
            self.landmarks = []
            for landmark in hand_landmarks.landmark:
                self.landmarks.append({
                    'x': landmark.x,
                    'y': landmark.y,
                    'z': landmark.z
                })
            
            self.mp_drawing.draw_landmarks(
                annotated_frame,
                hand_landmarks,
                self.mp_hands.HAND_CONNECTIONS,
                self.mp_drawing_styles.get_default_hand_landmarks_style(),
                self.mp_drawing_styles.get_default_hand_connections_style()
            )
            
            # Draw second hand if present
            if len(self.results.multi_hand_landmarks) > 1:
                second_hand = self.results.multi_hand_landmarks[1]
                self.mp_drawing.draw_landmarks(
                    annotated_frame,
                    second_hand,
                    self.mp_hands.HAND_CONNECTIONS,
                    self.mp_drawing_styles.get_default_hand_landmarks_style(),
                    self.mp_drawing_styles.get_default_hand_connections_style()
                )
            
            return True, self.landmarks, annotated_frame
    
        
        else:
            # No hands detected in this frame
            self.landmarks = None
            return False, None, annotated_frame
    
    
    def get_landmark_array(self):
        """
        Convert landmarks to a flat numpy array for ML model.
        
        Returns:
        --------
        numpy array or None : 
            Shape (63,) = [x0, y0, z0, x1, y1, z1, ..., x20, y20, z20]
            None if no landmarks available
        
        Why flat array?
        ---------------
        Machine learning models need data in specific format:
        - Scikit-learn expects 1D array of numbers
        - We have 21 landmarks × 3 coordinates = 63 numbers total
        
        Example:
        --------
        detector = HandDetector()
        detected, _, _ = detector.detect_hands(frame)
        if detected:
            array = detector.get_landmark_array()
            print(array.shape)  # Output: (63,)
            # Now you can feed this to ML model for gesture recognition
        """
        if self.landmarks is None:
            return None
        
        # Flatten landmarks into single array
        # [x0, y0, z0, x1, y1, z1, x2, y2, z2, ...]
        flat_array = []
        for landmark in self.landmarks:
            flat_array.extend([landmark['x'], landmark['y'], landmark['z']])
        
        # Convert to numpy array (required by scikit-learn)
        return np.array(flat_array, dtype=np.float32)
    
    
    def get_landmark_position(self, landmark_id, frame_width, frame_height):
        """
        Get pixel position of a specific landmark.
        
        Parameters:
        -----------
        landmark_id : int
            Which landmark (0-20)
            0 = wrist, 4 = thumb tip, 8 = index tip, etc.
        frame_width : int
            Width of frame in pixels
        frame_height : int
            Height of frame in pixels
        
        Returns:
        --------
        tuple or None : (x_pixel, y_pixel) or None if no hand
        
        Why pixel position?
        -------------------
        Landmarks are normalized (0.0 to 1.0), but sometimes we need
        actual pixel positions for drawing or checking positions.
        
        Example:
        --------
        # Get thumb tip position in pixels
        thumb_x, thumb_y = detector.get_landmark_position(4, 640, 480)
        # Draw circle at thumb tip
        cv2.circle(frame, (thumb_x, thumb_y), 10, (0, 255, 0), -1)
        """
        if self.landmarks is None or landmark_id >= len(self.landmarks):
            return None
        
        landmark = self.landmarks[landmark_id]
        
        # Convert normalized coordinates to pixel coordinates
        # landmark.x is 0.0 to 1.0, multiply by width to get pixels
        x_pixel = int(landmark['x'] * frame_width)
        y_pixel = int(landmark['y'] * frame_height)
        
        return (x_pixel, y_pixel)
    
    
    def is_hand_detected(self):
        """
        Simple check if hand is currently detected.
        
        Returns:
        --------
        bool : True if hand detected in last processed frame
        """
        return self.landmarks is not None
    
    
    def close(self):
        """
        Clean up MediaPipe resources.
        
        Call this when done using hand detector to free memory.
        """
        if self.hands:
            self.hands.close()
            print("[HandDetector] Closed and resources released")
    
    


# ============================================================
# LANDMARK REFERENCE (for your understanding)
# ============================================================
# ID | Name            | Description
# ---|-----------------|----------------------------------
# 0  | WRIST           | Base of hand
# 1  | THUMB_CMC       | Thumb base joint
# 2  | THUMB_MCP       | Thumb middle joint
# 3  | THUMB_IP        | Thumb knuckle
# 4  | THUMB_TIP       | Thumb tip
# 5  | INDEX_FINGER_MCP| Index finger base
# 6  | INDEX_FINGER_PIP| Index finger middle joint
# 7  | INDEX_FINGER_DIP| Index finger knuckle
# 8  | INDEX_FINGER_TIP| Index finger tip
# 9  | MIDDLE_FINGER_MCP| Middle finger base
# 10 | MIDDLE_FINGER_PIP| Middle finger middle joint
# 11 | MIDDLE_FINGER_DIP| Middle finger knuckle
# 12 | MIDDLE_FINGER_TIP| Middle finger tip
# 13 | RING_FINGER_MCP | Ring finger base
# 14 | RING_FINGER_PIP | Ring finger middle joint
# 15 | RING_FINGER_DIP | Ring finger knuckle
# 16 | RING_FINGER_TIP | Ring finger tip
# 17 | PINKY_MCP       | Pinky base
# 18 | PINKY_PIP       | Pinky middle joint
# 19 | PINKY_DIP       | Pinky knuckle
# 20 | PINKY_TIP       | Pinky tip
# ============================================================


if __name__ == "__main__":
    """Test hand detector when running: python utils/hand_detector.py"""
    print("Testing HandDetector...")
    print("This will open camera and detect your hand")
    print("Hold up your hand to see green landmarks appear")
    
    from camera import CameraHandler
    
    camera = CameraHandler()
    detector = HandDetector()
    
    if camera.start_camera():
        print("Camera started. Show your hand!")
        print("Press 'q' to quit")
        
        while True:
            success, frame = camera.get_frame()
            if not success:
                break
            
            # Detect hands in frame
            detected, landmarks, annotated = detector.detect_hands(frame)
            
            # Add text showing detection status
            if detected:
                cv2.putText(annotated, "HAND DETECTED", (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                # Get landmark array
                array = detector.get_landmark_array()
                cv2.putText(annotated, f"Landmarks: {array.shape}", (10, 60),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            else:
                cv2.putText(annotated, "NO HAND DETECTED", (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            
            cv2.imshow('Hand Detection Test', annotated)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        camera.stop_camera()
        detector.close()
        cv2.destroyAllWindows()
    
# utils/hand_normalizer.py

# ============================================================
# HAND NORMALIZER - Adapt landmarks to user's hand preference
# ============================================================
# 
# Normalizes landmarks based on:
# - Dominant hand (Left/Right/Both)
# - Hand size and position
# - Calibration data
#
# Ensures consistent recognition regardless of hand position/size
# ============================================================

import numpy as np

class HandNormalizer:
    """
    Normalize hand landmarks for consistent recognition.
    
    Adapts to user's dominant hand choice:
    - LEFT: Mirrors right-hand landmarks
    - RIGHT: Uses landmarks as-is
    - BOTH: Accepts both orientations
    """
    
    def __init__(self, dominant_hand='Right', calibration_samples=None):
        """
        Initialize normalizer.
        
        Parameters
        ----------
        dominant_hand : str
            'Left', 'Right', or 'Both'
        calibration_samples : list
            User's hand calibration samples (for size normalization)
        """
        self.dominant_hand = dominant_hand
        self.calibration_samples = calibration_samples or []
        
        # Calculate hand characteristics from calibration
        self.hand_size_mean = None
        self.hand_position_mean = None
        self.hand_size_std = None
        
        if self.calibration_samples:
            self._analyze_calibration()
        
        print(f"[HandNormalizer] Initialized for {dominant_hand} hand")
    
    def _analyze_calibration(self):
        """Analyze calibration samples for hand characteristics."""
        if not self.calibration_samples:
            return
        
        print("[HandNormalizer] Analyzing calibration data...")
        
        hand_sizes = []
        hand_positions = []
        
        for sample in self.calibration_samples:
            if len(sample) < 63:
                continue
            
            # Reshape to landmarks (21 points × 3 coordinates)
            landmarks = np.array(sample).reshape(21, 3)
            
            # Calculate hand size (distance from wrist to fingertips)
            wrist = landmarks[0]  # Wrist
            fingertips = landmarks[[4, 8, 12, 16, 20]]  # All fingertips
            
            distances = np.linalg.norm(fingertips - wrist, axis=1)
            hand_size = np.mean(distances)
            hand_sizes.append(hand_size)
            
            # Calculate hand position (centroid)
            position = np.mean(landmarks, axis=0)
            hand_positions.append(position)
        
        if hand_sizes:
            self.hand_size_mean = np.mean(hand_sizes)
            self.hand_size_std = np.std(hand_sizes)
            
            print(f"[HandNormalizer] Hand size mean: {self.hand_size_mean:.4f}")
            print(f"[HandNormalizer] Hand size std: {self.hand_size_std:.4f}")
        
        if hand_positions:
            self.hand_position_mean = np.mean(hand_positions, axis=0)
            print(f"[HandNormalizer] Hand position: {self.hand_position_mean}")
    
    def normalize(self, landmark_array):
        """
        Normalize landmarks based on user's hand preference.
        
        Parameters
        ----------
        landmark_array : np.array or list
            63-element array: [x0,y0,z0, x1,y1,z1, ..., x20,y20,z20]
        
        Returns
        -------
        np.array
            Normalized landmarks
        """
        if isinstance(landmark_array, list):
            landmark_array = np.array(landmark_array, dtype=np.float32)
        
        # Reshape to landmarks
        landmarks = landmark_array.reshape(21, 3)
        
        # Apply hand-specific normalization
        if self.dominant_hand.lower() == 'left':
            landmarks = self._mirror_landmarks(landmarks)
        elif self.dominant_hand.lower() == 'right':
            pass  # Use as-is
        elif self.dominant_hand.lower() == 'both':
            # Accept both - no modification needed
            pass
        
        # Apply size normalization if calibration available
        if self.hand_size_mean is not None:
            landmarks = self._normalize_size(landmarks)
        
        # Apply position normalization
        landmarks = self._normalize_position(landmarks)
        
        # Flatten back to 63-element array
        return landmarks.flatten().astype(np.float32)
    
    def _mirror_landmarks(self, landmarks):
        """
        Mirror landmarks for left-hand users.
        
        Left hand X-coordinates are reversed for consistency.
        """
        mirrored = landmarks.copy()
        
        # Flip X-axis (mirror horizontally)
        mirrored[:, 0] = 1.0 - mirrored[:, 0]
        
        # Swap left and right hand landmarks
        # Mediapipe assumes right hand, so we swap for left hand users
        right_indices = [1, 2, 3, 4, 5, 6, 7, 8]  # Right side
        left_indices = [17, 18, 19, 20, 9, 10, 11, 12, 13, 14, 15, 16]  # Left side
        
        # For complete mirror, reverse the whole hand
        mirrored_copy = mirrored.copy()
        
        # Actually, MediaPipe landmarks are already symmetric
        # Just flip X-axis is enough
        
        return mirrored
    
    def _normalize_size(self, landmarks):
        """Normalize hand size to mean."""
        if self.hand_size_mean is None or self.hand_size_mean == 0:
            return landmarks
        
        # Get current hand size
        wrist = landmarks[0]
        fingertips = landmarks[[4, 8, 12, 16, 20]]
        
        distances = np.linalg.norm(fingertips - wrist, axis=1)
        current_size = np.mean(distances)
        
        if current_size == 0:
            return landmarks
        
        # Scale to match calibration size
        scale_factor = self.hand_size_mean / current_size
        
        # Apply scaling around wrist
        scaled = landmarks.copy()
        for i in range(len(scaled)):
            if i != 0:  # Don't move wrist
                offset = scaled[i] - wrist
                scaled[i] = wrist + offset * scale_factor
        
        return scaled
    
    def _normalize_position(self, landmarks):
        """Normalize hand position (center around wrist)."""
        # Use wrist as reference point
        wrist = landmarks[0]
        
        # Normalize so wrist is at origin
        normalized = landmarks.copy()
        for i in range(len(normalized)):
            normalized[i] = normalized[i] - wrist
        
        return normalized
    
    def get_hand_info(self):
        """Get information about hand configuration."""
        return {
            'dominant_hand': self.dominant_hand,
            'hand_size_mean': self.hand_size_mean,
            'hand_size_std': self.hand_size_std,
            'calibration_samples_count': len(self.calibration_samples)
        }



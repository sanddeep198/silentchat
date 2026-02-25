# utils/camera.py
# ============================================================
# CAMERA HANDLER MODULE - FIXED VERSION
# ============================================================
# Changes from previous version:
# 1. Added frame flipping to fix mirror effect
# 2. Better resource management
# ============================================================

import cv2
import numpy as np


class CameraHandler:
    """
    Handles all webcam operations for SilentChat.
    """
    
    def __init__(self, camera_index=0, width=640, height=480, flip_horizontal=True):
        """
        Initialize the camera handler.
        
        Parameters:
        -----------
        camera_index : int
            Which camera to use (0 = default/built-in camera)
        width : int
            Desired frame width in pixels
        height : int
            Desired frame height in pixels
        flip_horizontal : bool
            If True, flips image horizontally (fixes mirror effect)
            Set to True for natural view (like looking through camera)
            Set to False for mirror view (like looking in mirror)
        """
        self.camera_index = camera_index
        self.width = width
        self.height = height
        self.flip_horizontal = flip_horizontal  # NEW: Control flip behavior
        self.cap = None
        self.is_running = False
        
        print(f"[CameraHandler] Initialized for camera {camera_index} at {width}x{height}")
        print(f"[CameraHandler] Horizontal flip: {'ON (natural view)' if flip_horizontal else 'OFF (mirror view)'}")
    
    
    def start_camera(self):
        """Opens the camera and prepares it for capturing frames."""
        try:
            self.cap = cv2.VideoCapture(self.camera_index)
            
            if not self.cap.isOpened():
                print(f"[CameraHandler] ERROR: Cannot open camera {self.camera_index}")
                return False
            
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
            
            actual_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            actual_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
            print(f"[CameraHandler] Camera started successfully")
            print(f"[CameraHandler] Resolution: {actual_width}x{actual_height}")
            
            self.is_running = True
            return True
            
        except Exception as e:
            print(f"[CameraHandler] ERROR during camera start: {e}")
            return False
    
    
    def stop_camera(self):
        """Closes the camera and releases hardware resources."""
        if self.cap is not None:
            self.cap.release()
            self.cap = None
            self.is_running = False
            print("[CameraHandler] Camera stopped and released")
    
    
    def get_frame(self):
        """
        Captures one frame from the camera.
        
        Returns:
        --------
        tuple : (success, frame)
            frame is already flipped if flip_horizontal=True
        """
        if not self.is_running or self.cap is None:
            return False, None
        
        try:
            ret, frame = self.cap.read()
            
            if not ret:
                return False, None
            
            # NEW: Flip frame horizontally if enabled
            # cv2.flip(frame, 1) means flip around vertical axis
            # This makes right hand appear on right side (natural view)
            if self.flip_horizontal:
                frame = cv2.flip(frame, 1)
            
            return True, frame
            
        except Exception as e:
            print(f"[CameraHandler] ERROR reading frame: {e}")
            return False, None
    
    
    def is_camera_available(self):
        """Checks if camera is currently working."""
        return self.is_running and self.cap is not None and self.cap.isOpened()
    
    
    def get_camera_info(self):
        """Gets detailed information about the camera."""
        if not self.is_camera_available():
            return None
        
        try:
            info = {
                'width': int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
                'height': int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
                'fps': int(self.cap.get(cv2.CAP_PROP_FPS)),
                'brightness': int(self.cap.get(cv2.CAP_PROP_BRIGHTNESS)),
                'is_running': self.is_running,
                'flip_enabled': self.flip_horizontal  # NEW: Include flip status
            }
            return info
        except Exception as e:
            print(f"[CameraHandler] ERROR getting camera info: {e}")
            return None


if __name__ == "__main__":
    """Quick test when running: python utils/camera.py"""
    print("Testing CameraHandler with fixes...")
    
    camera = CameraHandler(flip_horizontal=True)  # Natural view enabled
    
    if camera.start_camera():
        print("Camera started! Window should show natural (non-mirror) view")
        print("Press 'q' to quit")
        
        while True:
            success, frame = camera.get_frame()
            
            if success:
                cv2.imshow('Camera Test - Fixed', frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
        
        camera.stop_camera()
        cv2.destroyAllWindows()
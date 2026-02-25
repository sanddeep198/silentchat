# tools/collect_gestures_flexible.py
# ============================================================
# FLEXIBLE GESTURE COLLECTION - USER CHOICE
# ============================================================
# Features:
# - Choose any gesture to train
# - Resume incomplete gestures
# - Specify custom sample count
# - Skip/quit anytime
# ============================================================

import cv2
import json
import os
import time
from datetime import datetime
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.camera import CameraHandler
from utils.hand_detector import HandDetector


class FlexibleGestureCollector:
    """Flexible gesture collection with user control."""
    
    def __init__(self):
        """Initialize collector."""
        self.gestures = {
            "1": {"name": "HELP", "instruction": "Thumb + pinky extended, other fingers curled"},
            "2": {"name": "YES", "instruction": "Thumbs up - fist with thumb straight up"},
            "3": {"name": "NO", "instruction": "Thumbs down - fist with thumb straight down"},
            "4": {"name": "PAIN", "instruction": "Tight closed fist, all fingers curled"},
            "5": {"name": "THANK_YOU", "instruction": "Open palm, fingers relaxed and slightly apart"},
            "6": {"name": "WATER", "instruction": "C-shape - fingers curved like holding glass"},
            "7": {"name": "FOOD", "instruction": "All 5 fingertips pinched together, pointing up"},
            "8": {"name": "MEDICINE", "instruction": "Thumb + index pinched (holding pill)"},
            "9": {"name": "TOILET", "instruction": "T-shape - thumb between fingers OR point down"}
        }
        
        self.data_dir = "data/gesture_samples"
        os.makedirs(self.data_dir, exist_ok=True)
        
        self.camera = CameraHandler(flip_horizontal=True)
        self.detector = HandDetector(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7
        )
    
    
    def show_menu(self):
        """Display gesture selection menu."""
        print("\n" + "=" * 70)
        print("GESTURE COLLECTION MENU")
        print("=" * 70)
        
        for key, info in self.gestures.items():
            existing = self.count_samples(info["name"])
            status = f"({existing}/50)" if existing < 50 else "(COMPLETE)"
            print(f"  {key}. {info['name']:12} {status:15} - {info['instruction'][:45]}...")
        
        print("\n  0. Exit")
        print("=" * 70)
        
        choice = input("\nSelect gesture (1-9) or 0 to exit: ").strip()
        return choice
    
    
    def count_samples(self, gesture_name):
        """Count existing samples."""
        path = os.path.join(self.data_dir, gesture_name)
        if not os.path.exists(path):
            return 0
        files = [f for f in os.listdir(path) if f.endswith('.json')]
        return len(files)
    
    
    def collect_gesture(self, gesture_name, instruction):
        """Collect samples for chosen gesture."""
        existing = self.count_samples(gesture_name)
        
        print("\n" + "=" * 70)
        print(f"COLLECTING: {gesture_name}")
        print("=" * 70)
        print(f"Instruction: {instruction}")
        print(f"Existing samples: {existing}")
        print("=" * 70)
        
        # Ask how many samples to collect
        default_remaining = 50 - existing
        if default_remaining <= 0:
            print(f"\n{gesture_name} already has 50 samples!")
            response = input("Collect more anyway? (y/n): ")
            if response.lower() != 'y':
                return
            default_remaining = 10
        
        sample_input = input(f"\nHow many samples to collect? (default: {default_remaining}): ").strip()
        if sample_input == "":
            num_samples = default_remaining
        else:
            try:
                num_samples = int(sample_input)
            except ValueError:
                print("Invalid number. Using default.")
                num_samples = default_remaining
        
        print(f"\nWill collect {num_samples} samples")
        print("You can press 'q' during collection to stop early")
        
        # Start camera
        if not self.camera.start_camera():
            print("Failed to start camera")
            return
        
        window_name = f"Collecting: {gesture_name}"
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(window_name, 640, 480)
        
        # Wait for ready
        print("\n" + "=" * 70)
        print("COLLECTION TIPS FOR HIGH ACCURACY:")
        print("  - Samples 1-10: Keep hand centered, vary slightly")
        print("  - Samples 11-20: Move hand closer/farther (10cm changes)")
        print("  - Samples 21-30: Rotate wrist (15-45 degree angles)")
        print("  - Samples 31-40: Tilt hand up/down/left/right")
        print("  - Samples 41-50: Move hand around frame edges")
        print("\nPress SPACE to start | Q to cancel")
        print("=" * 70)
        
        waiting = True
        while waiting:
            success, frame = self.camera.get_frame()
            if success:
                cv2.putText(frame, f"GET READY: {gesture_name}", (50, 50),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
                cv2.putText(frame, instruction, (50, 90),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                cv2.putText(frame, "SPACE=start | Q=cancel", (50, 440),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
                
                cv2.imshow(window_name, frame)
                
                key = cv2.waitKey(1) & 0xFF
                if key == ord(' '):
                    waiting = False
                elif key == ord('q'):
                    self.camera.stop_camera()
                    cv2.destroyAllWindows()
                    print("Cancelled")
                    return
        
        # Countdown
        for i in range(3, 0, -1):
            success, frame = self.camera.get_frame()
            if success:
                cv2.putText(frame, str(i), (250, 300),
                           cv2.FONT_HERSHEY_SIMPLEX, 5, (0, 255, 0), 10)
                cv2.imshow(window_name, frame)
                cv2.waitKey(1000)
        
        # Collection loop
        collected = 0
        start_number = existing + 1
        
        while collected < num_samples:
            current_number = start_number + collected
            
            # Show variation guide
            variation = self.get_variation_guide(collected + 1)
            
            success = self.capture_sample(
                gesture_name,
                current_number,
                collected + 1,
                num_samples,
                window_name,
                variation
            )
            
            if success:
                collected += 1
                print(f"  ✓ Sample {collected}/{num_samples} captured (Total: {current_number})")
                time.sleep(0.3)
            else:
                # Check if user wants to quit
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print(f"\n  Stopped early. Collected {collected} samples.")
                    break
        
        # Cleanup
        self.camera.stop_camera()
        cv2.destroyAllWindows()
        
        final_count = self.count_samples(gesture_name)
        print("\n" + "=" * 70)
        print(f"COLLECTION COMPLETE")
        print(f"Gesture: {gesture_name}")
        print(f"New samples collected: {collected}")
        print(f"Total samples now: {final_count}")
        print("=" * 70)
    
    
    def get_variation_guide(self, sample_num):
        """Get variation instruction based on sample number."""
        if sample_num <= 10:
            return "BASELINE: Centered, 60cm, neutral angle"
        elif sample_num <= 20:
            return "DISTANCE: Move closer/farther (50-70cm)"
        elif sample_num <= 30:
            return "ROTATION: Rotate wrist 15-45 degrees"
        elif sample_num <= 40:
            return "TILT: Tilt hand up/down/left/right"
        else:
            return "POSITION: Move around frame edges"
    
    
    def capture_sample(self, gesture_name, sample_number, 
                      display_count, total_count, window_name, variation):
        """Capture one sample."""
        MAX_ATTEMPTS = 15
        attempt = 0
        
        while attempt < MAX_ATTEMPTS:
            success, frame = self.camera.get_frame()
            if not success:
                return False
            
            detected, landmarks, annotated = self.detector.detect_hands(frame)
            
            if detected:
                landmark_array = self.detector.get_landmark_array()
                
                # Visual feedback
                cv2.rectangle(annotated, (5, 5), (635, 475), (0, 255, 0), 3)
                
                cv2.putText(annotated, f"{gesture_name} - {display_count}/{total_count}",
                           (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(annotated, "CAPTURING...", (20, 80),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                cv2.putText(annotated, f"Vary: {variation}", (20, 120),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
                cv2.putText(annotated, "Press Q to stop early", (20, 460),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
                
                cv2.imshow(window_name, annotated)
                cv2.waitKey(500)
                
                # Save
                self.save_sample(gesture_name, landmark_array, sample_number)
                return True
            else:
                cv2.putText(frame, f"{gesture_name} - {display_count}/{total_count}",
                           (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                cv2.putText(frame, "NO HAND DETECTED", (20, 80),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                
                cv2.imshow(window_name, frame)
                cv2.waitKey(50)
                
                attempt += 1
        
        return False
    
    
    def save_sample(self, gesture_name, landmark_array, sample_number):
        """Save sample to JSON."""
        path = os.path.join(self.data_dir, gesture_name)
        os.makedirs(path, exist_ok=True)
        
        filename = f"{gesture_name}_{sample_number:03d}.json"
        filepath = os.path.join(path, filename)
        
        data = {
            "gesture": gesture_name,
            "sample_number": sample_number,
            "landmarks": landmark_array.tolist(),
            "timestamp": datetime.now().isoformat(),
            "landmark_count": len(landmark_array)
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    
    def show_summary(self):
        """Show overall progress."""
        print("\n" + "=" * 70)
        print("OVERALL PROGRESS")
        print("=" * 70)
        
        total = 0
        complete = 0
        
        for info in self.gestures.values():
            name = info["name"]
            count = self.count_samples(name)
            total += count
            
            if count >= 50:
                status = "COMPLETE"
                complete += 1
            elif count > 0:
                status = f"{count}/50"
            else:
                status = "NOT STARTED"
            
            print(f"  {name:12} {count:3} samples  [{status}]")
        
        print("=" * 70)
        print(f"Total samples: {total}")
        print(f"Complete gestures: {complete}/9")
        
        if complete == 9:
            print("\n✓ ALL GESTURES READY FOR MODEL TRAINING")
    
    
    def run(self):
        """Main loop with menu."""
        print("=" * 70)
        print("FLEXIBLE GESTURE COLLECTION TOOL")
        print("=" * 70)
        print("\nFeatures:")
        print("  - Collect any gesture in any order")
        print("  - Resume incomplete gestures")
        print("  - Stop and continue anytime")
        print("  - Add more samples to existing gestures")
        
        while True:
            choice = self.show_menu()
            
            if choice == "0":
                self.show_summary()
                break
            elif choice in self.gestures:
                info = self.gestures[choice]
                self.collect_gesture(info["name"], info["instruction"])
            else:
                print("Invalid choice. Try again.")
        
        self.detector.close()
        print("\nCollection session ended.")


if __name__ == "__main__":
    collector = FlexibleGestureCollector()
    collector.run()
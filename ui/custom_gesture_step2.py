# # ui/custom_gesture_step2.py
# # ============================================================
# # CUSTOM GESTURE TRAINING - STEP 2: RECORD SAMPLES (DYNAMIC)
# # ============================================================
# # Updated to support user-configurable sample count (30-100)
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox, ttk
# import cv2
# from PIL import Image, ImageTk
# import time
# from ui.base_screen import BaseScreen

# class CustomGestureStep2(BaseScreen):
#     """Step 2: Record gesture samples (dynamic count)."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
#         self.samples = []
#         self.samples_needed = 50  # Default, will be updated
#         self.camera_running = False
#         self.update_id = None
#         self.recording = False
#         self.photo_captured = False
#         self.last_capture_time = 0
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create recording interface."""
        
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
        
#         tk.Label(
#             title_frame,
#             text="TRAIN CUSTOM GESTURE - STEP 2 OF 4",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=30, pady=20)
        
#         # Info panel
#         info_panel = tk.Frame(main_container, bg='#3498db', relief='solid', bd=2)
#         info_panel.pack(fill='x', pady=(0, 15))
        
#         self.gesture_name_label = tk.Label(
#             info_panel,
#             text="RECORD: YOUR_GESTURE",
#             font=('Arial', 16, 'bold'),
#             bg='#3498db',
#             fg='white'
#         )
#         self.gesture_name_label.pack(pady=(10, 5))
        
#         self.sample_info_label = tk.Label(
#             info_panel,
#             text="Perform your gesture with slight variations.\nSystem captures automatically every 1 second.",
#             font=('Arial', 11),
#             bg='#3498db',
#             fg='white',
#             justify='center'
#         )
#         self.sample_info_label.pack(pady=(0, 10))
        
#         # Content area
#         content = tk.Frame(main_container, bg='#ecf0f1')
#         content.pack(fill='both', expand=True)
        
#         # Left - Camera
#         camera_frame = tk.Frame(content, bg='black', relief='solid', bd=2)
#         camera_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
#         self.camera_label = tk.Label(camera_frame, bg='black')
#         self.camera_label.pack(fill='both', expand=True)
        
#         # Right - Progress panel
#         progress_panel = tk.Frame(content, bg='white', relief='solid', bd=2, width=300)
#         progress_panel.pack(side='right', fill='y')
#         progress_panel.pack_propagate(False)
        
#         tk.Label(
#             progress_panel,
#             text="Progress:",
#             font=('Arial', 12, 'bold'),
#             bg='white',
#             fg='#2c3e50'
#         ).pack(pady=(15, 5))
        
#         self.progress_label = tk.Label(
#             progress_panel,
#             text="0 of 50 samples",
#             font=('Arial', 18, 'bold'),
#             bg='white',
#             fg='#e67e22'
#         )
#         self.progress_label.pack(pady=5)
        
#         # Progress bar
#         self.progress_bar = ttk.Progressbar(
#             progress_panel,
#             length=260,
#             mode='determinate'
#         )
#         self.progress_bar.pack(pady=10)
        
#         # Tips
#         tk.Label(
#             progress_panel,
#             text="Recording Tips:",
#             font=('Arial', 11, 'bold'),
#             bg='white',
#             fg='#2c3e50'
#         ).pack(pady=(20, 5))
        
#         tips = [
#             "1. Vary hand angles slightly",
#             "2. Move closer/farther (small changes)",
#             "3. Keep gesture shape consistent",
#             "4. Hold steady when capturing",
#             "5. Natural hand movements"
#         ]
        
#         for tip in tips:
#             tk.Label(
#                 progress_panel,
#                 text=tip,
#                 font=('Arial', 9),
#                 bg='white',
#                 fg='#34495e',
#                 anchor='w'
#             ).pack(anchor='w', padx=20, pady=2)
        
#         # Status
#         self.status_label = tk.Label(
#             progress_panel,
#             text="Press START when ready",
#             font=('Arial', 10),
#             bg='white',
#             fg='#7f8c8d',
#             wraplength=260
#         )
#         self.status_label.pack(pady=(20, 10))
        
#         # Start button
#         self.start_btn = tk.Button(
#             progress_panel,
#             text="▶ START RECORDING",
#             command=self.start_recording,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=20,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         )
#         self.start_btn.pack(pady=10)

#         self.photo_btn = tk.Button(
#         progress_panel,
#         text="📷 CAPTURE GESTURE PHOTO",
#         command=self.capture_gesture_photo,
#         font=('Arial', 11, 'bold'),
#         bg='#9b59b6',
#         fg='white',
#         activebackground='#8e44ad',
#         width=20,
#         height=2,
#         cursor='hand2',
#         relief='flat',
#         state='disabled'
#         )
#         self.photo_btn.pack(pady=10)

#         self.photo_status = tk.Label(
#             progress_panel,
#             text="",
#             font=('Arial', 9),
#             bg='white',
#             fg='#27ae60',
#             wraplength=260
#         )
#         self.photo_status.pack(pady=5)
        
#         # Bottom buttons
#         bottom_frame = tk.Frame(self, bg='#34495e', height=80)
#         bottom_frame.pack(fill='x', side='bottom')
#         bottom_frame.pack_propagate(False)
        
#         button_container = tk.Frame(bottom_frame, bg='#34495e')
#         button_container.place(relx=0.5, rely=0.5, anchor='center')
        
#         tk.Button(
#             button_container,
#             text="⬅ BACK",
#             command=self.go_back,
#             font=('Arial', 11, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=12,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
        
#         tk.Button(
#             button_container,
#             text="SKIP (NOT RECOMMENDED)",
#             command=self.skip_recording,
#             font=('Arial', 10, 'bold'),
#             bg='#e67e22',
#             fg='white',
#             activebackground='#d35400',
#             width=22,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
        
#         self.continue_btn = tk.Button(
#             button_container,
#             text="CONTINUE →",
#             command=self.finish_recording,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=12,
#             height=2,
#             cursor='hand2',
#             relief='flat',
#             state='disabled'
#         )
#         self.continue_btn.pack(side='left', padx=10)
    
#     def show(self):
#         """Start camera when showing."""
#         super().show()
#         self.reset_recording()
#         self.update_gesture_name()
#         self.update_sample_count()  # NEW: Get user's selected count
#         self.start_camera_feed()
    
#     def hide(self):
#         """Stop camera when hiding."""
#         self.stop_camera_feed()
#         super().hide()
    
#     def update_gesture_name(self):
#         """Update display with gesture name."""
#         data = self.app_controller.custom_gesture_data
#         if data:
#             name = data.get('name', 'YOUR_GESTURE')
#             self.gesture_name_label.config(text=f"RECORD: {name}")
    
#     def update_sample_count(self):
#         """Update sample count from user selection."""
#         data = self.app_controller.custom_gesture_data
#         if data and 'sample_count' in data:
#             self.samples_needed = data['sample_count']
#             print(f"[CustomGesture] Using {self.samples_needed} samples (user selected)")
#         else:
#             self.samples_needed = 50
#             print(f"[CustomGesture] Using default 50 samples")
        
#         # Update UI
#         self.progress_label.config(text=f"0 of {self.samples_needed} samples")
        
#         # Update info label
#         time_est = self.samples_needed / 4
#         self.sample_info_label.config(
#             text=f"Recording {self.samples_needed} samples (est. {time_est:.0f}-{time_est*1.5:.0f} min)\n"
#                  "System captures automatically every 1 second."
#         )
    
#     def start_camera_feed(self):
#         """Start camera."""
#         if not self.camera_running:
#             self.camera_running = True
#             self.update_camera()
    
#     def stop_camera_feed(self):
#         """Stop camera."""
#         self.camera_running = False
#         if self.update_id:
#             self.after_cancel(self.update_id)
#             self.update_id = None
    
#     def update_camera(self):
#         """Main camera loop."""
#         if not self.camera_running:
#             return
        
#         camera = self.app_controller.camera
#         detector = self.app_controller.detector
        
#         if not camera or not detector:
#             self.update_id = self.after(100, self.update_camera)
#             return
        
#         success, frame = camera.get_frame()
        
#         if success:
#             detected, landmarks, annotated = detector.detect_hands(frame)
            
#             if detected:
#                 # Auto-capture if recording
#                 if self.recording and len(self.samples) < self.samples_needed:
#                     current_time = time.time()
                    
#                     # Capture every 1 second
#                     if current_time - self.last_capture_time > 1.0:
#                         landmark_array = detector.get_landmark_array()
#                         self.samples.append(landmark_array.tolist())
#                         self.last_capture_time = current_time
                        
#                         # Update progress
#                         count = len(self.samples)
#                         self.progress_label.config(
#                             text=f"{count} of {self.samples_needed} samples"
#                         )
#                         self.progress_bar['value'] = (count / self.samples_needed) * 100
                        
#                         # Flash green
#                         cv2.rectangle(annotated, (0, 0), (640, 480), (0, 255, 0), 15)
                        
#                         if count >= self.samples_needed:
#                             self.recording = False
#                             self.status_label.config(
#                                 text="✓ Recording complete!",
#                                 fg='#27ae60'
#                             )
#                             self.start_btn.config(state='disabled')
#                             self.continue_btn.config(state='normal')
#                             self.progress_label.config(fg='#27ae60')
#                         else:
#                             self.status_label.config(
#                                 text=f"Recording... {count}/{self.samples_needed}",
#                                 fg='#27ae60'
#                             )
                
#                 # Guide box
#                 cv2.rectangle(annotated, (100, 80), (540, 400), (0, 255, 0), 3)
#                 cv2.putText(
#                     annotated,
#                     "Keep hand in box",
#                     (150, 60),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     0.8,
#                     (0, 255, 0),
#                     2
#                 )
                
#                 # Sample count on frame
#                 cv2.putText(
#                     annotated,
#                     f"Samples: {len(self.samples)}/{self.samples_needed}",
#                     (10, 460),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     0.7,
#                     (255, 255, 255),
#                     2
#                 )
                
#                 frame_to_show = annotated
#             else:
#                 cv2.putText(
#                     frame,
#                     "NO HAND DETECTED",
#                     (150, 240),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     1.2,
#                     (0, 0, 255),
#                     3
#                 )
#                 frame_to_show = frame
            
#             # Display
#             frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
#             img = Image.fromarray(frame_rgb)
#             img = img.resize((640, 480))
#             photo = ImageTk.PhotoImage(image=img)
#             self.camera_label.config(image=photo)
#             self.camera_label.image = photo
        
#         self.update_id = self.after(30, self.update_camera)
    
#     def start_recording(self):
#         """Start recording samples."""
#         self.recording = True
#         self.last_capture_time = time.time()
#         self.start_btn.config(state='disabled')
#         self.status_label.config(
#             text="Recording... show your gesture!",
#             fg='#27ae60'
#         )
#         print("[CustomGesture] Started recording samples")
    

#     def reset_recording(self):
#         """Reset recording state."""
#         self.samples = []
#         self.recording = False
#         self.progress_label.config(text=f"0 of {self.samples_needed} samples", fg='#e67e22')
#         self.progress_bar['value'] = 0
#         self.status_label.config(text="Press START when ready", fg='#7f8c8d')
#         self.start_btn.config(state='normal')
#         self.continue_btn.config(state='disabled')
#         self.photo_btn.config(state='disabled')
#         self.photo_status.config(text="")
#         self.photo_captured = False

    
#     def skip_recording(self):
#         """Skip recording (not recommended)."""
#         result = messagebox.askyesno(
#             "Skip Recording",
#             "Skip sample recording?\n\n"
#             "⚠ WARNING: This is NOT recommended!\n\n"
#             "Without samples, your custom gesture\n"
#             "will not work properly.\n\n"
#             "Skip anyway?",
#             icon='warning'
#         )
        
#         if result:
#             print("[CustomGesture] Recording skipped (not recommended)")
#             self.app_controller.custom_gesture_data['samples'] = []
#             self.app_controller.show_custom_gesture_step3()
#     def finish_recording(self):
#         """Called by CONTINUE button — behavior depends on state."""
        
#         # State 2: Photo already captured, move forward
#         if self.photo_captured:
#             self.app_controller.show_custom_gesture_step3()
#             return
        
#         # State 1: Samples just finished, require photo
#         if len(self.samples) < self.samples_needed:
#             messagebox.showwarning(
#                 "Incomplete",
#                 f"Need {self.samples_needed} samples.\n"
#                 f"Currently have {len(self.samples)}."
#             )
#             return

#         user_data = self.app_controller.user_manager.current_user_data
#         dominant_hand = user_data.get('dominant_hand', 'Right') if user_data else 'Right'

#         self.app_controller.custom_gesture_data['samples'] = self.samples
#         self.app_controller.custom_gesture_data['trained_for_hand'] = dominant_hand
#         self.app_controller.custom_gesture_data['training_hand'] = dominant_hand

#         self.photo_btn.config(state='normal')
#         self.continue_btn.config(state='disabled')
#         self.status_label.config(
#             text="Position hand clearly\nand click CAPTURE GESTURE PHOTO",
#             fg='#9b59b6'
#         )
#     def capture_gesture_photo(self):
#         """Capture cropped hand photo as gesture picture."""
#         try:
#             camera = self.app_controller.camera
#             detector = self.app_controller.detector
#             gesture_name = self.app_controller.custom_gesture_data.get('name', 'UNKNOWN')
#             username = self.app_controller.user_manager.current_user

#             success, frame = camera.get_frame()
#             if not success:
#                 messagebox.showerror("Error", "Could not access camera")
#                 return

#             detected, _, annotated = detector.detect_hands(frame)
#             if not detected:
#                 messagebox.showwarning(
#                     "No Hand Detected",
#                     "Please show your hand clearly\nbefore capturing photo."
#                 )
#                 return

#             import cv2
#             from PIL import Image, ImageDraw, ImageFont
#             import os
#             import numpy as np

#             # Get hand landmark positions to find bounding box
#             landmark_array = detector.get_landmark_array()
#             points = landmark_array.reshape(21, 3)
            
#             h, w = frame.shape[:2]
#             x_coords = [int(p[0] * w) for p in points]
#             y_coords = [int(p[1] * h) for p in points]
            
#             # Add padding around hand
#             padding = 60
#             x_min = max(0, min(x_coords) - padding)
#             x_max = min(w, max(x_coords) + padding)
#             y_min = max(0, min(y_coords) - padding)
#             y_max = min(h, max(y_coords) + padding)

#             # Crop to hand region
#             hand_crop = annotated[y_min:y_max, x_min:x_max]

#             # Convert to PIL
#             frame_rgb = cv2.cvtColor(hand_crop, cv2.COLOR_BGR2RGB)
#             img = Image.fromarray(frame_rgb)
#             img = img.resize((330, 430), Image.Resampling.LANCZOS)

#             # Add gesture name label at bottom
#             draw = ImageDraw.Draw(img)
#             draw.rectangle([0, 380, 330, 430], fill=(0, 0, 0))
#             try:
#                 from PIL import ImageFont
#                 font = ImageFont.truetype("arial.ttf", 28)
#             except:
#                 font = ImageFont.load_default()
#             draw.text((10, 390), gesture_name, fill=(0, 255, 0), font=font)

#             # Save
#             output_dir = f"data/images/user_pictures/{username}"
#             os.makedirs(output_dir, exist_ok=True)
#             filepath = f"{output_dir}/{gesture_name.lower()}.png"
#             img.save(filepath)

#             self.app_controller.custom_gesture_data['picture_path'] = filepath
#             self.photo_captured = True
#             self.photo_status.config(text="✓ Photo captured!")
#             self.photo_btn.config(state='disabled')
#             self.continue_btn.config(state='normal')
#             self.status_label.config(text="✓ Photo saved! Click CONTINUE", fg='#27ae60')
#             print(f"[CustomGesture] ✓ Cropped hand photo saved: {filepath}")

#         except Exception as e:
#             print(f"[CustomGesture] ERROR: {e}")
#             messagebox.showerror("Error", f"Could not save photo: {e}")
    
    
#     def go_back(self):
#         """Go back to sample count selection."""
#         self.app_controller.show_custom_gesture_sample_count()
    
#     def cleanup(self):
#         """Cleanup."""
#         self.stop_camera_feed()


# ui/custom_gesture_step2.py
import tkinter as tk
from tkinter import messagebox, ttk
import cv2
from PIL import Image, ImageTk, ImageDraw, ImageFont
import time
import os
from ui.base_screen import BaseScreen
from ui.theme import *

class CustomGestureStep2(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.samples = []
        self.samples_needed = 50
        self.camera_running = False
        self.update_id = None
        self.recording = False
        self.photo_captured = False
        self.last_capture_time = 0
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="TRAIN CUSTOM GESTURE — STEP 2 OF 4",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=30, pady=20)

        info = tk.Frame(main, bg=BLUE)
        info.pack(fill='x', pady=(0, 15))
        self.gesture_name_label = tk.Label(info, text="RECORD: YOUR_GESTURE",
                                           font=('Arial', 16, 'bold'),
                                           bg=BLUE, fg=TEXT_WHITE)
        self.gesture_name_label.pack(pady=(10, 5))
        self.sample_info_label = tk.Label(info,
                                          text="System captures automatically every 1 second.",
                                          font=FONT_BODY, bg=BLUE, fg=TEXT_WHITE, justify='center')
        self.sample_info_label.pack(pady=(0, 10))

        content = tk.Frame(main, bg=BG_MAIN)
        content.pack(fill='both', expand=True)

        cam_frame = tk.Frame(content, bg='black')
        cam_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        self.camera_label = tk.Label(cam_frame, bg='black')
        self.camera_label.pack(fill='both', expand=True)

        right = tk.Frame(content, bg=BG_CARD, width=300)
        right.pack(side='right', fill='y')
        right.pack_propagate(False)

        tk.Label(right, text="Progress:", font=('Arial', 12, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(15, 5))
        self.progress_label = tk.Label(right, text="0 of 50 samples",
                                       font=('Arial', 18, 'bold'),
                                       bg=BG_CARD, fg=ORANGE)
        self.progress_label.pack(pady=5)
        self.progress_bar = ttk.Progressbar(right, length=260, mode='determinate')
        self.progress_bar.pack(pady=10)

        tk.Label(right, text="Recording Tips:", font=('Arial', 11, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(20, 5))
        for tip in ["1. Vary hand angles slightly",
                    "2. Move closer/farther (small)",
                    "3. Keep gesture shape consistent",
                    "4. Hold steady when capturing",
                    "5. Natural hand movements"]:
            tk.Label(right, text=tip, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SECONDARY, anchor='w').pack(anchor='w', padx=20, pady=2)

        self.status_label = tk.Label(right, text="Press START when ready",
                                     font=('Arial', 10), bg=BG_CARD,
                                     fg=TEXT_SECONDARY, wraplength=260)
        self.status_label.pack(pady=(20, 10))

        self.start_btn = tk.Button(right, text="▶  START RECORDING",
                                   command=self.start_recording,
                                   font=FONT_BTN, bg=GREEN, fg=TEXT_WHITE,
                                   activebackground=GREEN_HOVER,
                                   width=20, height=2, cursor='hand2', relief='flat')
        self.start_btn.pack(pady=10)

        self.photo_btn = tk.Button(right, text="📷  CAPTURE GESTURE PHOTO",
                                   command=self.capture_gesture_photo,
                                   font=FONT_BTN, bg=PURPLE, fg=TEXT_WHITE,
                                   activebackground='#7048c8',
                                   width=20, height=2, cursor='hand2',
                                   relief='flat', state='disabled')
        self.photo_btn.pack(pady=10)

        self.photo_status = tk.Label(right, text="", font=FONT_SMALL,
                                     bg=BG_CARD, fg=TEXT_GREEN, wraplength=260)
        self.photo_status.pack(pady=5)

        # Bottom
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=80)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("⬅  BACK",              self.go_back,       BG_HOVER, BORDER),
            ("SKIP (NOT RECOMMENDED)", self.skip_recording, ORANGE,  '#d35400'),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=20, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=10)

        self.continue_btn = tk.Button(btn_c, text="CONTINUE →",
                                      command=self.finish_recording,
                                      font=FONT_BTN, bg=GREEN, fg=TEXT_WHITE,
                                      activebackground=GREEN_HOVER,
                                      width=14, height=2, cursor='hand2',
                                      relief='flat', state='disabled')
        self.continue_btn.pack(side='left', padx=10)

    def show(self):
        super().show()
        self.reset_recording()
        self.update_gesture_name()
        self.update_sample_count()
        self.start_camera_feed()

    def hide(self):
        self.stop_camera_feed()
        super().hide()

    def update_gesture_name(self):
        data = self.app_controller.custom_gesture_data
        if data:
            self.gesture_name_label.config(text=f"RECORD: {data.get('name','YOUR_GESTURE')}")

    def update_sample_count(self):
        data = self.app_controller.custom_gesture_data
        self.samples_needed = data.get('sample_count', 50) if data else 50
        self.progress_label.config(text=f"0 of {self.samples_needed} samples")
        t = self.samples_needed / 4
        self.sample_info_label.config(
            text=f"Recording {self.samples_needed} samples (est. {t:.0f}-{t*1.5:.0f} min)\n"
                 "System captures automatically every 1 second.")

    def start_camera_feed(self):
        if not self.camera_running:
            self.camera_running = True
            self.update_camera()

    def stop_camera_feed(self):
        self.camera_running = False
        if self.update_id:
            self.after_cancel(self.update_id)
            self.update_id = None

    def update_camera(self):
        if not self.camera_running:
            return
        camera = self.app_controller.camera
        detector = self.app_controller.detector
        if not camera or not detector:
            self.update_id = self.after(100, self.update_camera)
            return
        success, frame = camera.get_frame()
        if success:
            detected, landmarks, annotated = detector.detect_hands(frame)
            if detected:
                if self.recording and len(self.samples) < self.samples_needed:
                    current_time = time.time()
                    if current_time - self.last_capture_time > 1.0:
                        arr = detector.get_landmark_array()
                        self.samples.append(arr.tolist())
                        self.last_capture_time = current_time
                        count = len(self.samples)
                        self.progress_label.config(text=f"{count} of {self.samples_needed} samples")
                        self.progress_bar['value'] = (count / self.samples_needed) * 100
                        cv2.rectangle(annotated, (0, 0), (640, 480), (0, 255, 0), 15)
                        if count >= self.samples_needed:
                            self.recording = False
                            self.status_label.config(text="✓ Recording complete!", fg=TEXT_GREEN)
                            self.start_btn.config(state='disabled')
                            self.continue_btn.config(state='normal')
                            self.progress_label.config(fg=TEXT_GREEN)
                        else:
                            self.status_label.config(
                                text=f"Recording... {count}/{self.samples_needed}", fg=TEXT_GREEN)
                cv2.rectangle(annotated, (100, 80), (540, 400), (0, 255, 0), 3)
                cv2.putText(annotated, "Keep hand in box", (150, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                cv2.putText(annotated, f"Samples: {len(self.samples)}/{self.samples_needed}",
                            (10, 460), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                frame_to_show = annotated
            else:
                cv2.putText(frame, "NO HAND DETECTED", (150, 240),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
                frame_to_show = frame
            frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            img = img.resize((640, 480))
            photo = ImageTk.PhotoImage(image=img)
            self.camera_label.config(image=photo)
            self.camera_label.image = photo
        self.update_id = self.after(30, self.update_camera)

    def start_recording(self):
        self.recording = True
        self.last_capture_time = time.time()
        self.start_btn.config(state='disabled')
        self.status_label.config(text="Recording... show your gesture!", fg=TEXT_GREEN)

    def reset_recording(self):
        self.samples = []
        self.recording = False
        self.photo_captured = False
        self.progress_label.config(text=f"0 of {self.samples_needed} samples", fg=ORANGE)
        self.progress_bar['value'] = 0
        self.status_label.config(text="Press START when ready", fg=TEXT_SECONDARY)
        self.start_btn.config(state='normal')
        self.continue_btn.config(state='disabled')
        self.photo_btn.config(state='disabled')
        self.photo_status.config(text="")

    def finish_recording(self):
        if self.photo_captured:
            self.app_controller.show_custom_gesture_step3()
            return
        if len(self.samples) < self.samples_needed:
            from tkinter import messagebox
            messagebox.showwarning("Incomplete",
                f"Need {self.samples_needed} samples.\nHave {len(self.samples)}.")
            return
        user_data = self.app_controller.user_manager.current_user_data
        dominant_hand = user_data.get('dominant_hand', 'Right') if user_data else 'Right'
        self.app_controller.custom_gesture_data['samples'] = self.samples
        self.app_controller.custom_gesture_data['trained_for_hand'] = dominant_hand
        self.app_controller.custom_gesture_data['training_hand'] = dominant_hand
        self.photo_btn.config(state='normal')
        self.continue_btn.config(state='disabled')
        self.status_label.config(
            text="Position hand clearly\nand click CAPTURE GESTURE PHOTO", fg=PURPLE)
        
    
    def capture_gesture_photo(self):
        """Start 10 second countdown then capture."""
        self.photo_btn.config(state='disabled')
        self.status_label.config(
            text="Get ready! Positioning hand...\nCapturing in 10 seconds",
            fg=PURPLE)
        self._countdown(10)

    def _countdown(self, seconds_left):
        """Count down then capture."""
        if not self.camera_running:
            return
        if seconds_left > 0:
            self.status_label.config(
                text=f"Hold your gesture steady!\nCapturing in {seconds_left} seconds...",
                fg=ORANGE)
            self.update_id = self.after(1000, lambda: self._countdown(seconds_left - 1))
        else:
            self.status_label.config(text="📷 Capturing now!", fg=PURPLE)
            self.after(200, self._do_capture)

    def _do_capture(self):
        try:
            camera = self.app_controller.camera
            detector = self.app_controller.detector
            gesture_name = self.app_controller.custom_gesture_data.get('name', 'UNKNOWN')
            username = self.app_controller.user_manager.current_user

            success, frame = camera.get_frame()
            if not success:
                from tkinter import messagebox
                messagebox.showerror("Error", "Could not access camera")
                self.photo_btn.config(state='normal')
                return

            # Detect on raw frame — but crop from raw frame (no landmarks)
            detected, _, annotated = detector.detect_hands(frame)
            
            if not detected:
                from tkinter import messagebox
                messagebox.showwarning("No Hand Detected",
                    "Hand not visible at capture moment.\n"
                    "Try again — position hand clearly.")
                self.photo_btn.config(state='normal')
                self.status_label.config(
                    text="Position hand and try again", fg=ORANGE)
                return

            import cv2, os
            from PIL import Image, ImageDraw, ImageFont

            # Get hand bounding box from landmarks
            landmark_array = detector.get_landmark_array()
            points = landmark_array.reshape(21, 3)
            h, w = frame.shape[:2]
            x_coords = [int(p[0] * w) for p in points]
            y_coords = [int(p[1] * h) for p in points]
            padding = 60
            x_min = max(0, min(x_coords) - padding)
            x_max = min(w, max(x_coords) + padding)
            y_min = max(0, min(y_coords) - padding)
            y_max = min(h, max(y_coords) + padding)

            # ── Crop from RAW frame (no landmarks drawn) ──
            hand_crop = frame[y_min:y_max, x_min:x_max]
            if hand_crop.size == 0:
                hand_crop = frame

            frame_rgb = cv2.cvtColor(hand_crop, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            img = img.resize((330, 430), Image.Resampling.LANCZOS)

            # Add gesture name label at bottom
            draw = ImageDraw.Draw(img)
            draw.rectangle([0, 385, 330, 430], fill=(0, 0, 0))
            try:
                font = ImageFont.truetype("arial.ttf", 26)
            except:
                font = ImageFont.load_default()
            draw.text((10, 395), gesture_name, fill=(0, 255, 0), font=font)

            output_dir = f"data/images/user_pictures/{username}"
            os.makedirs(output_dir, exist_ok=True)
            filepath = f"{output_dir}/{gesture_name.lower()}.png"
            img.save(filepath)

            self.app_controller.custom_gesture_data['picture_path'] = filepath
            self.photo_captured = True
            self.photo_status.config(text="✓ Photo captured successfully!")
            self.photo_btn.config(state='disabled')
            self.continue_btn.config(state='normal')
            self.status_label.config(text="✓ Photo saved! Click CONTINUE", fg=TEXT_GREEN)
            print(f"[CustomGesture] ✓ Clean photo saved: {filepath}")

        except Exception as e:
            from tkinter import messagebox
            messagebox.showerror("Error", f"Could not save photo: {e}")
            self.photo_btn.config(state='normal')
            self.status_label.config(text="Error — try again", fg=RED)

    

    def skip_recording(self):
        from tkinter import messagebox
        if messagebox.askyesno("Skip", "Skip recording? Gesture won't work well.", icon='warning'):
            self.app_controller.custom_gesture_data['samples'] = []
            self.app_controller.show_custom_gesture_step3()

    def go_back(self):
        self.app_controller.show_custom_gesture_sample_count()

    def cleanup(self):
        self.stop_camera_feed()
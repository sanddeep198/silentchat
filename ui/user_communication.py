# # ui/user_communication.py

# # ============================================================
# # USER COMMUNICATION SCREEN - CUSTOM GESTURES MODE
# # ============================================================
# # Advanced communication for logged-in users
# # Recognizes 9 basic + unlimited custom gestures
# # Real-time recognition with personalized model
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox, ttk
# import cv2
# from PIL import Image, ImageTk
# import threading
# import time
# import numpy as np
# import joblib
# import os

# from ui.base_screen import BaseScreen

# class UserCommunicationScreen(BaseScreen):
#     """User communication with custom gestures."""

#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)

#         # Gesture tracking
#         self.current_gesture = None
#         self.gesture_start_time = None
#         self.last_spoken_gesture = None
#         self.last_confirmed_gesture = None
#         self.speaking = False

#         # Configuration
#         self.HOLD_TIME = 1.5
#         self.CONFIDENCE_THRESHOLD = 70

#         # Camera control
#         self.camera_running = False
#         self.update_id = None

#         # User's personalized model
#         self.user_model = None
#         self.user_gestures = []
#         self.model_loaded = False

#         self.hand_normalizer = None  # Add after other properties

#         self.create_widgets()

#     def create_widgets(self):
#         """Create user communication UI with custom gestures."""

#         # Title bar
#         self.title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         self.title_frame.pack(fill='x', side='top')
#         self.title_frame.pack_propagate(False)

#         self.title_label = tk.Label(
#             self.title_frame,
#             text="USER COMMUNICATION MODE",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         )
#         self.title_label.pack(pady=18)

#         # Main content area
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=10, pady=10)

#         # Left side - Camera
#         camera_frame = tk.Frame(main_container, bg='black', relief='solid', bd=2)
#         camera_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))

#         self.camera_label = tk.Label(camera_frame, bg='black')
#         self.camera_label.pack(fill='both', expand=True)

#         # Right side - Info panel
#         right_panel = tk.Frame(main_container, bg='white', relief='solid', bd=2, width=300)
#         right_panel.pack(side='right', fill='y', padx=(5, 0))
#         right_panel.pack_propagate(False)

#         # Current detection (what camera sees now)
#         tk.Label(
#             right_panel,
#             text="Currently Detecting:",
#             font=('Arial', 9, 'bold'),
#             bg='white',
#             fg='#7f8c8d'
#         ).pack(pady=(10, 2))

#         self.message_label = tk.Label(
#             right_panel,
#             text="Show gesture",
#             font=('Arial', 16, 'bold'),
#             bg='white',
#             fg='#2c3e50',
#             wraplength=250,
#             height=2
#         )
#         self.message_label.pack(pady=5)

#         # Status
#         self.status_label = tk.Label(
#             right_panel,
#             text="Ready to recognize gestures",
#             font=('Arial', 9),
#             bg='white',
#             fg='#7f8c8d',
#             wraplength=250
#         )
#         self.status_label.pack(pady=5)

#         # Progress bar
#         tk.Label(
#             right_panel,
#             text="Hold Progress:",
#             font=('Arial', 8),
#             bg='white'
#         ).pack(pady=(10, 2))

#         self.progress = ttk.Progressbar(right_panel, length=240, mode='determinate')
#         self.progress.pack(pady=2)

#         ttk.Separator(right_panel, orient='horizontal').pack(fill='x', padx=15, pady=10)

#         # Available gestures info
#         tk.Label(
#             right_panel,
#             text="Available Gestures:",
#             font=('Arial', 9, 'bold'),
#             bg='white'
#         ).pack(pady=(5, 2))

#         self.gesture_info_label = tk.Label(
#             right_panel,
#             text="Loading...",
#             font=('Arial', 8),
#             bg='white',
#             fg='#34495e',
#             justify='center',
#             wraplength=250
#         )
#         self.gesture_info_label.pack(pady=5)

#         # Repeat button
#         self.repeat_btn = tk.Button(
#             right_panel,
#             text="🔄 REPEAT LAST MESSAGE",
#             command=self.repeat_last_message,
#             font=('Arial', 10, 'bold'),
#             bg='#3498db',
#             fg='white',
#             activebackground='#2980b9',
#             width=24,
#             height=2,
#             cursor='hand2',
#             relief='flat',
#             state='disabled'
#         )
#         self.repeat_btn.pack(pady=10)

#         ttk.Separator(right_panel, orient='horizontal').pack(fill='x', padx=15, pady=10)

#         # Instructions
#         tk.Label(
#             right_panel,
#             text="📝 Instructions:\n"
#             "1. Show gesture\n"
#             "2. Hold 1.5 seconds\n"
#             "3. Wait for audio\n"
#             "4. Check bottom bar",
#             font=('Arial', 8),
#             bg='white',
#             fg='#34495e',
#             justify='left'
#         ).pack(pady=5)

#         # BOTTOM BAR - STABLE CONFIRMED GESTURE DISPLAY
#         bottom_bar = tk.Frame(self, bg='#34495e', height=80)
#         bottom_bar.pack(fill='x', side='bottom')
#         bottom_bar.pack_propagate(False)

#         # Container for centered content
#         bottom_content = tk.Frame(bottom_bar, bg='#34495e')
#         bottom_content.place(relx=0.5, rely=0.5, anchor='center')

#         # Left - Back button
#         tk.Button(
#             bottom_content,
#             text="⬅ BACK TO DASHBOARD",
#             command=self.back_to_dashboard,
#             font=('Arial', 10, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=18,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).grid(row=0, column=0, padx=10)

#         # Center - CONFIRMED GESTURE (STABLE DISPLAY)
#         gesture_display_frame = tk.Frame(bottom_content, bg='#2c3e50', relief='solid', bd=2)
#         gesture_display_frame.grid(row=0, column=1, padx=15)

#         tk.Label(
#             gesture_display_frame,
#             text="Last Confirmed:",
#             font=('Arial', 8),
#             bg='#2c3e50',
#             fg='#95a5a6'
#         ).pack(pady=(5, 0))

#         self.bottom_gesture_label = tk.Label(
#             gesture_display_frame,
#             text="(None yet)",
#             font=('Arial', 18, 'bold'),
#             bg='#2c3e50',
#             fg='#27ae60',
#             width=15,
#             height=1
#         )
#         self.bottom_gesture_label.pack(pady=(0, 5))

#         # Right - Emergency button
#         tk.Button(
#             bottom_content,
#             text="⚠ EMERGENCY ⚠",
#             command=self.app_controller.show_emergency,
#             font=('Arial', 10, 'bold'),
#             bg='#e74c3c',
#             fg='white',
#             activebackground='#c0392b',
#             width=18,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).grid(row=0, column=2, padx=10)

#     def show(self):
#         """Start camera and load personalized model."""
#         super().show()
#         self.load_user_model()
#         self.start_camera_feed()

#     def hide(self):
#         """Stop camera."""
#         self.stop_camera_feed()
#         super().hide()

#     def load_user_model(self):
#         """Load hand-adaptive personalized model."""
#         print("\n[UserCommunication] Loading personalized model...")
        
#         user_data = self.app_controller.user_manager.current_user_data
#         user_manager = self.app_controller.user_manager
        
#         if not user_data:
#             print("[UserCommunication] ERROR: No user logged in")
#             self.model_loaded = False
#             return
        
#         username = user_manager.current_user
#         dominant_hand = user_data.get('dominant_hand', 'Right')
#         custom_count = len(user_data.get('custom_gestures', []))
        
#         print(f"[UserCommunication] User: {username}")
#         print(f"[UserCommunication] Dominant hand: {dominant_hand}")
#         print(f"[UserCommunication] Custom gestures: {custom_count}")
        
#         # Try to load hand-adaptive model
#         model_path = f'models/gesture_models/{username}_hand_adaptive_model.pkl'
        
#         if os.path.exists(model_path):
#             print(f"[UserCommunication] Loading hand-adaptive model...")
#             try:
#                 import joblib
#                 model_data = joblib.load(model_path)
                
#                 self.user_model = model_data['model']
#                 self.user_gestures = model_data['gestures']
#                 self.hand_normalizer = model_data.get('normalizer')
#                 self.model_loaded = True
                
#                 base_count = model_data.get('base_count', 9)
#                 cust_count = model_data.get('custom_count', 0)
                
#                 print(f"[UserCommunication] ✓ Model loaded successfully")
#                 print(f"[UserCommunication] Total gestures: {base_count} basic + {cust_count} custom")
                
#                 # Update UI
#                 gesture_list = ", ".join(self.user_gestures[:7])
#                 if len(self.user_gestures) > 7:
#                     gesture_list += f"\n+{len(self.user_gestures)-7} more"
                
#                 self.gesture_info_label.config(text=gesture_list)
#                 self.status_label.config(
#                     text=f"Ready! {len(self.user_gestures)} gestures ({dominant_hand} hand)",
#                     fg='#27ae60'
#                 )
#                 return
            
#             except Exception as e:
#                 print(f"[UserCommunication] ERROR loading model: {e}")
        
#         # Fallback: Build new model
#         print("[UserCommunication] Building new hand-adaptive model...")
#         try:
#             from utils.hand_adaptive_model_builder import HandAdaptiveModelBuilder
            
#             builder = HandAdaptiveModelBuilder()
#             model_data = builder.build_hand_adaptive_model(user_data, user_manager)
            
#             self.user_model = model_data['model']
#             self.user_gestures = model_data['gestures']
#             self.hand_normalizer = model_data.get('normalizer')
#             self.model_loaded = True
            
#             print(f"[UserCommunication] ✓ Hand-adaptive model built")
#             print(f"[UserCommunication] Gestures available: {len(self.user_gestures)}")
            
#             # Update UI
#             gesture_list = ", ".join(self.user_gestures[:7])
#             if len(self.user_gestures) > 7:
#                 gesture_list += f"\n+{len(self.user_gestures)-7} more"
            
#             self.gesture_info_label.config(text=gesture_list)
#             self.status_label.config(
#                 text=f"Ready! {len(self.user_gestures)} gestures ({dominant_hand} hand)",
#                 fg='#27ae60'
#             )
        
#         except Exception as e:
#             print(f"[UserCommunication] ERROR: {e}")
#             self.model_loaded = False
#             self.gesture_info_label.config(text="Model Error")
#             self.status_label.config(
#                 text="Could not load gesture model",
#                 fg='#e74c3c'
#             )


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
#         """Main camera loop with hand normalization."""
#         if not self.camera_running:
#             return
        
#         if not self.model_loaded:
#             self.update_id = self.after(100, self.update_camera)
#             return
        
#         camera = self.app_controller.camera
#         detector = self.app_controller.detector
#         model = self.user_model
        
#         if not camera or not detector or not model:
#             self.update_id = self.after(100, self.update_camera)
#             return
        
#         success, frame = camera.get_frame()
        
#         if success:
#             detected, landmarks, annotated = detector.detect_hands(frame)
            
#             if detected:
#                 landmark_array = detector.get_landmark_array()
                
#                 # CRITICAL: Apply hand normalization
#                 if self.hand_normalizer:
#                     landmark_array = self.hand_normalizer.normalize(landmark_array)
#                     # print(f"[UserComm] Landmark array normalized for hand")
                
#                 # Predict gesture
#                 prediction = model.predict([landmark_array])[0]
#                 confidence = model.predict_proba([landmark_array]).max() * 100
                
#                 # Track gesture
#                 if prediction != self.current_gesture:
#                     self.current_gesture = prediction
#                     self.gesture_start_time = time.time()
                
#                 hold_duration = (time.time() - self.gesture_start_time 
#                             if self.gesture_start_time else 0)
#                 hold_progress = min((hold_duration / self.HOLD_TIME) * 100, 100)
                
#                 # Update right panel display
#                 self.message_label.config(text=prediction)
#                 self.progress['value'] = hold_progress
                
#                 # Check confirmation
#                 is_confirmed = (hold_duration >= self.HOLD_TIME and
#                             confidence >= self.CONFIDENCE_THRESHOLD and
#                             not self.speaking)
                
#                 if is_confirmed:
#                     self.status_label.config(
#                         text="✓ CONFIRMED! Speaking...",
#                         fg='#27ae60'
#                     )
                    
#                     # Speak gesture
#                     self.speak_gesture(prediction)
                    
#                     # Update bottom display
#                     self.last_confirmed_gesture = prediction
#                     self.bottom_gesture_label.config(
#                         text=prediction,
#                         fg='#27ae60'
#                     )
                    
#                     # Enable repeat
#                     self.repeat_btn.config(state='normal')
                
#                 elif confidence < self.CONFIDENCE_THRESHOLD:
#                     self.status_label.config(
#                         text=f"Low confidence ({confidence:.0f}%)\nAdjust hand",
#                         fg='#e67e22'
#                     )
                
#                 else:
#                     self.status_label.config(
#                         text=f"Hold steady... ({confidence:.0f}%)",
#                         fg='#3498db'
#                     )
                
#                 # Display on camera
#                 cv2.putText(
#                     annotated,
#                     prediction,
#                     (20, 60),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     2.0,
#                     (0, 255, 0) if confidence >= self.CONFIDENCE_THRESHOLD
#                     else (0, 165, 255),
#                     4,
#                     cv2.LINE_AA
#                 )
                
#                 cv2.putText(
#                     annotated,
#                     f"{confidence:.0f}%",
#                     (20, 110),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     0.8,
#                     (255, 255, 255),
#                     2
#                 )
                
#                 frame_to_show = annotated
            
#             else:
#                 # No hand detected
#                 self.message_label.config(text="No hand")
#                 self.status_label.config(text="Show hand clearly",
#                                         fg='#e74c3c')
#                 self.progress['value'] = 0
#                 self.current_gesture = None
#                 self.gesture_start_time = None
                
#                 cv2.putText(
#                     frame,
#                     "NO HAND DETECTED",
#                     (120, 240),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     1.5,
#                     (0, 0, 255),
#                     3
#                 )
                
#                 cv2.putText(
#                     frame,
#                     "Show hand in frame",
#                     (150, 290),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     1.0,
#                     (255, 255, 255),
#                     2
#                 )
                
#                 frame_to_show = frame
            
#             # Display frame
#             frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
#             img = Image.fromarray(frame_rgb)
#             img = img.resize((750, 540))
#             photo = ImageTk.PhotoImage(image=img)
            
#             self.camera_label.config(image=photo)
#             self.camera_label.image = photo
            
#             self.update_id = self.after(30, self.update_camera)

 


#     def speak_gesture(self, gesture_name):
#         """Speak gesture message and mark as spoken."""
#         def speak_thread():
#             self.speaking = True
            
#             # Look up custom gesture message first
#             message = None
#             user_data = self.app_controller.user_manager.current_user_data
#             if user_data:
#                 for g in user_data.get('custom_gestures', []):
#                     if g.get('name') == gesture_name:
#                         message = g.get('message')
#                         break
            
#             # Fall back to audio manager (handles basic gestures)
#             if message:
#                 print(f"[UserCommunication] Speaking custom message: {message}")
#                 self.app_controller.audio.speak(message, wait=True)
#             else:
#                 self.app_controller.audio.speak_gesture(gesture_name, wait=True)
            
#             self.speaking = False
#             self.last_spoken_gesture = gesture_name
#             self.track_message(gesture_name)
#             self.current_gesture = None
#             self.gesture_start_time = None

#         thread = threading.Thread(target=speak_thread)
#         thread.daemon = True
#         thread.start()
#         print(f"[UserCommunication] Confirmed: {gesture_name}")

        
#     def track_message(self, gesture_name):
#         """Track message in user's history."""
#         user_manager = self.app_controller.user_manager

#         if user_manager.current_user_data:
#             message = user_manager.current_user_data.get('message_history', [])

#             # Use the standard message
#             standard_messages = {
#                 'HELP': 'I need help',
#                 'YES': 'Yes',
#                 'NO': 'No',
#                 'PAIN': 'I am in pain',
#                 'THANK_YOU': 'Thank you',
#                 'WATER': 'I need water',
#                 'FOOD': 'I need food',
#                 'MEDICINE': 'I need medicine',
#                 'TOILET': 'I need to use the bathroom'
#             }

#             message_text = standard_messages.get(gesture_name, f'Gesture: {gesture_name}')
#             user_manager.add_message_to_history(message_text, gesture_name)
#             user_manager.increment_message_count()

#             print(f"\[UserCommunication\] Tracked message: {message_text}")

#     def repeat_last_message(self):
#         """Repeat last confirmed gesture."""
#         if self.last_confirmed_gesture and not self.speaking:
#             print(f"\[UserCommunication\] Repeating: {self.last_confirmed_gesture}")

#             self.speak_gesture(self.last_confirmed_gesture)

#             # Visual feedback - flash the bottom display
#             self.bottom_gesture_label.config(fg='#f39c12')  # Orange
#             self.after(500, lambda: self.bottom_gesture_label.config(fg='#27ae60'))  # Back to green

#     def back_to_dashboard(self):
#         """Return to dashboard."""
#         print("\[UserCommunication\] Returning to dashboard")
#         self.app_controller.show_user_dashboard()

#     def cleanup(self):
#         """Cleanup."""
#         self.stop_camera_feed()



# ui/user_communication.py
import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
import threading
import time
import os
import joblib
from ui.base_screen import BaseScreen
from ui.theme import *

class UserCommunicationScreen(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.current_gesture = None
        self.gesture_start_time = None
        self.last_spoken_gesture = None
        self.last_confirmed_gesture = None
        self.speaking = False
        self.HOLD_TIME = 1.5
        self.CONFIDENCE_THRESHOLD = 70
        self.camera_running = False
        self.update_id = None
        self.user_model = None
        self.user_gestures = []
        self.model_loaded = False
        self.hand_normalizer = None
        self.create_widgets()

    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        self.title_label = tk.Label(title_frame, text="🤚  USER COMMUNICATION MODE",
                                    font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE)
        self.title_label.pack(pady=18)

        # Body
        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=10, pady=10)

        # Camera
        cam_frame = tk.Frame(main, bg='black')
        cam_frame.pack(side='left', fill='both', expand=True, padx=(0, 8))
        self.camera_label = tk.Label(cam_frame, bg='black')
        self.camera_label.pack(fill='both', expand=True)

        # Right panel
        right = tk.Frame(main, bg=BG_CARD, width=300)
        right.pack(side='right', fill='y')
        right.pack_propagate(False)

        tk.Label(right, text="Currently Detecting:",
                 font=('Arial', 9, 'bold'),
                 bg=BG_CARD, fg=TEXT_SECONDARY).pack(pady=(12, 2))

        self.message_label = tk.Label(right, text="Show gesture",
                                      font=('Arial', 16, 'bold'),
                                      bg=BG_CARD, fg=TEXT_WHITE,
                                      wraplength=270, height=2)
        self.message_label.pack(pady=5)

        self.status_label = tk.Label(right, text="Ready to recognize gestures",
                                     font=('Arial', 9), bg=BG_CARD,
                                     fg=TEXT_SECONDARY, wraplength=270)
        self.status_label.pack(pady=5)

        tk.Label(right, text="Hold Progress:",
                 font=('Arial', 8), bg=BG_CARD, fg=TEXT_SECONDARY).pack(pady=(10, 2))
        self.progress = ttk.Progressbar(right, length=260, mode='determinate')
        self.progress.pack(pady=2)

        tk.Frame(right, bg=BORDER, height=1).pack(fill='x', padx=15, pady=12)

        tk.Label(right, text="Available Gestures:",
                 font=('Arial', 9, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(5, 2))

        self.gesture_info_label = tk.Label(right, text="Loading...",
                                           font=('Arial', 8), bg=BG_CARD,
                                           fg=TEXT_SECONDARY, justify='center',
                                           wraplength=270)
        self.gesture_info_label.pack(pady=5)

        tk.Frame(right, bg=BORDER, height=1).pack(fill='x', padx=15, pady=12)

        self.repeat_btn = tk.Button(right, text="🔄  REPEAT LAST MESSAGE",
                                    command=self.repeat_last_message,
                                    font=FONT_BTN, bg=BLUE, fg=TEXT_WHITE,
                                    activebackground=BLUE_HOVER,
                                    width=24, height=2, cursor='hand2',
                                    relief='flat', state='disabled')
        self.repeat_btn.pack(pady=10)

        tk.Frame(right, bg=BORDER, height=1).pack(fill='x', padx=15, pady=10)

        tk.Label(right,
                 text="📝  Instructions:\n"
                      "1. Show gesture\n"
                      "2. Hold 1.5 seconds\n"
                      "3. Wait for audio\n"
                      "4. Check bottom bar",
                 font=('Arial', 8), bg=BG_CARD,
                 fg=TEXT_SECONDARY, justify='left').pack(pady=5)

        # Bottom bar
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=80)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        tk.Button(btn_c, text="⬅  BACK TO DASHBOARD",
                  command=self.back_to_dashboard,
                  font=FONT_BTN, bg=BG_HOVER, fg=TEXT_WHITE,
                  activebackground=BORDER, width=18, height=2,
                  cursor='hand2', relief='flat').grid(row=0, column=0, padx=10)

        # Confirmed gesture display
        gest_frame = tk.Frame(btn_c, bg=BG_PANEL, relief='solid', bd=1)
        gest_frame.grid(row=0, column=1, padx=15)
        tk.Label(gest_frame, text="Last Confirmed:",
                 font=('Arial', 8), bg=BG_PANEL,
                 fg=TEXT_SECONDARY).pack(pady=(5, 0))
        self.bottom_gesture_label = tk.Label(gest_frame, text="(None yet)",
                                             font=('Arial', 18, 'bold'),
                                             bg=BG_PANEL, fg=TEXT_GREEN,
                                             width=15, height=1)
        self.bottom_gesture_label.pack(pady=(0, 5))

        tk.Button(btn_c, text="⚠  EMERGENCY ⚠",
                  command=self.app_controller.show_emergency,
                  font=FONT_BTN, bg=RED, fg=TEXT_WHITE,
                  activebackground=RED_HOVER, width=18, height=2,
                  cursor='hand2', relief='flat').grid(row=0, column=2, padx=10)

    def show(self):
        super().show()
        self.load_user_model()
        self.start_camera_feed()

    def hide(self):
        self.stop_camera_feed()
        super().hide()

    def load_user_model(self):
        user_data = self.app_controller.user_manager.current_user_data
        user_manager = self.app_controller.user_manager
        if not user_data:
            self.model_loaded = False
            return

        username = user_manager.current_user
        dominant_hand = user_data.get('dominant_hand', 'Right')

        # If model was just built by login/training and gestures match current user data,
        # use it directly without rebuilding
        existing = self.app_controller.user_model_data
        if existing is not None:
            current_custom_count = len(user_data.get('custom_gestures', []))
            built_custom_count   = existing.get('custom_count', 0)
            if built_custom_count == current_custom_count:
                try:
                    self.user_model      = existing['model']
                    self.user_gestures   = existing['gestures']
                    self.hand_normalizer = existing.get('normalizer')
                    self.model_loaded    = True
                    g_list = ", ".join(self.user_gestures[:7])
                    if len(self.user_gestures) > 7:
                        g_list += f"\n+{len(self.user_gestures)-7} more"
                    self.gesture_info_label.config(text=g_list)
                    self.status_label.config(
                        text=f"Ready! {len(self.user_gestures)} gestures "
                            f"(9 basic + {current_custom_count} custom, {dominant_hand} hand)",
                        fg=TEXT_GREEN)
                    print(f"[UserComm] ✓ Using cached model — {len(self.user_gestures)} gestures "
                        f"({current_custom_count} custom)")
                    return
                except Exception as e:
                    print(f"[UserComm] Cache use failed: {e}")

        # Otherwise rebuild
        print(f"[UserComm] Building model for {username}...")
        try:
            from utils.hand_adaptive_model_builder import HandAdaptiveModelBuilder
            builder = HandAdaptiveModelBuilder()
            model_data = builder.build_hand_adaptive_model(user_data, user_manager)
            self.user_model      = model_data['model']
            self.user_gestures   = model_data['gestures']
            self.hand_normalizer = model_data.get('normalizer')
            self.model_loaded    = True
            self.app_controller.user_model_data = model_data
            custom_count = model_data.get('custom_count', 0)
            g_list = ", ".join(self.user_gestures[:7])
            if len(self.user_gestures) > 7:
                g_list += f"\n+{len(self.user_gestures)-7} more"
            self.gesture_info_label.config(text=g_list)
            self.status_label.config(
                text=f"Ready! {len(self.user_gestures)} gestures "
                    f"(9 basic + {custom_count} custom, {dominant_hand} hand)",
                fg=TEXT_GREEN)
            print(f"[UserComm] ✓ {len(self.user_gestures)} gestures ready ({custom_count} custom)")
        except Exception as e:
            print(f"[UserComm] ERROR: {e}")
            self.model_loaded = False
            self.status_label.config(text="Model error", fg=TEXT_RED)

    
   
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
        if not self.model_loaded:
            self.update_id = self.after(100, self.update_camera)
            return
        camera = self.app_controller.camera
        detector = self.app_controller.detector
        model = self.user_model
        if not camera or not detector or not model:
            self.update_id = self.after(100, self.update_camera)
            return
        success, frame = camera.get_frame()
        if success:
            detected, landmarks, annotated = detector.detect_hands(frame)
            if detected:
                arr = detector.get_landmark_array()
                if self.hand_normalizer:
                    arr = self.hand_normalizer.normalize(arr)
                prediction = model.predict([arr])[0]
                confidence = model.predict_proba([arr]).max() * 100
                if prediction != self.current_gesture:
                    self.current_gesture = prediction
                    self.gesture_start_time = time.time()
                hold_duration = time.time() - self.gesture_start_time if self.gesture_start_time else 0
                hold_progress = min((hold_duration / self.HOLD_TIME) * 100, 100)
                self.message_label.config(text=prediction)
                self.progress['value'] = hold_progress
                is_confirmed = (hold_duration >= self.HOLD_TIME and
                                confidence >= self.CONFIDENCE_THRESHOLD and
                                not self.speaking)
                if is_confirmed:
                    self.status_label.config(text="✓ CONFIRMED! Speaking...", fg=TEXT_GREEN)
                    self.speak_gesture(prediction)
                    self.last_confirmed_gesture = prediction
                    self.bottom_gesture_label.config(text=prediction, fg=TEXT_GREEN)
                    self.after(0, lambda: self.repeat_btn.config(state='normal'))
                elif confidence < self.CONFIDENCE_THRESHOLD:
                    self.status_label.config(
                        text=f"Low confidence ({confidence:.0f}%)\nAdjust hand", fg=ORANGE)
                else:
                    self.status_label.config(
                        text=f"Hold steady... ({confidence:.0f}%)", fg=BLUE_HOVER)
                color = (0, 255, 0) if confidence >= self.CONFIDENCE_THRESHOLD else (0, 165, 255)
                cv2.putText(annotated, prediction, (20, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 2.0, color, 4, cv2.LINE_AA)
                cv2.putText(annotated, f"{confidence:.0f}%", (20, 110),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
                frame_to_show = annotated
            else:
                self.message_label.config(text="No hand")
                self.status_label.config(text="Show hand clearly", fg=TEXT_RED)
                self.progress['value'] = 0
                self.current_gesture = None
                self.gesture_start_time = None
                cv2.putText(frame, "NO HAND DETECTED", (120, 240),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
                cv2.putText(frame, "Show hand in frame", (150, 290),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2)
                frame_to_show = frame
            frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            img = img.resize((750, 540))
            photo = ImageTk.PhotoImage(image=img)
            self.camera_label.config(image=photo)
            self.camera_label.image = photo
        self.update_id = self.after(30, self.update_camera)

    def speak_gesture(self, gesture_name):
        def speak_thread():
            self.speaking = True
            message = None
            user_data = self.app_controller.user_manager.current_user_data
            if user_data:
                for g in user_data.get('custom_gestures', []):
                    if g.get('name') == gesture_name:
                        message = g.get('message')
                        break
            if message:
                self.app_controller.audio.speak(message, wait=True)
            else:
                self.app_controller.audio.speak_gesture(gesture_name, wait=True)
            self.speaking = False
            self.last_spoken_gesture = gesture_name
            self.track_message(gesture_name)
            self.current_gesture = None
            self.gesture_start_time = None
        threading.Thread(target=speak_thread, daemon=True).start()

    def track_message(self, gesture_name):
        um = self.app_controller.user_manager
        if um.current_user_data:
            basic = {
                'HELP': 'I need help', 'YES': 'Yes', 'NO': 'No',
                'PAIN': 'I am in pain', 'THANK_YOU': 'Thank you',
                'WATER': 'I need water', 'FOOD': 'I need food',
                'MEDICINE': 'I need medicine', 'TOILET': 'I need to use the bathroom'
            }
            msg = basic.get(gesture_name, f'Gesture: {gesture_name}')
            um.add_message_to_history(msg, gesture_name)
            um.increment_message_count()

    def repeat_last_message(self):
        if self.last_confirmed_gesture and not self.speaking:
            self.speak_gesture(self.last_confirmed_gesture)
            self.bottom_gesture_label.config(fg=ORANGE)
            self.after(500, lambda: self.bottom_gesture_label.config(fg=TEXT_GREEN))

    def back_to_dashboard(self):
        self.app_controller.show_user_dashboard()

    def cleanup(self):
        self.stop_camera_feed()
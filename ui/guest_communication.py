# # ui/guest_communication.py - STABLE BOTTOM GESTURE DISPLAY
# # ============================================================
# # Bottom shows only CONFIRMED gestures (after audio spoken)
# # Doesn't flicker - stays until next confirmed gesture
# # ============================================================

# import tkinter as tk
# from tkinter import ttk
# import cv2
# from PIL import Image, ImageTk
# import threading
# import time
# from ui.base_screen import BaseScreen

# class GuestCommunicationScreen(BaseScreen):
#     """Guest communication with stable bottom display."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
        
#         # Gesture tracking
#         self.current_gesture = None
#         self.gesture_start_time = None
#         self.last_spoken_gesture = None  # What was last spoken (for repeat button logic)
#         self.last_confirmed_gesture = None  # STABLE - shown at bottom
#         self.speaking = False
        
#         # Configuration
#         self.HOLD_TIME = 1.5
#         self.CONFIDENCE_THRESHOLD = 70
        
#         # Camera control
#         self.camera_running = False
#         self.update_id = None
        
#         self.create_widgets()
    
    
#     def create_widgets(self):
#         """Create UI with stable bottom display."""
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=60)
#         title_frame.pack(fill='x', side='top')
        
#         tk.Label(
#             title_frame,
#             text="🤚 GUEST COMMUNICATION MODE",
#             font=('Arial', 18, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=15)
        
#         # Main content area
#         content = tk.Frame(self, bg='#ecf0f1')
#         content.pack(fill='both', expand=True, padx=10, pady=10)
        
#         # Left side - Camera
#         camera_container = tk.Frame(content, bg='black', relief='solid', bd=2)
#         camera_container.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
#         self.camera_label = tk.Label(camera_container, bg='black')
#         self.camera_label.pack(fill='both', expand=True)
        
#         # Right side - Info panel
#         right_panel = tk.Frame(content, bg='white', relief='solid', bd=2, width=280)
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
        
#         # Status (hold progress info)
#         self.status_label = tk.Label(
#             right_panel,
#             text="Ready to recognize",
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
        
#         # Available gestures
#         tk.Label(
#             right_panel,
#             text="Available Gestures:",
#             font=('Arial', 9, 'bold'),
#             bg='white'
#         ).pack(pady=(5, 2))
        
#         gestures_text = "HELP • YES • NO\nPAIN • WATER • FOOD\nMEDICINE • TOILET\nTHANK YOU"
        
#         tk.Label(
#             right_panel,
#             text=gestures_text,
#             font=('Arial', 8),
#             bg='white',
#             fg='#34495e',
#             justify='center'
#         ).pack(pady=5)
        
#         # Instructions
#         ttk.Separator(right_panel, orient='horizontal').pack(fill='x', padx=15, pady=10)
        
#         tk.Label(
#             right_panel,
#             text="📝 Instructions:\n"
#                  "1. Show gesture\n"
#                  "2. Hold 1.5 seconds\n"
#                  "3. Wait for audio\n"
#                  "4. Check bottom bar",
#             font=('Arial', 8),
#             bg='white',
#             fg='#34495e',
#             justify='left'
#         ).pack(pady=5)
        
#         # BOTTOM BAR - STABLE CONFIRMED GESTURE DISPLAY
#         # bottom_bar = tk.Frame(self, bg='#34495e', height=80)
#         # bottom_bar.pack(fill='x', side='bottom')
#         # bottom_bar.pack_propagate(False)
        
#         # # Container for centered content===
#         # bottom_content = tk.Frame(bottom_bar, bg='#34495e')
#         # bottom_content.place(relx=0.5, rely=0.5, anchor='center')
        
#         # # Left - Back button
#         # tk.Button(
#         #     bottom_content,
#         #     text="⬅ BACK TO MENU",
#         #     command=self.back_to_main,
#         #     font=('Arial', 11, 'bold'),
#         #     bg='#95a5a6',
#         #     fg='white',
#         #     activebackground='#7f8c8d',
#         #     width=18,
#         #     height=2,
#         #     cursor='hand2',
#         #     relief='flat'
#         # ).grid(row=0, column=0, padx=15)====


#         # Container for centered content (NOW WITH 4 BUTTONS)
#         # bottom_content = tk.Frame(bottom_bar, bg='#34495e')
#         # bottom_content.place(relx=0.5, rely=0.5, anchor='center')
        
#         # Button 1 - Back button
#         # tk.Button(
#         #     bottom_content,
#         #     text="⬅ BACK TO MENU",
#         #     command=self.back_to_main,
#         #     font=('Arial', 11, 'bold'),
#         #     bg='#95a5a6',
#         #     fg='white',
#         #     activebackground='#7f8c8d',
#         #     width=16,
#         #     height=2,
#         #     cursor='hand2',
#         #     relief='flat'
#         # ).grid(row=0, column=0, padx=10)
        
#         # Button 2 - PICTURE COMMUNICATION (NEW!)
#         # tk.Button(
#         #     bottom_content,
#         #     text="🖼️ PICTURE MODE",
#         #     command=self.open_picture_communication,
#         #     font=('Arial', 11, 'bold'),
#         #     bg='#9b59b6',
#         #     fg='white',
#         #     activebackground='#8e44ad',
#         #     width=16,
#         #     height=2,
#         #     cursor='hand2',
#         #     relief='flat'
#         # ).grid(row=0, column=1, padx=10)
        
#         # Center - CONFIRMED GESTURE (STABLE DISPLAY)
#         # gesture_display_frame = tk.Frame(bottom_content, bg='#2c3e50', relief='solid', bd=2)
#         # gesture_display_frame.grid(row=0, column=1, padx=15)
        
#         # tk.Label(
#         #     gesture_display_frame,
#         #     text="Last Confirmed Gesture:",
#         #     font=('Arial', 8),
#         #     bg='#2c3e50',
#         #     fg='#95a5a6'
#         # ).pack(pady=(5, 0))
        
#         # self.bottom_gesture_label = tk.Label(
#         #     gesture_display_frame,
#         #     text="(None yet)",
#         #     font=('Arial', 20, 'bold'),
#         #     bg='#2c3e50',
#         #     fg='#27ae60',
#         #     width=15,
#         #     height=1
#         # )
#         # self.bottom_gesture_label.pack(pady=(0, 5))
        
#         # Right - Emergency button
#         # tk.Button(
#         #     bottom_content,
#         #     text="⚠ EMERGENCY ⚠",
#         #     command=self.app_controller.show_emergency,
#         #     font=('Arial', 11, 'bold'),
#         #     bg='#e74c3c',
#         #     fg='white',
#         #     activebackground='#c0392b',
#         #     width=16,
#         #     height=2,
#         #     cursor='hand2',
#         #     relief='flat'
#         # ).grid(row=0, column=3, padx=10)
#     # BOTTOM BAR - STABLE CONFIRMED GESTURE DISPLAY
#         bottom_bar = tk.Frame(self, bg='#34495e', height=80)
#         bottom_bar.pack(fill='x', side='bottom')
#         bottom_bar.pack_propagate(False)
        
#         # Container for centered content (NOW WITH 4 ELEMENTS IN CORRECT ORDER)
#         bottom_content = tk.Frame(bottom_bar, bg='#34495e')
#         bottom_content.place(relx=0.5, rely=0.5, anchor='center')
        
#         # Column 0 - Back button
#         tk.Button(
#             bottom_content,
#             text="⬅ BACK",
#             command=self.back_to_main,
#             font=('Arial', 10, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=12,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).grid(row=0, column=0, padx=8)
        
#         # Column 1 - PICTURE MODE button (NEW!)
#         tk.Button(
#             bottom_content,
#             text="PICTURES",
#             command=self.open_picture_communication,
#             font=('Arial', 10, 'bold'),
#             bg='#9b59b6',
#             fg='white',
#             activebackground='#8e44ad',
#             width=14,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).grid(row=0, column=1, padx=8)
        
#         # Column 2 - CONFIRMED GESTURE DISPLAY (CENTER)
#         gesture_display_frame = tk.Frame(bottom_content, bg='#2c3e50', relief='solid', bd=2)
#         gesture_display_frame.grid(row=0, column=2, padx=15)
        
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
#             width=12,
#             height=1
#         )
#         self.bottom_gesture_label.pack(pady=(0, 5))
        
#         # Column 3 - Emergency button
#         tk.Button(
#             bottom_content,
#             text="⚠ EMERGENCY",
#             command=self.app_controller.show_emergency,
#             font=('Arial', 10, 'bold'),
#             bg='#e74c3c',
#             fg='white',
#             activebackground='#c0392b',
#             width=14,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).grid(row=0, column=3, padx=8)
    
#     def show(self):
#         """Start camera."""
#         super().show()
#         self.start_camera_feed()
    
    
#     def hide(self):
#         """Stop camera."""
#         self.stop_camera_feed()
#         super().hide()
    
    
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
#         model = self.app_controller.model
        
#         if not camera or not detector or not model:
#             self.update_id = self.after(100, self.update_camera)
#             return
        
#         success, frame = camera.get_frame()
        
#         if success:
#             detected, landmarks, annotated = detector.detect_hands(frame)
            
#             if detected:
#                 landmark_array = detector.get_landmark_array()
#                 prediction = model.predict([landmark_array])[0]
#                 confidence = model.predict_proba([landmark_array]).max() * 100
                
#                 # Track gesture
#                 if prediction != self.current_gesture:
#                     self.current_gesture = prediction
#                     self.gesture_start_time = time.time()
                
#                 hold_duration = time.time() - self.gesture_start_time if self.gesture_start_time else 0
#                 hold_progress = min((hold_duration / self.HOLD_TIME) * 100, 100)
                
#                 # Update DETECTION display (right panel - changes frequently)
#                 self.message_label.config(text=prediction)
#                 self.progress['value'] = hold_progress
                
#                 # Check confirmation
#                 is_confirmed = (hold_duration >= self.HOLD_TIME and 
#                                confidence >= self.CONFIDENCE_THRESHOLD and
#                                not self.speaking)
                
#                 if is_confirmed:
#                     self.status_label.config(text="✓ CONFIRMED! Speaking...", fg='#27ae60')
                    
#                     # Speak and UPDATE BOTTOM (only when confirmed)
#                     self.speak_gesture(prediction)
                    
#                     # UPDATE STABLE BOTTOM DISPLAY
#                     self.last_confirmed_gesture = prediction
#                     self.bottom_gesture_label.config(
#                         text=prediction,
#                         fg='#27ae60'
#                     )
                    
#                     # Enable repeat button
#                     self.repeat_btn.config(state='normal')
                    
#                 elif confidence < self.CONFIDENCE_THRESHOLD:
#                     self.status_label.config(
#                         text=f"Low confidence ({confidence:.0f}%)\nAdjust hand position",
#                         fg='#e67e22'
#                     )
#                 else:
#                     self.status_label.config(
#                         text=f"Hold steady... ({confidence:.0f}%)",
#                         fg='#3498db'
#                     )
                
#                 # Large text on camera (current detection)
#                 cv2.putText(
#                     annotated,
#                     prediction,
#                     (20, 60),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     2.0,
#                     (0, 255, 0) if confidence >= self.CONFIDENCE_THRESHOLD else (0, 165, 255),
#                     4,
#                     cv2.LINE_AA
#                 )
                
#                 # Confidence on camera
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
#                 self.status_label.config(text="Show hand clearly", fg='#e74c3c')
#                 self.progress['value'] = 0
#                 self.current_gesture = None
#                 self.gesture_start_time = None
                
#                 # BOTTOM STAYS THE SAME (shows last confirmed gesture)
                
#                 # Overlay message
#                 cv2.putText(
#                     frame,
#                     "NO HAND DETECTED",
#                     (100, 240),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     1.5,
#                     (0, 0, 255),
#                     3
#                 )
                
#                 cv2.putText(
#                     frame,
#                     "Show hand in frame",
#                     (120, 290),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     1.0,
#                     (255, 255, 255),
#                     2
#                 )
                
#                 frame_to_show = frame
            
#             # Display frame
#             frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
#             img = Image.fromarray(frame_rgb)
#             img = img.resize((750, 540))  # Adjusted for 80px bottom bar
#             photo = ImageTk.PhotoImage(image=img)
            
#             self.camera_label.config(image=photo)
#             self.camera_label.image = photo
        
#         self.update_id = self.after(30, self.update_camera)
    
    
    
#     def speak_gesture(self, gesture_name):
#         """Speak gesture and mark as spoken."""
#         def speak_thread():
#             self.speaking = True
#             self.app_controller.audio.speak_gesture(gesture_name, wait=True)
#             self.speaking = False
#             # Reset so user must re-show gesture
#             self.current_gesture = None
#             self.gesture_start_time = None
        
#         self.last_spoken_gesture = gesture_name
#         thread = threading.Thread(target=speak_thread)
#         thread.daemon = True
#         thread.start()
#         print(f"[GuestComm] Confirmed and speaking: {gesture_name}")
    
    
#     def repeat_last_message(self):
#         """Repeat last confirmed gesture."""
#         if self.last_confirmed_gesture and not self.speaking:
#             print(f"[Repeat] {self.last_confirmed_gesture}")
#             self.speak_gesture(self.last_confirmed_gesture)
            
#             # Visual feedback - flash the bottom display
#             self.bottom_gesture_label.config(fg='#f39c12')  # Orange
#             self.after(500, lambda: self.bottom_gesture_label.config(fg='#27ae60'))  # Back to green
    
    
#     def back_to_main(self):
#         """Return to welcome."""
#         print("[GuestComm] Returning to main menu")
#         self.app_controller.show_welcome()
    
#     def open_picture_communication(self):
#         """
#         Open picture communication mode.
#         Switches from gesture mode to picture-only mode.
#         """
#         print("[GuestComm] Opening picture communication mode")
        
#         # Stop camera feed before switching
#         self.stop_camera_feed()
        
#         # Navigate to picture gallery
#         self.app_controller.show_picture_gallery()


#     def cleanup(self):
#         """Cleanup."""
#         self.stop_camera_feed()

# ============================================================================
# ============================================================================
# ============================================================================
# ============================================================================
# ============================================================================
# ============================================================================
# ============================================================================
# ============================================================================
# ui/guest_communication.py
import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
import threading
import time
from ui.base_screen import BaseScreen
from ui.theme import *

class GuestCommunicationScreen(BaseScreen):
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
        self.create_widgets()

    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self, bg=BG_PANEL, height=65)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="🤚  GUEST COMMUNICATION MODE",
                 font=('Arial', 18, 'bold'),
                 bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=16)

        # Body
        content = tk.Frame(self, bg=BG_MAIN)
        content.pack(fill='both', expand=True, padx=10, pady=10)

        # Camera
        cam = tk.Frame(content, bg='black')
        cam.pack(side='left', fill='both', expand=True, padx=(0, 8))
        self.camera_label = tk.Label(cam, bg='black')
        self.camera_label.pack(fill='both', expand=True)

        # Right panel
        right = tk.Frame(content, bg=BG_CARD, width=290)
        right.pack(side='right', fill='y')
        right.pack_propagate(False)

        tk.Label(right, text="Currently Detecting:",
                 font=('Arial', 9, 'bold'),
                 bg=BG_CARD, fg=TEXT_SECONDARY).pack(pady=(12, 2))

        self.message_label = tk.Label(right, text="Show gesture",
                                      font=('Arial', 16, 'bold'),
                                      bg=BG_CARD, fg=TEXT_WHITE,
                                      wraplength=260, height=2)
        self.message_label.pack(pady=5)

        self.status_label = tk.Label(right, text="Ready to recognize",
                                     font=('Arial', 9), bg=BG_CARD,
                                     fg=TEXT_SECONDARY, wraplength=260)
        self.status_label.pack(pady=5)

        tk.Label(right, text="Hold Progress:",
                 font=('Arial', 8), bg=BG_CARD, fg=TEXT_SECONDARY).pack(pady=(10, 2))
        self.progress = ttk.Progressbar(right, length=255, mode='determinate')
        self.progress.pack(pady=2)

        tk.Frame(right, bg=BORDER, height=1).pack(fill='x', padx=15, pady=10)

        self.repeat_btn = tk.Button(right, text="🔄  REPEAT LAST MESSAGE",
                                    command=self.repeat_last_message,
                                    font=FONT_BTN, bg=BLUE, fg=TEXT_WHITE,
                                    activebackground=BLUE_HOVER,
                                    width=24, height=2, cursor='hand2',
                                    relief='flat', state='disabled')
        self.repeat_btn.pack(pady=10)

        tk.Frame(right, bg=BORDER, height=1).pack(fill='x', padx=15, pady=10)

        tk.Label(right, text="Available Gestures:",
                 font=('Arial', 9, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(5, 2))
        tk.Label(right,
                 text="HELP  •  YES  •  NO\nPAIN  •  WATER  •  FOOD\nMEDICINE  •  TOILET\nTHANK YOU",
                 font=('Arial', 9), bg=BG_CARD,
                 fg=TEXT_SECONDARY, justify='center').pack(pady=5)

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

        tk.Button(btn_c, text="⬅  BACK",
                  command=self.back_to_main,
                  font=FONT_BTN, bg=BG_HOVER, fg=TEXT_WHITE,
                  activebackground=BORDER, width=12, height=2,
                  cursor='hand2', relief='flat').grid(row=0, column=0, padx=8)

        tk.Button(btn_c, text="🖼️  PICTURES",
                  command=self.open_picture_communication,
                  font=FONT_BTN, bg=PURPLE, fg=TEXT_WHITE,
                  activebackground='#7048c8', width=14, height=2,
                  cursor='hand2', relief='flat').grid(row=0, column=1, padx=8)

        # Confirmed gesture display
        gest_frame = tk.Frame(btn_c, bg=BG_PANEL, relief='solid', bd=1)
        gest_frame.grid(row=0, column=2, padx=15)
        tk.Label(gest_frame, text="Last Confirmed:",
                 font=('Arial', 8), bg=BG_PANEL,
                 fg=TEXT_SECONDARY).pack(pady=(5, 0))
        self.bottom_gesture_label = tk.Label(gest_frame, text="(None yet)",
                                             font=('Arial', 18, 'bold'),
                                             bg=BG_PANEL, fg=TEXT_GREEN,
                                             width=12, height=1)
        self.bottom_gesture_label.pack(pady=(0, 5))

        tk.Button(btn_c, text="⚠  EMERGENCY",
                  command=self.app_controller.show_emergency,
                  font=FONT_BTN, bg=RED, fg=TEXT_WHITE,
                  activebackground=RED_HOVER, width=14, height=2,
                  cursor='hand2', relief='flat').grid(row=0, column=3, padx=8)

    def show(self):
        super().show()
        self.start_camera_feed()

    def hide(self):
        self.stop_camera_feed()
        super().hide()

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
        model = self.app_controller.model
        if not camera or not detector or not model:
            self.update_id = self.after(100, self.update_camera)
            return
        success, frame = camera.get_frame()
        if success:
            detected, landmarks, annotated = detector.detect_hands(frame)
            if detected:
                arr = detector.get_landmark_array()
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
                cv2.putText(frame, "NO HAND DETECTED", (100, 240),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
                cv2.putText(frame, "Show hand in frame", (120, 290),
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
            self.app_controller.audio.speak_gesture(gesture_name, wait=True)
            self.speaking = False
            self.current_gesture = None
            self.gesture_start_time = None
        self.last_spoken_gesture = gesture_name
        threading.Thread(target=speak_thread, daemon=True).start()

    def repeat_last_message(self):
        if self.last_confirmed_gesture and not self.speaking:
            self.speak_gesture(self.last_confirmed_gesture)
            self.bottom_gesture_label.config(fg=ORANGE)
            self.after(500, lambda: self.bottom_gesture_label.config(fg=TEXT_GREEN))

    def back_to_main(self):
        self.app_controller.show_welcome()

    def open_picture_communication(self):
        self.stop_camera_feed()
        self.app_controller.show_picture_gallery()

    def cleanup(self):
        self.stop_camera_feed()



# ======================================================================================
# ======================================================================================
# ======================================================================================
# ======================================================================================
# ======================================================================================
# ======================================================================================
# ======================================================================================
# ui/guest_communication.py
# import tkinter as tk
# from tkinter import ttk
# import cv2
# from PIL import Image, ImageTk
# import threading
# import time

# from ui.base_screen import BaseScreen
# from ui.theme import *


# class GuestCommunicationScreen(BaseScreen):
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)

#         # ===== Gesture / State Tracking =====
#         self.current_gesture = None
#         self.gesture_start_time = None
#         self.last_spoken_gesture = None
#         self.last_confirmed_gesture = None
#         self.speaking = False

#         # ===== Config =====
#         self.HOLD_TIME = 1.5
#         self.CONFIDENCE_THRESHOLD = 70

#         # ===== Camera =====
#         self.camera_running = False
#         self.update_id = None

#         self.create_widgets()

#     # =====================================================
#     # UI
#     # =====================================================
#     def create_widgets(self):
#         # Title
#         title_frame = tk.Frame(self, bg=BG_PANEL, height=65)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)

#         tk.Label(
#             title_frame,
#             text="🤚  GUEST COMMUNICATION MODE",
#             font=('Arial', 18, 'bold'),
#             bg=BG_PANEL,
#             fg=TEXT_WHITE
#         ).pack(pady=16)

#         # Body
#         content = tk.Frame(self, bg=BG_MAIN)
#         content.pack(fill='both', expand=True, padx=10, pady=10)

#         # Camera
#         cam = tk.Frame(content, bg='black')
#         cam.pack(side='left', fill='both', expand=True, padx=(0, 8))

#         self.camera_label = tk.Label(cam, bg='black')
#         self.camera_label.pack(fill='both', expand=True)

#         # Right Panel
#         right = tk.Frame(content, bg=BG_CARD, width=290)
#         right.pack(side='right', fill='y')
#         right.pack_propagate(False)

#         tk.Label(
#             right, text="Currently Detecting:",
#             font=('Arial', 9, 'bold'),
#             bg=BG_CARD, fg=TEXT_SECONDARY
#         ).pack(pady=(12, 2))

#         self.message_label = tk.Label(
#             right, text="Show gesture",
#             font=('Arial', 16, 'bold'),
#             bg=BG_CARD, fg=TEXT_WHITE,
#             wraplength=260, height=2
#         )
#         self.message_label.pack(pady=5)

#         self.status_label = tk.Label(
#             right, text="Ready to recognize",
#             font=('Arial', 9),
#             bg=BG_CARD, fg=TEXT_SECONDARY,
#             wraplength=260
#         )
#         self.status_label.pack(pady=5)

#         tk.Label(
#             right, text="Hold Progress:",
#             font=('Arial', 8),
#             bg=BG_CARD, fg=TEXT_SECONDARY
#         ).pack(pady=(10, 2))

#         self.progress = ttk.Progressbar(right, length=255, mode='determinate')
#         self.progress.pack(pady=2)

#         tk.Frame(right, bg=BORDER, height=1).pack(fill='x', padx=15, pady=10)

#         self.repeat_btn = tk.Button(
#             right,
#             text="🔄  REPEAT LAST MESSAGE",
#             command=self.repeat_last_message,
#             font=FONT_BTN,
#             bg=BLUE, fg=TEXT_WHITE,
#             activebackground=BLUE_HOVER,
#             width=24, height=2,
#             cursor='hand2',
#             relief='flat',
#             state='disabled'
#         )
#         self.repeat_btn.pack(pady=10)

#         tk.Frame(right, bg=BORDER, height=1).pack(fill='x', padx=15, pady=10)

#         tk.Label(
#             right, text="Available Gestures:",
#             font=('Arial', 9, 'bold'),
#             bg=BG_CARD, fg=TEXT_WHITE
#         ).pack(pady=(5, 2))

#         tk.Label(
#             right,
#             text="HELP  •  YES  •  NO\nPAIN  •  WATER  •  FOOD\nMEDICINE  •  TOILET\nTHANK YOU",
#             font=('Arial', 9),
#             bg=BG_CARD, fg=TEXT_SECONDARY,
#             justify='center'
#         ).pack(pady=5)

#         tk.Frame(right, bg=BORDER, height=1).pack(fill='x', padx=15, pady=10)

#         tk.Label(
#             right,
#             text="📝  Instructions:\n"
#                  "1. Show gesture\n"
#                  "2. Hold 1.5 seconds\n"
#                  "3. Wait for audio\n"
#                  "4. Check bottom bar",
#             font=('Arial', 8),
#             bg=BG_CARD, fg=TEXT_SECONDARY,
#             justify='left'
#         ).pack(pady=5)

#         # ===== Bottom Bar =====
#         bottom = tk.Frame(self, bg=BOTTOM_BG, height=80)
#         bottom.pack(fill='x', side='bottom')
#         bottom.pack_propagate(False)

#         btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
#         btn_c.place(relx=0.5, rely=0.5, anchor='center')

#         tk.Button(
#             btn_c, text="⬅  BACK",
#             command=self.back_to_main,
#             font=FONT_BTN,
#             bg=BG_HOVER, fg=TEXT_WHITE,
#             activebackground=BORDER,
#             width=12, height=2,
#             cursor='hand2',
#             relief='flat'
#         ).grid(row=0, column=0, padx=8)

#         tk.Button(
#             btn_c, text="🖼️  PICTURES",
#             command=self.open_picture_communication,
#             font=FONT_BTN,
#             bg=PURPLE, fg=TEXT_WHITE,
#             activebackground='#7048c8',
#             width=14, height=2,
#             cursor='hand2',
#             relief='flat'
#         ).grid(row=0, column=1, padx=8)

#         # Confirmed Gesture (STABLE)
#         gest_frame = tk.Frame(btn_c, bg=BG_PANEL, relief='solid', bd=1)
#         gest_frame.grid(row=0, column=2, padx=15)

#         tk.Label(
#             gest_frame, text="Last Confirmed:",
#             font=('Arial', 8),
#             bg=BG_PANEL, fg=TEXT_SECONDARY
#         ).pack(pady=(5, 0))

#         self.bottom_gesture_label = tk.Label(
#             gest_frame, text="(None yet)",
#             font=('Arial', 18, 'bold'),
#             bg=BG_PANEL, fg=TEXT_GREEN,
#             width=12, height=1
#         )
#         self.bottom_gesture_label.pack(pady=(0, 5))

#         tk.Button(
#             btn_c, text="⚠  EMERGENCY",
#             command=self.app_controller.show_emergency,
#             font=FONT_BTN,
#             bg=RED, fg=TEXT_WHITE,
#             activebackground=RED_HOVER,
#             width=14, height=2,
#             cursor='hand2',
#             relief='flat'
#         ).grid(row=0, column=3, padx=8)

#     # =====================================================
#     # Screen Lifecycle
#     # =====================================================
#     def show(self):
#         super().show()
#         self.start_camera_feed()

#     def hide(self):
#         self.stop_camera_feed()
#         super().hide()

#     # =====================================================
#     # Camera Logic
#     # =====================================================
#     def start_camera_feed(self):
#         if not self.camera_running:
#             self.camera_running = True
#             self.update_camera()

#     def stop_camera_feed(self):
#         self.camera_running = False
#         if self.update_id:
#             self.after_cancel(self.update_id)
#             self.update_id = None

#     def update_camera(self):
#         if not self.camera_running:
#             return

#         camera = self.app_controller.camera
#         detector = self.app_controller.detector
#         model = self.app_controller.model

#         if not camera or not detector or not model:
#             self.update_id = self.after(100, self.update_camera)
#             return

#         success, frame = camera.get_frame()

#         if success:
#             detected, _, annotated = detector.detect_hands(frame)

#             if detected:
#                 arr = detector.get_landmark_array()
#                 prediction = model.predict([arr])[0]
#                 confidence = model.predict_proba([arr]).max() * 100

#                 if prediction != self.current_gesture:
#                     self.current_gesture = prediction
#                     self.gesture_start_time = time.time()

#                 hold_duration = time.time() - self.gesture_start_time
#                 hold_progress = min((hold_duration / self.HOLD_TIME) * 100, 100)

#                 self.message_label.config(text=prediction)
#                 self.progress['value'] = hold_progress

#                 is_confirmed = (
#                     hold_duration >= self.HOLD_TIME and
#                     confidence >= self.CONFIDENCE_THRESHOLD and
#                     not self.speaking and
#                     prediction != self.last_confirmed_gesture
#                 )

#                 if is_confirmed:
#                     self.status_label.config(
#                         text="✓ CONFIRMED! Speaking...",
#                         fg=TEXT_GREEN
#                     )
#                     self.speak_gesture(prediction)
#                     self.repeat_btn.config(state='normal')

#                 elif confidence < self.CONFIDENCE_THRESHOLD:
#                     self.status_label.config(
#                         text=f"Low confidence ({confidence:.0f}%)\nAdjust hand",
#                         fg=ORANGE
#                     )
#                 else:
#                     self.status_label.config(
#                         text=f"Hold steady... ({confidence:.0f}%)",
#                         fg=BLUE_HOVER
#                     )

#                 color = (0, 255, 0) if confidence >= self.CONFIDENCE_THRESHOLD else (0, 165, 255)
#                 cv2.putText(annotated, prediction, (20, 60),
#                             cv2.FONT_HERSHEY_SIMPLEX, 2.0, color, 4)
#                 cv2.putText(annotated, f"{confidence:.0f}%", (20, 110),
#                             cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

#                 frame_to_show = annotated

#             else:
#                 self.message_label.config(text="No hand")
#                 self.status_label.config(text="Show hand clearly", fg=TEXT_RED)
#                 self.progress['value'] = 0
#                 self.current_gesture = None
#                 self.gesture_start_time = None

#                 cv2.putText(frame, "NO HAND DETECTED", (100, 240),
#                             cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
#                 cv2.putText(frame, "Show hand in frame", (120, 290),
#                             cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2)

#                 frame_to_show = frame

#             frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
#             img = Image.fromarray(frame_rgb).resize((750, 540))
#             photo = ImageTk.PhotoImage(image=img)

#             self.camera_label.config(image=photo)
#             self.camera_label.image = photo

#         self.update_id = self.after(30, self.update_camera)

#     # =====================================================
#     # Audio / Actions
#     # =====================================================
#     def speak_gesture(self, gesture_name):
#         def speak_thread():
#             self.speaking = True
#             self.app_controller.audio.speak_gesture(gesture_name, wait=True)
#             self.speaking = False

#             # ✅ LOCK CONFIRMED GESTURE AFTER AUDIO
#             self.last_confirmed_gesture = gesture_name
#             self.bottom_gesture_label.config(
#                 text=gesture_name,
#                 fg=TEXT_GREEN
#             )

#             # Force re-show
#             self.current_gesture = None
#             self.gesture_start_time = None
#             self.progress['value'] = 0

#         self.last_spoken_gesture = gesture_name
#         threading.Thread(target=speak_thread, daemon=True).start()

#     def repeat_last_message(self):
#         if self.last_confirmed_gesture and not self.speaking:
#             self.speak_gesture(self.last_confirmed_gesture)
#             self.bottom_gesture_label.config(fg=ORANGE)
#             self.after(500, lambda: self.bottom_gesture_label.config(fg=TEXT_GREEN))

#     def back_to_main(self):
#         self.app_controller.show_welcome()

#     def open_picture_communication(self):
#         self.stop_camera_feed()
#         self.app_controller.show_picture_gallery()

#     def cleanup(self):
#         self.stop_camera_feed()
# # ui/account_creation_step3.py
# # ============================================================
# # ACCOUNT CREATION - STEP 3: GESTURE PRACTICE
# # ============================================================
# # Practice 3 essential gestures to build confidence
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox
# import cv2
# from PIL import Image, ImageTk
# import time
# from ui.base_screen import BaseScreen

# class AccountCreationStep3(BaseScreen):
#     """Step 3: Practice essential gestures."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
        
#         # Practice gestures
#         self.practice_gestures = ['HELP', 'WATER', 'THANK_YOU']
#         self.current_gesture_index = 0
#         self.gesture_results = {}
        
#         self.camera_running = False
#         self.update_id = None
#         self.practicing = False
        
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create practice UI."""
        
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
        
#         tk.Label(
#             title_frame,
#             text="CREATE ACCOUNT - STEP 3 OF 4",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=40, pady=20)
        
#         # Instruction panel
#         info_panel = tk.Frame(main_container, bg='#3498db', relief='solid', bd=2)
#         info_panel.pack(fill='x', pady=(0, 15))
        
#         tk.Label(
#             info_panel,
#             text="PRACTICE BASIC GESTURES",
#             font=('Arial', 16, 'bold'),
#             bg='#3498db',
#             fg='white'
#         ).pack(pady=(10, 5))
        
#         tk.Label(
#             info_panel,
#             text="Let's practice 3 essential gestures to ensure everything works!\n"
#                  "You'll learn the rest as you use the app.",
#             font=('Arial', 11),
#             bg='#3498db',
#             fg='white',
#             justify='center'
#         ).pack(pady=(0, 10))
        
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
        
#         # Current gesture
#         tk.Label(
#             progress_panel,
#             text="Current Gesture:",
#             font=('Arial', 11, 'bold'),
#             bg='white',
#             fg='#7f8c8d'
#         ).pack(pady=(15, 5))
        
#         self.gesture_name_label = tk.Label(
#             progress_panel,
#             text="HELP",
#             font=('Arial', 24, 'bold'),
#             bg='white',
#             fg='#2c3e50'
#         )
#         self.gesture_name_label.pack(pady=5)
        
#         # Gesture description
#         self.gesture_desc_label = tk.Label(
#             progress_panel,
#             text="",
#             font=('Arial', 10),
#             bg='white',
#             fg='#34495e',
#             wraplength=260,
#             justify='center'
#         )
#         self.gesture_desc_label.pack(pady=(0, 10))
        
#         # Progress
#         tk.Label(
#             progress_panel,
#             text="Progress:",
#             font=('Arial', 11, 'bold'),
#             bg='white',
#             fg='#2c3e50'
#         ).pack(pady=(10, 5))
        
#         self.progress_label = tk.Label(
#             progress_panel,
#             text="Gesture 1 of 3",
#             font=('Arial', 14, 'bold'),
#             bg='white',
#             fg='#e67e22'
#         )
#         self.progress_label.pack(pady=5)
        
#         # Results display
#         self.results_frame = tk.Frame(progress_panel, bg='white')
#         self.results_frame.pack(pady=10)
        
#         # Status
#         self.status_label = tk.Label(
#             progress_panel,
#             text="Show the gesture and hold for 2 seconds",
#             font=('Arial', 10),
#             bg='white',
#             fg='#7f8c8d',
#             wraplength=260
#         )
#         self.status_label.pack(pady=(15, 10))
        
#         # Practice button
#         self.practice_btn = tk.Button(
#             progress_panel,
#             text="▶ START PRACTICE",
#             command=self.start_practice,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=20,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         )
#         self.practice_btn.pack(pady=10)
        
#         # Bottom buttons
#         bottom_frame = tk.Frame(self, bg='#34495e', height=70)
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
#             width=15,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
        
#         tk.Button(
#             button_container,
#             text="SKIP PRACTICE",
#             command=self.skip_practice,
#             font=('Arial', 11, 'bold'),
#             bg='#e67e22',
#             fg='white',
#             activebackground='#d35400',
#             width=15,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
        
#         self.continue_btn = tk.Button(
#             button_container,
#             text="CONTINUE →",
#             command=self.finish_practice,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=15,
#             height=2,
#             cursor='hand2',
#             relief='flat',
#             state='disabled'
#         )
#         self.continue_btn.pack(side='left', padx=10)
    
#     def show(self):
#         """Start camera when showing."""
#         super().show()
#         self.reset_practice()
#         self.start_camera_feed()
#         self.update_gesture_display()
    
#     def hide(self):
#         """Stop camera when hiding."""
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
            
#             if detected and self.practicing:
#                 landmark_array = detector.get_landmark_array()
#                 prediction = model.predict([landmark_array])[0]
#                 confidence = model.predict_proba([landmark_array]).max() * 100
                
#                 current_gesture = self.practice_gestures[self.current_gesture_index]
                
#                 # Check if correct gesture
#                 if prediction == current_gesture and confidence >= 70:
#                     # Mark as successful
#                     self.gesture_results[current_gesture] = {
#                         'success': True,
#                         'confidence': confidence
#                     }
                    
#                     # Visual feedback
#                     cv2.rectangle(annotated, (0, 0), (640, 480), (0, 255, 0), 15)
#                     cv2.putText(
#                         annotated,
#                         f"PERFECT! {confidence:.0f}%",
#                         (100, 240),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         2.0,
#                         (0, 255, 0),
#                         4
#                     )
                    
#                     self.status_label.config(
#                         text=f"✓ {current_gesture} gesture recognized!",
#                         fg='#27ae60'
#                     )
                    
#                     # Move to next gesture
#                     self.after(1500, self.next_gesture)
#                     self.practicing = False
                    
#                 else:
#                     # Show what was detected
#                     color = (0, 165, 255) if confidence < 70 else (0, 255, 255)
#                     cv2.putText(
#                         annotated,
#                         f"Detected: {prediction} ({confidence:.0f}%)",
#                         (10, 50),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         0.8,
#                         color,
#                         2
#                     )
#                     cv2.putText(
#                         annotated,
#                         f"Show: {current_gesture}",
#                         (10, 90),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         0.8,
#                         (255, 255, 255),
#                         2
#                     )
                
#                 frame_to_show = annotated
#             else:
#                 if self.practicing:
#                     cv2.putText(
#                         frame,
#                         "SHOW HAND CLEARLY",
#                         (120, 240),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         1.2,
#                         (0, 0, 255),
#                         3
#                     )
                    
#                     current_gesture = self.practice_gestures[self.current_gesture_index]
#                     cv2.putText(
#                         frame,
#                         f"Try: {current_gesture}",
#                         (180, 290),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         1.0,
#                         (255, 255, 255),
#                         2
#                     )
                
#                 frame_to_show = frame
            
#             # Display
#             frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
#             img = Image.fromarray(frame_rgb)
#             img = img.resize((640, 480))
#             photo = ImageTk.PhotoImage(image=img)
            
#             self.camera_label.config(image=photo)
#             self.camera_label.image = photo
        
#         self.update_id = self.after(30, self.update_camera)
    
#     def update_gesture_display(self):
#         """Update the gesture information display."""
#         if self.current_gesture_index >= len(self.practice_gestures):
#             return
        
#         current_gesture = self.practice_gestures[self.current_gesture_index]
        
#         # Gesture descriptions
#         descriptions = {
#             'HELP': 'Extend thumb and pinky,\ncurl other fingers',
#             'WATER': 'Cup shape with fingers,\nlike holding a glass',
#             'THANK_YOU': 'Open palm,\nfingers relaxed and apart'
#         }
        
#         self.gesture_name_label.config(text=current_gesture)
#         self.gesture_desc_label.config(text=descriptions.get(current_gesture, ''))
#         self.progress_label.config(
#             text=f"Gesture {self.current_gesture_index + 1} of {len(self.practice_gestures)}"
#         )
        
#         # Update results display
#         for widget in self.results_frame.winfo_children():
#             widget.destroy()
        
#         for idx, gesture in enumerate(self.practice_gestures):
#             if gesture in self.gesture_results:
#                 result = self.gesture_results[gesture]
#                 symbol = "✓"
#                 color = '#27ae60'
#                 conf = f"{result['confidence']:.0f}%"
#             else:
#                 symbol = "○"
#                 color = '#bdc3c7'
#                 conf = "pending"
            
#             result_label = tk.Label(
#                 self.results_frame,
#                 text=f"{symbol} {gesture}: {conf}",
#                 font=('Arial', 10),
#                 bg='white',
#                 fg=color
#             )
#             result_label.pack(anchor='w', padx=20, pady=2)
    
#     def start_practice(self):
#         """Start practicing current gesture."""
#         self.practicing = True
#         self.practice_btn.config(state='disabled')
#         self.status_label.config(
#             text="Show the gesture now...",
#             fg='#3498db'
#         )
#         print(f"[AccountStep3] Practicing: {self.practice_gestures[self.current_gesture_index]}")
    
#     def next_gesture(self):
#         """Move to next gesture."""
#         if not self.camera_running:
#             return  # Screen was hidden, ignore
        
#         self.current_gesture_index += 1
        
#         if self.current_gesture_index >= len(self.practice_gestures):
#             self.practicing = False
#             self.status_label.config(text="✓ All gestures practiced!", fg='#27ae60')
#             self.practice_btn.config(state='disabled')
#             self.continue_btn.config(state='normal')
#             self.progress_label.config(fg='#27ae60')
#             print("[AccountStep3] Practice complete")
#         else:
#             self.update_gesture_display()
#             self.practice_btn.config(state='normal')
#             self.status_label.config(text="Ready for next gesture", fg='#7f8c8d')
    
#     def reset_practice(self):
#         """Reset practice state."""
#         self.current_gesture_index = 0
#         self.gesture_results = {}
#         self.practicing = False
#         self.practice_btn.config(state='normal')
#         self.continue_btn.config(state='disabled')
#         self.status_label.config(
#             text="Show the gesture and hold for 2 seconds",
#             fg='#7f8c8d'
#         )
    
#     def skip_practice(self):
#         """Skip practice step."""
#         result = messagebox.askyesno(
#             "Skip Practice",
#             "Skip gesture practice?\n\n"
#             "Practice helps ensure gestures work correctly.\n"
#             "You can learn gestures as you use the app.",
#             icon='question'
#         )
        
#         if result:
#             print("[AccountStep3] Practice skipped")
#             self.app_controller.account_creation_data['practice_complete'] = False
#             self.app_controller.account_creation_data['practiced_gestures'] = 0
#             self.app_controller.show_account_creation_step4()
    
#     def finish_practice(self):
#         """Save practice results and continue."""
#         practiced_count = len(self.gesture_results)
        
#         print(f"[AccountStep3] Practice complete: {practiced_count}/3 gestures")
        
#         # Save to account creation data
#         self.app_controller.account_creation_data['practice_complete'] = True
#         self.app_controller.account_creation_data['practiced_gestures'] = practiced_count
#         self.app_controller.account_creation_data['practice_results'] = self.gesture_results
        
#         # Proceed to step 4
#         self.app_controller.show_account_creation_step4()
    
#     def go_back(self):
#         """Go back to step 2."""
#         self.app_controller.show_account_creation_step2()
    
#     def cleanup(self):
#         """Cleanup."""
#         self.stop_camera_feed()


# ui/account_creation_step3.py
import tkinter as tk
from tkinter import messagebox
import cv2
from PIL import Image, ImageTk
import time
from ui.base_screen import BaseScreen
from ui.theme import *

class AccountCreationStep3(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.practice_gestures = ['HELP', 'WATER', 'THANK_YOU']
        self.current_gesture_index = 0
        self.gesture_results = {}
        self.camera_running = False
        self.update_id = None
        self.practicing = False
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="CREATE ACCOUNT — STEP 3 OF 4",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=40, pady=20)

        info = tk.Frame(main, bg=BLUE)
        info.pack(fill='x', pady=(0, 15))
        tk.Label(info, text="PRACTICE BASIC GESTURES",
                 font=('Arial', 16, 'bold'), bg=BLUE, fg=TEXT_WHITE).pack(pady=(10, 5))
        tk.Label(info,
                 text="Practice 3 essential gestures to ensure everything works!",
                 font=FONT_BODY, bg=BLUE, fg=TEXT_WHITE).pack(pady=(0, 10))

        content = tk.Frame(main, bg=BG_MAIN)
        content.pack(fill='both', expand=True)

        cam_frame = tk.Frame(content, bg='black')
        cam_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        self.camera_label = tk.Label(cam_frame, bg='black')
        self.camera_label.pack(fill='both', expand=True)

        right = tk.Frame(content, bg=BG_CARD, width=300)
        right.pack(side='right', fill='y')
        right.pack_propagate(False)

        tk.Label(right, text="Current Gesture:", font=('Arial', 11, 'bold'),
                 bg=BG_CARD, fg=TEXT_SECONDARY).pack(pady=(15, 5))
        self.gesture_name_label = tk.Label(right, text="HELP",
                                           font=('Arial', 24, 'bold'),
                                           bg=BG_CARD, fg=TEXT_WHITE)
        self.gesture_name_label.pack(pady=5)
        self.gesture_desc_label = tk.Label(right, text="",
                                           font=('Arial', 10),
                                           bg=BG_CARD, fg=TEXT_SECONDARY,
                                           wraplength=260, justify='center')
        self.gesture_desc_label.pack(pady=(0, 10))

        tk.Label(right, text="Progress:", font=('Arial', 11, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(10, 5))
        self.progress_label = tk.Label(right, text="Gesture 1 of 3",
                                       font=('Arial', 14, 'bold'),
                                       bg=BG_CARD, fg=ORANGE)
        self.progress_label.pack(pady=5)

        self.results_frame = tk.Frame(right, bg=BG_CARD)
        self.results_frame.pack(pady=10)

        self.status_label = tk.Label(right,
                                     text="Show the gesture and hold for 2 seconds",
                                     font=('Arial', 10), bg=BG_CARD,
                                     fg=TEXT_SECONDARY, wraplength=260)
        self.status_label.pack(pady=(15, 10))

        self.practice_btn = tk.Button(right, text="▶  START PRACTICE",
                                      command=self.start_practice,
                                      font=FONT_BTN, bg=GREEN, fg=TEXT_WHITE,
                                      activebackground=GREEN_HOVER,
                                      width=20, height=2,
                                      cursor='hand2', relief='flat')
        self.practice_btn.pack(pady=10)

        bottom = tk.Frame(self, bg=BOTTOM_BG, height=70)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg in [
            ("⬅  BACK",         self.go_back,          BG_HOVER),
            ("SKIP PRACTICE",   self.skip_practice,     ORANGE),
        ]:
            tk.Button(btn_c, text=text, command=cmd,
                      font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                      width=15, height=2,
                      cursor='hand2', relief='flat').pack(side='left', padx=10)

        self.continue_btn = tk.Button(btn_c, text="CONTINUE →",
                                      command=self.finish_practice,
                                      font=FONT_BTN, bg=GREEN, fg=TEXT_WHITE,
                                      activebackground=GREEN_HOVER,
                                      width=15, height=2,
                                      cursor='hand2', relief='flat',
                                      state='disabled')
        self.continue_btn.pack(side='left', padx=10)

    def show(self):
        super().show()
        self.reset_practice()
        self.start_camera_feed()
        self.update_gesture_display()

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
            
            # Always show annotated frame so landmarks are always visible
            if detected:
                if self.practicing:
                    arr = detector.get_landmark_array()
                    try:
                        prediction = model.predict([arr])[0]
                        confidence = model.predict_proba([arr]).max() * 100
                        current = self.practice_gestures[self.current_gesture_index]
                        cv2.putText(annotated, f"Show: {current}",
                                    (10, 50), cv2.FONT_HERSHEY_SIMPLEX,
                                    1.0, (255, 255, 0), 2)
                        cv2.putText(annotated, f"Detected: {prediction} ({confidence:.0f}%)",
                                    (10, 90), cv2.FONT_HERSHEY_SIMPLEX,
                                    0.8, (0, 165, 255), 2)
                        if prediction == current and confidence >= 70:
                            self.gesture_results[current] = {
                                'success': True, 'confidence': confidence}
                            cv2.rectangle(annotated, (0,0), (640,480), (0,255,0), 15)
                            cv2.putText(annotated, f"PERFECT!",
                                        (200, 240), cv2.FONT_HERSHEY_SIMPLEX,
                                        2.5, (0, 255, 0), 5)
                            self.status_label.config(
                                text=f"✓ {current} recognized!", fg=TEXT_GREEN)
                            self.after(1500, self.next_gesture)
                            self.practicing = False
                        else:
                            self.status_label.config(
                                text=f"Keep showing {current}...", fg=BLUE_HOVER)
                    except Exception as e:
                        print(f"[Practice] Prediction error: {e}")
                frame_to_show = annotated
            else:
                if self.practicing:
                    cv2.putText(frame, "SHOW HAND CLEARLY", (120, 240),
                                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
                    self.status_label.config(text="No hand visible", fg=TEXT_RED)
                frame_to_show = frame

            frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            img = img.resize((640, 480))
            photo = ImageTk.PhotoImage(image=img)
            self.camera_label.config(image=photo)
            self.camera_label.image = photo
        self.update_id = self.after(30, self.update_camera)

   
    def update_gesture_display(self):
        if self.current_gesture_index >= len(self.practice_gestures):
            return
        current = self.practice_gestures[self.current_gesture_index]
        descs = {
            'HELP':     'Extend thumb and pinky,\ncurl other fingers',
            'WATER':    'Cup shape with fingers,\nlike holding a glass',
            'THANK_YOU':'Open palm,\nfingers relaxed and apart'
        }
        self.gesture_name_label.config(text=current)
        self.gesture_desc_label.config(text=descs.get(current, ''))
        self.progress_label.config(
            text=f"Gesture {self.current_gesture_index + 1} of {len(self.practice_gestures)}")
        for w in self.results_frame.winfo_children():
            w.destroy()
        for g in self.practice_gestures:
            if g in self.gesture_results:
                sym, color = "✓", TEXT_GREEN
                conf = f"{self.gesture_results[g]['confidence']:.0f}%"
            else:
                sym, color, conf = "○", TEXT_MUTED, "pending"
            tk.Label(self.results_frame, text=f"{sym} {g}: {conf}",
                     font=('Arial', 10), bg=BG_CARD,
                     fg=color).pack(anchor='w', padx=20, pady=2)

    def start_practice(self):
        self.practicing = True
        self.practice_btn.config(state='disabled')
        self.status_label.config(text="Show the gesture now...", fg=BLUE_HOVER)

    def next_gesture(self):
        if not self.camera_running:
            return
        self.current_gesture_index += 1
        if self.current_gesture_index >= len(self.practice_gestures):
            self.practicing = False
            self.status_label.config(text="✓ All gestures practiced!", fg=TEXT_GREEN)
            self.practice_btn.config(state='disabled')
            self.continue_btn.config(state='normal')
            self.progress_label.config(fg=TEXT_GREEN)
        else:
            self.update_gesture_display()
            self.practice_btn.config(state='normal')
            self.status_label.config(text="Ready for next gesture", fg=TEXT_SECONDARY)

    def reset_practice(self):
        self.current_gesture_index = 0
        self.gesture_results = {}
        self.practicing = False
        self.practice_btn.config(state='normal')
        self.continue_btn.config(state='disabled')
        self.status_label.config(text="Show the gesture and hold for 2 seconds", fg=TEXT_SECONDARY)

    def skip_practice(self):
        if messagebox.askyesno("Skip Practice", "Skip gesture practice?", icon='question'):
            self.app_controller.account_creation_data['practice_complete'] = False
            self.app_controller.account_creation_data['practiced_gestures'] = 0
            self.app_controller.show_account_creation_step4()

    def finish_practice(self):
        practiced_count = len(self.gesture_results)
        self.app_controller.account_creation_data['practice_complete'] = True
        self.app_controller.account_creation_data['practiced_gestures'] = practiced_count
        self.app_controller.account_creation_data['practice_results'] = self.gesture_results
        self.app_controller.show_account_creation_step4()

    def go_back(self):
        self.app_controller.show_account_creation_step2()

    def cleanup(self):
        self.stop_camera_feed()
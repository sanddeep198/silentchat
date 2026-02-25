# # ui/custom_gesture_step3.py
# # ============================================================
# # CUSTOM GESTURE TRAINING - STEP 3: TEST ACCURACY
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox
# import cv2
# from PIL import Image, ImageTk
# import time
# import numpy as np
# from ui.base_screen import BaseScreen

# class CustomGestureStep3(BaseScreen):
#     """Step 3: Test the custom gesture accuracy."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
        
#         self.test_results = []
#         self.camera_running = False
#         self.update_id = None
#         self.testing = False
#         self.test_start_time = None
        
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create testing interface."""
        
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
        
#         tk.Label(
#             title_frame,
#             text="TRAIN CUSTOM GESTURE - STEP 3 OF 4",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content
#         # main_container = tk.Frame(self, bg='#ecf0f1')
#         # main_container.pack(fill='both', expand=True, padx=30, pady=20)

#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=30, pady=(20, 10))
        
#         # Info panel
#         # info_panel = tk.Frame(main_container, bg='#3498db', relief='solid', bd=2)
#         # info_panel.pack(fill='x', pady=(0, 15))
#         info_panel = tk.Frame(main_container, bg='#3498db', relief='solid', bd=2)
#         info_panel.pack(fill='x', pady=(0, 15))

        
#         self.gesture_name_label = tk.Label(
#             info_panel,
#             text="TEST: YOUR_GESTURE",
#             font=('Arial', 16, 'bold'),
#             bg='#3498db',
#             fg='white'
#         )
#         self.gesture_name_label.pack(pady=(10, 5))
        
#         tk.Label(
#             info_panel,
#             text="Test your gesture 3 times to check if it's being recognized.\n"
#                  "Hold steady for 2 seconds each time.",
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
        
#         # Right - Results panel
#         results_panel = tk.Frame(content, bg='white', relief='solid', bd=2, width=300)
#         results_panel.pack(side='right', fill='y')
#         results_panel.pack_propagate(False)
        
#         tk.Label(
#             results_panel,
#             text="Test Results:",
#             font=('Arial', 12, 'bold'),
#             bg='white',
#             fg='#2c3e50'
#         ).pack(pady=(15, 10))
        
#         # Test results display
#         self.results_frame = tk.Frame(results_panel, bg='white')
#         self.results_frame.pack(pady=10)
        
#         # Status
#         self.status_label = tk.Label(
#             results_panel,
#             text="Press START to begin testing",
#             font=('Arial', 10),
#             bg='white',
#             fg='#7f8c8d',
#             wraplength=260
#         )
#         self.status_label.pack(pady=(20, 10))
        
#         # Start button
#         self.start_btn = tk.Button(
#             results_panel,
#             text="▶ START TEST",
#             command=self.start_testing,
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
        
#         # Instructions
#         tk.Label(
#             results_panel,
#             text="Instructions:",
#             font=('Arial', 11, 'bold'),
#             bg='white',
#             fg='#2c3e50'
#         ).pack(pady=(20, 5))
        
#         instructions = [
#             "1. Press START TEST",
#             "2. Perform your gesture",
#             "3. Hold for 2 seconds",
#             "4. Wait for confirmation",
#             "5. Repeat 3 times total"
#         ]
        
#         for instruction in instructions:
#             tk.Label(
#                 results_panel,
#                 text=instruction,
#                 font=('Arial', 9),
#                 bg='white',
#                 fg='#34495e',
#                 anchor='w'
#             ).pack(anchor='w', padx=20, pady=2)
        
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
#             text="SKIP TEST",
#             command=self.skip_testing,
#             font=('Arial', 11, 'bold'),
#             bg='#e67e22',
#             fg='white',
#             activebackground='#d35400',
#             width=12,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
        
#         self.continue_btn = tk.Button(
#             button_container,
#             text="CONTINUE →",
#             command=self.finish_testing,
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
#         self.reset_testing()
#         self.update_gesture_name()
#         self.start_camera_feed()
#         self.update_sample_info() 
    
#     def hide(self):
#         """Stop camera when hiding."""
#         self.stop_camera_feed()
#         super().hide()
    
#     def update_sample_info(self):
#         """Update info panel with sample count details."""
#         data = self.app_controller.custom_gesture_data
#         if data and 'sample_count' in data:
#             sample_count = data['sample_count']
            
#             # Predict accuracy based on sample count
#             if sample_count >= 70:
#                 accuracy_range = "90-95%"
#                 quality = "Excellent"
#             elif sample_count >= 50:
#                 accuracy_range = "85-90%"
#                 quality = "Good"
#             elif sample_count >= 30:
#                 accuracy_range = "75-80%"
#                 quality = "Fair"
#             else:
#                 accuracy_range = "60-75%"
#                 quality = "Poor"
            
#             # Update info label
#             name = data.get('name', 'YOUR_GESTURE')
#             self.gesture_name_label.config(
#                 text=f"TEST: {name}\n({sample_count} samples recorded - {quality} quality)"
#             )

#     def update_gesture_name(self):
#         """Update display with gesture name."""
#         data = self.app_controller.custom_gesture_data
#         if data:
#             name = data.get('name', 'YOUR_GESTURE')
#             self.gesture_name_label.config(text=f"TEST: {name}")
    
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
            
#             if detected and self.testing:
#                 # Simulate recognition (since we don't have trained model yet)
#                 # In real implementation, this would check against trained samples
                
#                 if self.test_start_time is None:
#                     self.test_start_time = time.time()
                
#                 hold_duration = time.time() - self.test_start_time
                
#                 # After 2 seconds of holding, count as successful
#                 if hold_duration >= 2.0 and len(self.test_results) < 3:
#                     # Gesture held successfully - record as confirmed hold
#                     accuracy = 100  # Means: gesture was held, not a real accuracy score
                    
#                     self.test_results.append(accuracy)
                    
#                     # Visual feedback
#                     cv2.rectangle(annotated, (0, 0), (640, 480), (0, 255, 0), 15)
#                     cv2.putText(
#                         annotated,
#                         f"SUCCESS! {accuracy}%",
#                         (100, 240),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         2.0,
#                         (0, 255, 0),
#                         4
#                     )
                    
#                     # Update results display
#                     self.update_results_display()
                    
#                     # Reset for next test
#                     self.test_start_time = None
                    
#                     if len(self.test_results) >= 3:
#                         self.testing = False
#                         self.start_btn.config(state='disabled')
#                         self.continue_btn.config(state='normal')
#                         self.status_label.config(
#                             text="✓ Testing complete!",
#                             fg='#27ae60'
#                         )
#                     else:
#                         self.status_label.config(
#                             text=f"Test {len(self.test_results) + 1}/3 - Hold gesture...",
#                             fg='#3498db'
#                         )
#                 else:
#                     # Show hold progress
#                     cv2.putText(
#                         annotated,
#                         f"Hold... {hold_duration:.1f}s / 2.0s",
#                         (150, 240),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         1.0,
#                         (255, 255, 0),
#                         2
#                     )
                
#                 frame_to_show = annotated
#             else:
#                 if self.testing:
#                     cv2.putText(
#                         frame,
#                         "SHOW YOUR GESTURE",
#                         (120, 240),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         1.2,
#                         (0, 0, 255),
#                         3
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
    
#     def update_results_display(self):
#         """Update the test results display."""
#         for widget in self.results_frame.winfo_children():
#             widget.destroy()
        
#         for idx, accuracy in enumerate(self.test_results):
#             result_frame = tk.Frame(self.results_frame, bg='white')
#             result_frame.pack(fill='x', pady=5)
            
#             tk.Label(
#                 result_frame,
#                 text=f"Test {idx + 1}:",
#                 font=('Arial', 11, 'bold'),
#                 bg='white',
#                 fg='#2c3e50',
#                 width=8
#             ).pack(side='left')
            


#             tk.Label(
#                 result_frame,
#                 text="✓ Held",
#                 font=('Arial', 14, 'bold'),
#                 bg='white',
#                 fg='#27ae60'
#             ).pack(side='left', padx=10)

#             tk.Label(
#                 result_frame,
#                 text="Gesture detected",
#                 font=('Arial', 9),
#                 bg='white',
#                 fg='#27ae60'
#             ).pack(side='left')
            
#         # Average
#         if self.test_results:
#             avg = sum(self.test_results) / len(self.test_results)
            
#             tk.Label(
#                 self.results_frame,
#                 text=f"Completed: {len(self.test_results)}/3 holds",
#                 font=('Arial', 12, 'bold'),
#                 bg='white',
#                 fg='#27ae60' if avg >= 85 else '#e67e22'
#             ).pack(pady=(15, 0))
    
#     def start_testing(self):
#         """Start testing."""
#         self.testing = True
#         self.test_start_time = None
#         self.start_btn.config(state='disabled')
#         self.status_label.config(
#             text="Test 1/3 - Show your gesture...",
#             fg='#3498db'
#         )
#         print("[CustomGesture] Started testing")
    
#     def reset_testing(self):
#         """Reset testing state."""
#         self.test_results = []
#         self.testing = False
#         self.test_start_time = None
#         self.status_label.config(
#             text="Press START to begin testing",
#             fg='#7f8c8d'
#         )
#         self.start_btn.config(state='normal')
#         self.continue_btn.config(state='disabled')
        
#         for widget in self.results_frame.winfo_children():
#             widget.destroy()
    
#     def skip_testing(self):
#         """Skip testing."""
#         result = messagebox.askyesno(
#             "Skip Testing",
#             "Skip gesture testing?\n\n"
#             "Testing helps verify your gesture\n"
#             "is being recognized correctly.\n\n"
#             "Skip anyway?",
#             icon='question'
#         )
        
#         if result:
#             print("[CustomGesture] Testing skipped")
#             self.app_controller.custom_gesture_data['test_results'] = []
#             self.app_controller.show_custom_gesture_step4()
    
#     def finish_testing(self):
#         """Save results and continue."""
#         if len(self.test_results) < 3:
#             messagebox.showwarning(
#                 "Incomplete",
#                 "Please complete all 3 tests."
#             )
#             return
        
#         avg_accuracy = sum(self.test_results) / len(self.test_results)
        
#         print(f"[CustomGesture] Testing complete: Average {avg_accuracy:.1f}%")
        
#         # Save to data
#         self.app_controller.custom_gesture_data['test_results'] = self.test_results
#         self.app_controller.custom_gesture_data['average_accuracy'] = avg_accuracy
        
#         # Proceed to step 4
#         self.app_controller.show_custom_gesture_step4()
    
#     def go_back(self):
#         """Go back to step 2."""
#         self.app_controller.show_custom_gesture_step2()
    
#     def cleanup(self):
#         """Cleanup."""
#         self.stop_camera_feed() 

# ui/custom_gesture_step3.py
import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
import time
from ui.base_screen import BaseScreen
from ui.theme import *

class CustomGestureStep3(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.camera_running = False
        self.update_id = None
        self.testing = False
        self.hold_count = 0
        self.holds_needed = 3
        self.hold_start_time = None
        self.HOLD_DURATION = 2.0
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="TRAIN CUSTOM GESTURE — STEP 3 OF 4",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=30, pady=20)

        info = tk.Frame(main, bg=BLUE)
        info.pack(fill='x', pady=(0, 15))
        self.gesture_name_label = tk.Label(info, text="TEST: YOUR_GESTURE",
                                           font=('Arial', 16, 'bold'),
                                           bg=BLUE, fg=TEXT_WHITE)
        self.gesture_name_label.pack(pady=(10, 5))
        tk.Label(info, text="Confirm your gesture can be detected consistently",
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

        tk.Label(right, text="Hold Test:", font=('Arial', 12, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(15, 5))
        self.hold_label = tk.Label(right, text=f"0 of {self.holds_needed} holds",
                                   font=('Arial', 18, 'bold'),
                                   bg=BG_CARD, fg=ORANGE)
        self.hold_label.pack(pady=5)

        self.hold_progress = ttk.Progressbar(right, length=260, mode='determinate')
        self.hold_progress.pack(pady=10)

        self.results_frame = tk.Frame(right, bg=BG_CARD)
        self.results_frame.pack(pady=10)

        self.status_label = tk.Label(right,
                                     text="Show gesture and hold for 2 seconds",
                                     font=('Arial', 10), bg=BG_CARD,
                                     fg=TEXT_SECONDARY, wraplength=260)
        self.status_label.pack(pady=(15, 10))

        self.test_btn = tk.Button(right, text="▶  START TEST",
                                  command=self.start_test,
                                  font=FONT_BTN, bg=GREEN, fg=TEXT_WHITE,
                                  activebackground=GREEN_HOVER,
                                  width=20, height=2, cursor='hand2', relief='flat')
        self.test_btn.pack(pady=10)

        # Bottom
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=70)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg in [
            ("⬅  BACK",    self.go_back,    BG_HOVER),
            ("SKIP TEST",  self.skip_test,  ORANGE),
        ]:
            tk.Button(btn_c, text=text, command=cmd,
                      font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                      width=14, height=2, cursor='hand2', relief='flat').pack(side='left', padx=10)

        self.continue_btn = tk.Button(btn_c, text="CONTINUE →",
                                      command=self.finish_test,
                                      font=FONT_BTN, bg=GREEN, fg=TEXT_WHITE,
                                      activebackground=GREEN_HOVER,
                                      width=14, height=2, cursor='hand2',
                                      relief='flat', state='disabled')
        self.continue_btn.pack(side='left', padx=10)

    def show(self):
        super().show()
        self.reset_test()
        self.update_gesture_name()
        self.start_camera_feed()

    def hide(self):
        self.stop_camera_feed()
        super().hide()

    def update_gesture_name(self):
        data = self.app_controller.custom_gesture_data
        if data:
            self.gesture_name_label.config(text=f"TEST: {data.get('name','YOUR_GESTURE')}")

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
            if detected and self.testing:
                now = time.time()
                if self.hold_start_time is None:
                    self.hold_start_time = now
                held = now - self.hold_start_time
                progress = min((held / self.HOLD_DURATION) * 100, 100)
                self.hold_progress['value'] = progress
                cv2.putText(annotated, f"Hold: {held:.1f}s",
                            (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
                if held >= self.HOLD_DURATION:
                    self.hold_count += 1
                    self.hold_start_time = None
                    self.hold_progress['value'] = 0
                    self.hold_label.config(
                        text=f"{self.hold_count} of {self.holds_needed} holds")
                    self._update_results()
                    if self.hold_count >= self.holds_needed:
                        self.testing = False
                        self.hold_label.config(fg=TEXT_GREEN)
                        self.status_label.config(text="✓ All holds complete!", fg=TEXT_GREEN)
                        self.test_btn.config(state='disabled')
                        self.continue_btn.config(state='normal')
                    else:
                        self.status_label.config(
                            text=f"✓ Hold {self.hold_count} done! Keep going...", fg=TEXT_GREEN)
                else:
                    self.status_label.config(
                        text=f"Holding... {held:.1f}s / {self.HOLD_DURATION}s", fg=BLUE_HOVER)
                frame_to_show = annotated
            elif not detected and self.testing:
                self.hold_start_time = None
                self.hold_progress['value'] = 0
                cv2.putText(frame, "SHOW HAND CLEARLY", (100, 240),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
                self.status_label.config(text="Show hand to start holding", fg=ORANGE)
                frame_to_show = frame
            else:
                frame_to_show = annotated if detected else frame
            frame_rgb = cv2.cvtColor(frame_to_show, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            img = img.resize((640, 480))
            photo = ImageTk.PhotoImage(image=img)
            self.camera_label.config(image=photo)
            self.camera_label.image = photo
        self.update_id = self.after(30, self.update_camera)

    def _update_results(self):
        for w in self.results_frame.winfo_children():
            w.destroy()
        for i in range(1, self.holds_needed + 1):
            done = i <= self.hold_count
            tk.Label(self.results_frame,
                     text=f"{'✓' if done else '○'} Hold {i}",
                     font=('Arial', 11), bg=BG_CARD,
                     fg=TEXT_GREEN if done else TEXT_MUTED).pack(anchor='w', padx=20, pady=2)

    def start_test(self):
        self.testing = True
        self.test_btn.config(state='disabled')
        self.status_label.config(text="Show gesture now and hold steady...", fg=BLUE_HOVER)

    def reset_test(self):
        self.hold_count = 0
        self.hold_start_time = None
        self.testing = False
        self.hold_label.config(text=f"0 of {self.holds_needed} holds", fg=ORANGE)
        self.hold_progress['value'] = 0
        self.test_btn.config(state='normal')
        self.continue_btn.config(state='disabled')
        self.status_label.config(text="Show gesture and hold for 2 seconds", fg=TEXT_SECONDARY)
        for w in self.results_frame.winfo_children():
            w.destroy()

    def skip_test(self):
        self.app_controller.custom_gesture_data['test_skipped'] = True
        self.app_controller.show_custom_gesture_step4()

    def finish_test(self):
        self.app_controller.custom_gesture_data['holds_completed'] = self.hold_count
        self.app_controller.show_custom_gesture_step4()

    def go_back(self):
        self.app_controller.show_custom_gesture_step2()

    def cleanup(self):
        self.stop_camera_feed()
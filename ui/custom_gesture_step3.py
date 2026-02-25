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
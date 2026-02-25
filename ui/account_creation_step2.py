# ui/account_creation_step2.py
import tkinter as tk
from tkinter import messagebox, ttk
import cv2
from PIL import Image, ImageTk
import time
from ui.base_screen import BaseScreen
from ui.theme import *

class AccountCreationStep2(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.calibration_samples = []
        self.samples_needed = 10
        self.camera_running = False
        self.update_id = None
        self.collecting = False
        self.last_capture_time = 0
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="CREATE ACCOUNT — STEP 2 OF 4",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=40, pady=20)

        info = tk.Frame(main, bg=BLUE, relief='flat')
        info.pack(fill='x', pady=(0, 15))
        tk.Label(info, text="HAND CALIBRATION", font=('Arial', 16, 'bold'),
                 bg=BLUE, fg=TEXT_WHITE).pack(pady=(10, 5))
        tk.Label(info,
                 text="We'll capture 10 samples of your hand to optimise gesture detection.",
                 font=FONT_BODY, bg=BLUE, fg=TEXT_WHITE).pack(pady=(0, 10))

        content = tk.Frame(main, bg=BG_MAIN)
        content.pack(fill='both', expand=True)

        # Camera
        cam_frame = tk.Frame(content, bg='black')
        cam_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        self.camera_label = tk.Label(cam_frame, bg='black')
        self.camera_label.pack(fill='both', expand=True)

        # Right panel
        right = tk.Frame(content, bg=BG_CARD, width=280)
        right.pack(side='right', fill='y')
        right.pack_propagate(False)

        tk.Label(right, text="Progress:", font=('Arial', 12, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(15, 5))
        self.progress_label = tk.Label(right, text="0 of 10 samples",
                                       font=('Arial', 16, 'bold'),
                                       bg=BG_CARD, fg=ORANGE)
        self.progress_label.pack(pady=5)
        self.progress_bar = ttk.Progressbar(right, length=240, mode='determinate')
        self.progress_bar.pack(pady=10)

        tk.Label(right, text="Instructions:", font=('Arial', 11, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(20, 5))
        for tip in ["1. Show your hand clearly", "2. Try different angles",
                    "3. Move closer/farther", "4. Rotate wrist slightly",
                    "5. Hold steady for each"]:
            tk.Label(right, text=tip, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SECONDARY,
                     anchor='w').pack(anchor='w', padx=20, pady=2)

        self.status_label = tk.Label(right, text="Press START when ready",
                                     font=('Arial', 10), bg=BG_CARD,
                                     fg=TEXT_SECONDARY, wraplength=240)
        self.status_label.pack(pady=(20, 10))

        self.start_btn = tk.Button(right, text="▶  START CALIBRATION",
                                   command=self.start_calibration,
                                   font=FONT_BTN, bg=GREEN, fg=TEXT_WHITE,
                                   activebackground=GREEN_HOVER,
                                   width=20, height=2,
                                   cursor='hand2', relief='flat')
        self.start_btn.pack(pady=10)

        # Bottom
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=70)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("⬅  BACK",          self.go_back,           BG_HOVER,   BORDER),
            ("SKIP CALIBRATION", self.skip_calibration,   ORANGE,     '#d35400'),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=18, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=10)

        self.continue_btn = tk.Button(btn_c, text="CONTINUE →",
                                      command=self.finish_calibration,
                                      font=FONT_BTN, bg=GREEN, fg=TEXT_WHITE,
                                      activebackground=GREEN_HOVER,
                                      width=15, height=2,
                                      cursor='hand2', relief='flat',
                                      state='disabled')
        self.continue_btn.pack(side='left', padx=10)

    def show(self):
        super().show()
        self.reset_calibration()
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
        if not camera or not detector:
            self.update_id = self.after(100, self.update_camera)
            return
        success, frame = camera.get_frame()
        if success:
            detected, landmarks, annotated = detector.detect_hands(frame)
            if detected:
                if self.collecting and len(self.calibration_samples) < self.samples_needed:
                    current_time = time.time()
                    if current_time - self.last_capture_time > 0.8:
                        arr = detector.get_landmark_array()
                        self.calibration_samples.append(arr.tolist())
                        self.last_capture_time = current_time
                        count = len(self.calibration_samples)
                        self.progress_label.config(text=f"{count} of {self.samples_needed} samples")
                        self.progress_bar['value'] = (count / self.samples_needed) * 100
                        cv2.rectangle(annotated, (0, 0), (640, 480), (0, 255, 0), 10)
                        if count >= self.samples_needed:
                            self.collecting = False
                            self.status_label.config(text="✓ Calibration complete!", fg=TEXT_GREEN)
                            self.start_btn.config(state='disabled')
                            self.continue_btn.config(state='normal')
                            self.progress_label.config(fg=TEXT_GREEN)
                        else:
                            self.status_label.config(text=f"Capturing... {count}/{self.samples_needed}", fg=TEXT_GREEN)
                cv2.rectangle(annotated, (100, 80), (540, 400), (0, 255, 0), 3)
                cv2.putText(annotated, "Keep hand in box", (150, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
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

    def start_calibration(self):
        self.collecting = True
        self.last_capture_time = time.time()
        self.start_btn.config(state='disabled')
        self.status_label.config(text="Capturing samples...", fg=TEXT_GREEN)

    def reset_calibration(self):
        self.calibration_samples = []
        self.collecting = False
        self.progress_label.config(text="0 of 10 samples", fg=ORANGE)
        self.progress_bar['value'] = 0
        self.status_label.config(text="Press START when ready", fg=TEXT_SECONDARY)
        self.start_btn.config(state='normal')
        self.continue_btn.config(state='disabled')

    def skip_calibration(self):
        if messagebox.askyesno("Skip Calibration",
            "Skip hand calibration?\nCalibration improves accuracy.", icon='question'):
            self.app_controller.account_creation_data['calibration_complete'] = False
            self.app_controller.account_creation_data['calibration_samples'] = []
            self.app_controller.show_account_creation_step3()

    def finish_calibration(self):
        if len(self.calibration_samples) < self.samples_needed:
            messagebox.showwarning("Incomplete",
                f"Need {self.samples_needed} samples.\nHave {len(self.calibration_samples)}.")
            return
        self.app_controller.account_creation_data['calibration_complete'] = True
        self.app_controller.account_creation_data['calibration_samples'] = self.calibration_samples
        self.app_controller.show_account_creation_step3()

    def go_back(self):
        self.app_controller.show_account_creation_step1()

    def cleanup(self):
        self.stop_camera_feed()
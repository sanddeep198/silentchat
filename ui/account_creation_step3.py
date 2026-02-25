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
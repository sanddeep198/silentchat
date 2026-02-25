# ui/custom_gesture_step4.py
import tkinter as tk
from tkinter import messagebox
import os
from ui.base_screen import BaseScreen
from ui.theme import *

class CustomGestureStep4(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.picture_path = None
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=GREEN, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="✓  GESTURE SAVED SUCCESSFULLY!",
                 font=FONT_TITLE, bg=GREEN, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=40, pady=30)

        center = tk.Frame(main, bg=BG_MAIN)
        center.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(center, text="🎉", font=('Arial', 70), bg=BG_MAIN).pack(pady=(0, 15))

        self.gesture_saved_label = tk.Label(center, text="Gesture Saved!",
                                            font=('Arial', 22, 'bold'),
                                            bg=BG_MAIN, fg=TEXT_WHITE)
        self.gesture_saved_label.pack(pady=(0, 8))

        self.message_label = tk.Label(center, text="",
                                      font=('Arial', 13),
                                      bg=BG_MAIN, fg=TEXT_SECONDARY)
        self.message_label.pack(pady=(0, 25))

        self.summary_frame = tk.Frame(center, bg=BG_CARD)
        self.summary_frame.pack(pady=(0, 25))

        # Bottom
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=80)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("➕  TRAIN ANOTHER", self.train_another,     GREEN,    GREEN_HOVER),
            ("🤚  COMMUNICATE",   self.start_communicating, BLUE,   BLUE_HOVER),
            ("⬅  DASHBOARD",     self.back_to_dashboard,  BG_HOVER, BORDER),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=18, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=8)
            b.bind('<Enter>', lambda e, btn=b, h=hv: btn.config(bg=h))
            b.bind('<Leave>', lambda e, btn=b, c=bg: btn.config(bg=c))

    def show(self):
        super().show()
        data = self.app_controller.custom_gesture_data
        if data and not data.get('already_saved', False):
            self.save_custom_gesture()

    def hide(self):
        try:
            self.unbind_all("<MouseWheel>")
        except:
            pass
        super().hide()

    def save_custom_gesture(self):
        data = self.app_controller.custom_gesture_data
        if not data:
            return
        username = self.app_controller.user_manager.current_user
        gesture = {
            'name':             data.get('name', 'UNKNOWN'),
            'message':          data.get('message', ''),
            'samples':          data.get('samples', []),
            'sample_count':     len(data.get('samples', [])),
            'trained_for_hand': data.get('trained_for_hand', 'Right'),
        }

        # Use real photo if captured, else generate
        existing_path = data.get('picture_path')
        if existing_path and os.path.exists(existing_path):
            gesture['picture_generated'] = True
            gesture['picture_path'] = existing_path
            self.picture_path = existing_path
        else:
            try:
                from utils.gesture_picture_generator import GesturePictureGenerator
                gen = GesturePictureGenerator()
                path = gen.generate_gesture_picture(
                    gesture_name=gesture['name'],
                    message=gesture['message'],
                    size=(330, 430), username=username)
                if path:
                    gesture['picture_generated'] = True
                    gesture['picture_path'] = path
                    self.picture_path = path
            except Exception as e:
                print(f"[CustomGesture] Picture generation error: {e}")

        success = self.app_controller.user_manager.add_custom_gesture(gesture)

        if success:
            data['already_saved'] = True
            self.app_controller.build_user_model_on_login(username)
            self.gesture_saved_label.config(text=f"'{gesture['name']}' is ready!")
            self.message_label.config(text=f"Speaks: \"{gesture['message']}\"")
            for w in self.summary_frame.winfo_children():
                w.destroy()
            for label, value in [
                ("Samples",  str(gesture['sample_count'])),
                ("Hand",     gesture['trained_for_hand']),
                ("Photo",    "✓ Captured" if existing_path else "✓ Generated"),
                ("Status",   "✓ Ready to use"),
            ]:
                row = tk.Frame(self.summary_frame, bg=BG_CARD)
                row.pack(fill='x', padx=20, pady=4)
                tk.Label(row, text=f"{label}:", font=('Arial', 10, 'bold'),
                         bg=BG_CARD, fg=TEXT_SECONDARY,
                         width=12, anchor='w').pack(side='left')
                tk.Label(row, text=value, font=('Arial', 10),
                         bg=BG_CARD, fg=TEXT_GREEN).pack(side='left')
        else:
            messagebox.showerror("Error", "Failed to save gesture.")

    def train_another(self):
        self.app_controller.custom_gesture_data = {}
        self.app_controller.show_custom_gesture_step1()

    def start_communicating(self):
        self.app_controller.show_user_communication()

    def back_to_dashboard(self):
        self.app_controller.show_user_dashboard()
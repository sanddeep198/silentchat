# ui/custom_gesture_step1.py
import tkinter as tk
from tkinter import messagebox
from ui.base_screen import BaseScreen
from ui.theme import *

class CustomGestureStep1(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="TRAIN CUSTOM GESTURE — STEP 1 OF 4",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=40, pady=30)

        center = tk.Frame(main, bg=BG_MAIN)
        center.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(center, text="What gesture do you want to create?",
                 font=('Arial', 16, 'bold'), bg=BG_MAIN, fg=TEXT_WHITE).pack(pady=(0, 30))

        # Gesture Name
        name_f = tk.Frame(center, bg=BG_MAIN)
        name_f.pack(pady=15, fill='x')
        tk.Label(name_f, text="Gesture Name:", font=('Arial', 12, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(anchor='w')
        tk.Label(name_f, text="(e.g. DOCTOR, TIRED, HUNGRY)",
                 font=FONT_SMALL, bg=BG_MAIN, fg=TEXT_SECONDARY).pack(anchor='w', pady=(2, 5))
        self.name_entry = tk.Entry(name_f, font=('Arial', 14), width=30,
                                   relief='flat', bd=2,
                                   bg=BG_CARD, fg=TEXT_WHITE,
                                   insertbackground=TEXT_WHITE)
        self.name_entry.pack(ipady=6)

        # Message
        msg_f = tk.Frame(center, bg=BG_MAIN)
        msg_f.pack(pady=15, fill='x')
        tk.Label(msg_f, text="Message to Speak:", font=('Arial', 12, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(anchor='w')
        tk.Label(msg_f, text="(e.g. I need the doctor)",
                 font=FONT_SMALL, bg=BG_MAIN, fg=TEXT_SECONDARY).pack(anchor='w', pady=(2, 5))
        self.message_entry = tk.Entry(msg_f, font=('Arial', 14), width=30,
                                      relief='flat', bd=2,
                                      bg=BG_CARD, fg=TEXT_WHITE,
                                      insertbackground=TEXT_WHITE)
        self.message_entry.pack(ipady=6)

        # Tips
        tip_f = tk.Frame(center, bg=BG_CARD, relief='flat')
        tip_f.pack(pady=20, fill='x')
        tk.Label(tip_f, text="💡 Tips for Good Gesture Names",
                 font=('Arial', 11, 'bold'), bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(12, 5))
        for tip in ["Use short UPPERCASE names (1-2 words)",
                    "Choose unique names not in the 9 basics",
                    "Think about who will be helping you"]:
            tk.Label(tip_f, text=f"• {tip}", font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SECONDARY, anchor='w').pack(anchor='w', padx=20, pady=2)
        tk.Frame(tip_f, bg=BG_CARD, height=10).pack()

        # Bottom
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=70)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("⬅  BACK TO DASHBOARD", self.cancel, BG_HOVER, BORDER),
            ("CONTINUE →",            self.validate_and_continue, GREEN, GREEN_HOVER),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=20, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=10)
            b.bind('<Enter>', lambda e, btn=b, h=hv: btn.config(bg=h))
            b.bind('<Leave>', lambda e, btn=b, c=bg: btn.config(bg=c))

    def show(self):
        super().show()
        self.name_entry.delete(0, tk.END)
        self.message_entry.delete(0, tk.END)
        self.name_entry.focus()

    def hide(self):
        try:
            self.unbind_all("<MouseWheel>")
        except:
            pass
        super().hide()

    def validate_and_continue(self):
        name = self.name_entry.get().strip().upper().replace(' ', '_')
        message = self.message_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Please enter a gesture name.")
            self.name_entry.focus(); return
        if not message:
            messagebox.showerror("Error", "Please enter a message to speak.")
            self.message_entry.focus(); return
        if len(name) < 2:
            messagebox.showerror("Error", "Gesture name must be at least 2 characters.")
            return
        basic = ['HELP','YES','NO','PAIN','THANK_YOU','WATER','FOOD','MEDICINE','TOILET']
        if name in basic:
            messagebox.showerror("Error", f"'{name}' is a basic gesture.\nPlease choose a different name.")
            return
        user_data = self.app_controller.user_manager.current_user_data
        if user_data:
            existing = [g.get('name','').upper() for g in user_data.get('custom_gestures', [])]
            if name in existing:
                messagebox.showerror("Error", f"Gesture '{name}' already exists!")
                return
        if not hasattr(self.app_controller, 'custom_gesture_data') or \
           not self.app_controller.custom_gesture_data:
            self.app_controller.custom_gesture_data = {}
        self.app_controller.custom_gesture_data['name'] = name
        self.app_controller.custom_gesture_data['message'] = message
        self.app_controller.show_custom_gesture_sample_count()

    def cancel(self):
        if messagebox.askyesno("Cancel", "Cancel gesture training?", icon='question'):
            self.app_controller.show_user_dashboard()
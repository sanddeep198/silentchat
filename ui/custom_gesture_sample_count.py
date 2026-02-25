# ui/custom_gesture_sample_count.py
import tkinter as tk
from ui.base_screen import BaseScreen
from ui.theme import *

class CustomGestureSampleCount(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.selected_count = tk.IntVar(value=50)
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="TRAIN CUSTOM GESTURE — SAMPLE COUNT",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=40, pady=30)

        center = tk.Frame(main, bg=BG_MAIN)
        center.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(center, text="How many samples do you want to record?",
                 font=('Arial', 16, 'bold'), bg=BG_MAIN, fg=TEXT_WHITE).pack(pady=(0, 8))
        tk.Label(center, text="More samples = better accuracy but takes longer",
                 font=FONT_SUBTITLE, bg=BG_MAIN, fg=TEXT_SECONDARY).pack(pady=(0, 30))

        options = [
            (30,  "Quick",     "~8 min",   "Basic recognition",             BLUE),
            (50,  "Standard",  "~13 min",  "Recommended for most users",    GREEN),
            (75,  "Good",      "~19 min",  "Better accuracy in all lighting",ORANGE),
            (100, "Best",      "~25 min",  "Maximum accuracy",              PURPLE),
        ]

        for count, label, time_est, desc, color in options:
            frame = tk.Frame(center, bg=BG_CARD, cursor='hand2')
            frame.pack(fill='x', pady=6)

            inner = tk.Frame(frame, bg=BG_CARD)
            inner.pack(fill='x', padx=16, pady=12)

            rb = tk.Radiobutton(inner, variable=self.selected_count, value=count,
                                bg=BG_CARD, activebackground=BG_CARD,
                                cursor='hand2')
            rb.pack(side='left')

            tk.Label(inner, text=f"{count} samples",
                     font=('Arial', 13, 'bold'), bg=BG_CARD,
                     fg=color, width=14, anchor='w').pack(side='left')

            txt = tk.Frame(inner, bg=BG_CARD)
            txt.pack(side='left', fill='x', expand=True, padx=10)
            tk.Label(txt, text=f"{label}  •  {time_est}",
                     font=('Arial', 10, 'bold'), bg=BG_CARD,
                     fg=TEXT_WHITE, anchor='w').pack(fill='x')
            tk.Label(txt, text=desc, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SECONDARY, anchor='w').pack(fill='x')

            all_w = [frame, inner, txt, rb] + \
                    list(inner.winfo_children()) + list(txt.winfo_children())
            for w in all_w:
                w.bind('<Button-1>', lambda e, c=count: self.selected_count.set(c))
                w.bind('<Enter>', lambda e, f=frame: self._hover(f, BG_HOVER))
                w.bind('<Leave>', lambda e, f=frame: self._hover(f, BG_CARD))

        self.warning_label = tk.Label(center, text="",
                                      font=FONT_SMALL, bg=BG_MAIN,
                                      fg=ORANGE, wraplength=500)
        self.warning_label.pack(pady=10)
        self.selected_count.trace('w', self._on_count_change)

        # Bottom
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=70)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("⬅  BACK",    self.go_back,          BG_HOVER, BORDER),
            ("CONTINUE →", self.go_to_recording,  GREEN,    GREEN_HOVER),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=18, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=10)
            b.bind('<Enter>', lambda e, btn=b, h=hv: btn.config(bg=h))
            b.bind('<Leave>', lambda e, btn=b, c=bg: btn.config(bg=c))

    def _hover(self, frame, color):
        try:
            for w in [frame] + list(frame.winfo_children()):
                try: w.config(bg=color)
                except: pass
                for c in w.winfo_children():
                    try: c.config(bg=color)
                    except: pass
        except: pass

    def _on_count_change(self, *args):
        count = self.selected_count.get()
        if count == 30:
            self.warning_label.config(
                text=f"⚠ Training time: ~{count // 4} minutes — may reduce accuracy in different lighting")
        else:
            self.warning_label.config(text="")

    def show(self):
        super().show()
        self.selected_count.set(50)

    def hide(self):
        try:
            self.unbind_all("<MouseWheel>")
        except:
            pass
        super().hide()

    def go_to_recording(self):
        if not hasattr(self.app_controller, 'custom_gesture_data'):
            self.app_controller.custom_gesture_data = {}
        self.app_controller.custom_gesture_data['sample_count'] = self.selected_count.get()
        self.app_controller.show_custom_gesture_step2()

    def go_back(self):
        self.app_controller.show_custom_gesture_step1()
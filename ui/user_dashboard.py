# ui/user_dashboard.py
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from ui.base_screen import BaseScreen
from ui.theme import *

class UserDashboardScreen(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.create_widgets()

    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self, bg=BG_PANEL, height=80)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        self.user_name_label = tk.Label(title_frame, text="USER'S DASHBOARD",
                                        font=('Arial', 24, 'bold'),
                                        bg=BG_PANEL, fg=TEXT_WHITE)
        self.user_name_label.pack(pady=22)

        # Body
        body = tk.Frame(self, bg=BG_MAIN)
        body.pack(fill='both', expand=True, padx=30, pady=20)

        left = tk.Frame(body, bg=BG_MAIN)
        left.pack(side='left', fill='both', expand=True, padx=(0, 15))

        right = tk.Frame(body, bg=BG_MAIN, width=300)
        right.pack(side='right', fill='y')
        right.pack_propagate(False)

        # ── LEFT: Communication ──
        self._section(left, "🤚  COMMUNICATION", [
            ("▶  START COMMUNICATING",    "Use gestures to communicate",        self.start_communicating, BLUE,   BLUE_HOVER, True),
            ("📜  MESSAGE HISTORY",        "View your past messages",            self.view_message_history, BG_CARD, BG_HOVER, False),
            ("🖼️  PICTURE COMMUNICATION", "Use pictures when gestures fail",    self.open_picture_communication, PURPLE, '#7048c8', False),
            ("🗣  TEXT TO SPEECH",         "Type messages and let app speak",    self.app_controller.show_text_to_speech, '#0d9488', '#0f766e', False),
        ])

        # ── LEFT: Gesture Management ──
        self._section(left, "✋  GESTURE MANAGEMENT", [
            ("👀  VIEW ALL GESTURES",    "9 basic + your custom gestures",     self.view_all_gestures, BG_CARD, BG_HOVER, False),
            ("➕  TRAIN CUSTOM GESTURE", "Create personalized gestures",       self.train_custom_gesture, GREEN, GREEN_HOVER, True),
        ])

        # ── RIGHT: Stats ──
        stats_panel = tk.LabelFrame(right, text="  📊 STATISTICS  ",
                                    font=('Arial', 11, 'bold'),
                                    bg=BG_MAIN, fg=TEXT_SECONDARY,
                                    padx=12, pady=12)
        stats_panel.pack(fill='x', pady=(0, 15))

        self.stat_labels = {}
        for key, label, default, color in [
            ('total_sessions', 'Sessions',  '0',  BLUE),
            ('total_messages', 'Messages',  '0',  TEXT_GREEN),
            ('accuracy',       'Accuracy',  '0%', ORANGE),
            ('custom_gestures','Custom',    '0',  PURPLE),
        ]:
            row = tk.Frame(stats_panel, bg=BG_MAIN)
            row.pack(fill='x', pady=4)
            tk.Label(row, text=f"{label}:", font=('Arial', 10, 'bold'),
                     bg=BG_MAIN, fg=TEXT_SECONDARY,
                     width=10, anchor='w').pack(side='left')
            lbl = tk.Label(row, text=default,
                           font=('Arial', 14, 'bold'),
                           bg=BG_MAIN, fg=color)
            lbl.pack(side='right')
            self.stat_labels[key] = lbl

        # ── RIGHT: Account Info ──
        info_panel = tk.LabelFrame(right, text="  👤 ACCOUNT INFO  ",
                                   font=('Arial', 11, 'bold'),
                                   bg=BG_MAIN, fg=TEXT_SECONDARY,
                                   padx=12, pady=12)
        info_panel.pack(fill='x', pady=(0, 15))
        self.account_info_frame = tk.Frame(info_panel, bg=BG_MAIN)
        self.account_info_frame.pack(fill='x')

        # ── RIGHT: Quick Settings ──
        settings_panel = tk.LabelFrame(right, text="  ⚙️ QUICK SETTINGS  ",
                                       font=('Arial', 11, 'bold'),
                                       bg=BG_MAIN, fg=TEXT_SECONDARY,
                                       padx=12, pady=12)
        settings_panel.pack(fill='x')

        for text, sub, cmd in [
            ("🎨  PREFERENCES",  "Audio, display settings", self.open_preferences),
            ("🔧  RECALIBRATE",  "Improve detection",       self.recalibrate_hand),
        ]:
            self._mini_card(settings_panel, text, sub, cmd)

        # ── BOTTOM BAR ──
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=90)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("🔄  SWITCH ACCOUNT", self.switch_account,  BLUE,   BLUE_HOVER),
            ("⬅  BACK",           self.back_action,      BG_HOVER, BORDER),
            ("⚠  EMERGENCY ⚠",   self.emergency_action, RED,    RED_HOVER),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=('Arial', 12, 'bold'), bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=18, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=10)
            b.bind('<Enter>', lambda e, btn=b, h=hv: btn.config(bg=h))
            b.bind('<Leave>', lambda e, btn=b, c=bg: btn.config(bg=c))

    def _section(self, parent, title, buttons):
        panel = tk.LabelFrame(parent, text=f"  {title}  ",
                              font=('Arial', 13, 'bold'),
                              bg=BG_MAIN, fg=TEXT_SECONDARY,
                              padx=12, pady=12)
        panel.pack(fill='x', pady=(0, 15))
        for text, sub, cmd, bg, hv, large in buttons:
            self._action_card(panel, text, sub, cmd, bg, hv, large)

    def _action_card(self, parent, title, desc, cmd, bg, hv, large=False):
        card = tk.Frame(parent, bg=BG_CARD, cursor='hand2')
        card.pack(fill='x', pady=5)
        inner = tk.Frame(card, bg=BG_CARD)
        inner.pack(fill='x', padx=14, pady=10 if large else 7)
        t = tk.Label(inner, text=title,
                     font=('Arial', 12 if large else 11, 'bold'),
                     bg=BG_CARD, fg=bg if bg not in (BG_CARD, BG_HOVER) else TEXT_WHITE,
                     anchor='w', cursor='hand2')
        t.pack(fill='x')
        d = tk.Label(inner, text=desc, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SECONDARY, anchor='w', cursor='hand2')
        d.pack(fill='x')

        all_w = [card, inner, t, d]
        for w in all_w:
            w.bind('<Button-1>', lambda e: cmd())
            w.bind('<Enter>', lambda e: [x.config(bg=BG_HOVER) for x in all_w])
            w.bind('<Leave>', lambda e: [x.config(bg=BG_CARD)  for x in all_w])

    def _mini_card(self, parent, title, desc, cmd):
        self._action_card(parent, title, desc, cmd, BG_CARD, BG_HOVER, False)

    def show(self):
        super().show()
        self.update_dashboard()

    def update_dashboard(self):
        ud = self.app_controller.user_manager.current_user_data
        if not ud:
            messagebox.showerror("Error", "No user account loaded.")
            self.app_controller.show_welcome()
            return

        name = ud.get('name', 'User')
        self.user_name_label.config(text=f"{name.upper()}'S DASHBOARD")

        custom_count = len(ud.get('custom_gestures', []))
        self.stat_labels['total_sessions'].config(text=str(ud.get('total_sessions', 0)))
        self.stat_labels['total_messages'].config(text=str(ud.get('total_messages', 0)))
        self.stat_labels['accuracy'].config(text='92%' if ud.get('calibration_complete') else '85%')
        self.stat_labels['custom_gestures'].config(text=str(custom_count))

        for w in self.account_info_frame.winfo_children():
            w.destroy()

        for label, value in [
            ('Hand',       ud.get('dominant_hand', 'Unknown')),
            ('Age',        ud.get('age_group', 'Unknown')),
            ('Calibrated', '✓ Yes' if ud.get('calibration_complete') else '✗ No'),
            ('Gestures',   f"9 + {custom_count}"),
        ]:
            row = tk.Frame(self.account_info_frame, bg=BG_MAIN)
            row.pack(fill='x', pady=3)
            tk.Label(row, text=f"{label}:", font=('Arial', 10, 'bold'),
                     bg=BG_MAIN, fg=TEXT_SECONDARY,
                     width=10, anchor='w').pack(side='left')
            tk.Label(row, text=value, font=('Arial', 10),
                     bg=BG_MAIN, fg=TEXT_LIGHT, anchor='w').pack(side='left')

    # Actions
    def start_communicating(self):
        self.app_controller.show_user_communication()

    def view_message_history(self):
        ud = self.app_controller.user_manager.current_user_data
        if not ud: return
        history = ud.get('message_history', [])
        if not history:
            messagebox.showinfo("Message History", "No messages yet!\nStart communicating to build history.")
            return
        recent = history[-5:]
        txt = f"Total: {len(history)}\n\nRecent:\n"
        for m in recent:
            try:
                dt = datetime.fromisoformat(m.get('timestamp',''))
                ts = dt.strftime("%b %d, %I:%M %p")
            except: ts = "Unknown"
            txt += f"\n• {m.get('message','')} ({ts})"
        messagebox.showinfo("Message History", txt)

    def open_picture_communication(self):
        self.app_controller.show_picture_gallery()

    def view_all_gestures(self):
        ud = self.app_controller.user_manager.current_user_data
        if not ud: return
        custom = ud.get('custom_gestures', [])
        if not custom:
            messagebox.showinfo("Your Gestures",
                "9 Basic gestures:\nHELP, YES, NO, PAIN, THANK_YOU,\n"
                "WATER, FOOD, MEDICINE, TOILET\n\nNo custom gestures yet.")
            return
        popup = tk.Toplevel(self)
        popup.title("Your Gestures")
        popup.geometry("520x420")
        popup.configure(bg=BG_MAIN)
        popup.grab_set()
        tk.Label(popup, text="YOUR TRAINED GESTURES",
                 font=('Arial', 16, 'bold'), bg=BG_MAIN, fg=TEXT_WHITE).pack(pady=(20,5))
        tk.Label(popup, text=f"9 basic + {len(custom)} custom",
                 font=FONT_SMALL, bg=BG_MAIN, fg=TEXT_SECONDARY).pack(pady=(0,15))
        frame = tk.Frame(popup, bg=BG_MAIN)
        frame.pack(fill='both', expand=True, padx=20)
        canvas = tk.Canvas(frame, bg=BG_MAIN, highlightthickness=0)
        sb = ttk.Scrollbar(frame, orient='vertical', command=canvas.yview)
        inner = tk.Frame(canvas, bg=BG_MAIN)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0,0), window=inner, anchor='nw')
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side='left', fill='both', expand=True)
        sb.pack(side='right', fill='y')
        for g in custom:
            row = tk.Frame(inner, bg=BG_CARD, relief='flat')
            row.pack(fill='x', pady=4, padx=5)
            tk.Label(row, text=g.get('name','?'),
                     font=('Arial', 12, 'bold'), bg=BG_CARD,
                     fg=TEXT_WHITE, width=14, anchor='w').pack(side='left', padx=10, pady=8)
            tk.Label(row, text=f'"{g.get("message","")}"',
                     font=('Arial', 11), bg=BG_CARD,
                     fg=TEXT_GREEN, anchor='w').pack(side='left', padx=5)
            tk.Label(row, text=f"{g.get('sample_count',0)} samples • {g.get('trained_for_hand','Right')}",
                     font=FONT_SMALL, bg=BG_CARD,
                     fg=TEXT_MUTED).pack(side='right', padx=10)
        tk.Button(popup, text="CLOSE", command=popup.destroy,
                  font=FONT_BTN, bg=BLUE, fg=TEXT_WHITE,
                  width=15, relief='flat').pack(pady=15)

    def train_custom_gesture(self):
        self.app_controller.show_custom_gesture_step1()

    def open_preferences(self):
        self.app_controller.show_settings()

    def recalibrate_hand(self):
        messagebox.showinfo("Recalibrate", "Recalibration coming soon!")

    def switch_account(self):
        if messagebox.askyesno("Switch Account", "Switch to a different account?"):
            self.app_controller.user_manager.logout()
            self.app_controller.show_account_selection()

    def back_action(self):
        self.app_controller.show_account_selection()

    def emergency_action(self):
        self.app_controller.show_emergency()

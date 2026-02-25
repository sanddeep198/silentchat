# ui/welcome_screen.py
import tkinter as tk
from tkinter import messagebox
import time
from ui.base_screen import BaseScreen

class WelcomeScreen(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self._anim_index = 0
        self._anim_id = None
        self.create_widgets()

    def create_widgets(self):
        self.configure(bg='#0d1117')

        # ═══════════════════════════════════════════════════
        # TOP HEADER BAR
        # ═══════════════════════════════════════════════════
        header = tk.Frame(self, bg='#161b22', height=64)
        header.pack(fill='x', side='top')
        header.pack_propagate(False)

        # Logo + name in header
        hlogo = tk.Label(header, text="🤚", font=('Segoe UI Emoji', 26),
                         bg='#161b22', fg='white')
        hlogo.pack(side='left', padx=(28, 8), pady=14)

        tk.Label(header, text="SilentChat",
                 font=('Arial', 20, 'bold'),
                 bg='#161b22', fg='white').pack(side='left', pady=14)

        tk.Label(header, text="v1.0  •  Offline  •  AI Gesture Recognition",
                 font=('Arial', 9),
                 bg='#161b22', fg='#484f58').pack(side='left', padx=18, pady=14)

        # Status pills in header (right side)
        pill_frame = tk.Frame(header, bg='#161b22')
        pill_frame.pack(side='right', padx=24, pady=16)

        cam_ok    = self.app_controller.camera_available
        model_ok  = self.app_controller.model is not None

        for label, ok in [("Camera", cam_ok), ("Model", model_ok)]:
            color = '#238636' if ok else '#da3633'
            pill = tk.Frame(pill_frame, bg=color, padx=10, pady=3)
            pill.pack(side='left', padx=5)
            tk.Label(pill,
                     text=f"{'✓' if ok else '✗'}  {label}",
                     font=('Arial', 9, 'bold'),
                     bg=color, fg='white').pack()

        # ═══════════════════════════════════════════════════
        # MAIN BODY  (left hero | right buttons)
        # ═══════════════════════════════════════════════════
        body = tk.Frame(self, bg='#0d1117')
        body.pack(fill='both', expand=True)

        # ── LEFT HERO ───────────────────────────────────────
        left = tk.Frame(body, bg='#161b22', width=500)
        left.pack(side='left', fill='y')
        left.pack_propagate(False)

        # Large animated emoji
        self.hero_label = tk.Label(left, text="🤚",
                                   font=('Segoe UI Emoji', 100),
                                   bg='#161b22', fg='white')
        self.hero_label.pack(pady=(55, 10))

        tk.Label(left, text="SILENTCHAT",
                 font=('Arial', 34, 'bold'),
                 bg='#161b22', fg='white').pack()

        tk.Label(left,
                 text="Hand Gesture Communication System",
                 font=('Arial', 12, 'italic'),
                 bg='#161b22', fg='#8b949e').pack(pady=(4, 30))

        # Accent line
        tk.Frame(left, bg='#1f6feb', height=3, width=200).pack(pady=(0, 28))

        # Feature rows
        features = [
            ("🤚", "Real-time Gesture Recognition"),
            ("🔊", "Text-to-Speech Output"),
            ("🎤", "2-Way Communication"),
            ("🖼️", "Picture Communication"),
            ("👤", "Personalized Profiles"),
            ("⚠️", "Emergency Alert System"),
        ]

        feat_frame = tk.Frame(left, bg='#161b22')
        feat_frame.pack(fill='x', padx=50)

        for icon, text in features:
            row = tk.Frame(feat_frame, bg='#1c2128',
                           relief='flat', padx=14, pady=10)
            row.pack(fill='x', pady=4)

            tk.Label(row, text=icon,
                     font=('Segoe UI Emoji', 16),
                     bg='#1c2128', fg='white',
                     width=3).pack(side='left')

            tk.Label(row, text=text,
                     font=('Arial', 10, 'bold'),
                     bg='#1c2128', fg='#c9d1d9',
                     anchor='w').pack(side='left', padx=8)

            # Green tick
            tk.Label(row, text="✓",
                     font=('Arial', 11, 'bold'),
                     bg='#1c2128', fg='#3fb950').pack(side='right', padx=6)

        # ── RIGHT BUTTONS PANEL ─────────────────────────────
        right = tk.Frame(body, bg='#0d1117')
        right.pack(side='right', fill='both', expand=True)

        center = tk.Frame(right, bg='#0d1117')
        center.place(relx=0.5, rely=0.5, anchor='center')

        # Welcome text
        tk.Label(center, text="Welcome",
                 font=('Arial', 36, 'bold'),
                 bg='#0d1117', fg='white').pack(pady=(0, 4))

        tk.Label(center,
                 text="Choose how you'd like to use SilentChat",
                 font=('Arial', 12),
                 bg='#0d1117', fg='#8b949e').pack(pady=(0, 36))

        # ── Action cards ──
        cards = [
            {
                'icon': '▶',
                'title': 'Start as Guest',
                'sub': 'Use 9 built-in gestures instantly',
                'cmd': self.start_guest,
                'bg': '#1f6feb',
                'hover': '#388bfd',
            },
            {
                'icon': '👤',
                'title': 'My Account',
                'sub': 'Login with your saved profile',
                'cmd': self.open_accounts,
                'bg': '#1f6feb',
                'hover': '#388bfd',
            },
            {
                'icon': '➕',
                'title': 'Create New Account',
                'sub': 'Set up personalized gesture training',
                'cmd': self.create_account,
                'bg': '#238636',
                'hover': '#2ea043',
            },
            {
                'icon': '📖',
                'title': 'How To Use',
                'sub': 'App guide, gesture signs & manual',
                'cmd': self.open_settings,
                'bg': '#21262d',
                'hover': '#30363d',
            },
        ]

        for card in cards:
            self._make_card(center, card)

        # Spacer
        tk.Frame(center, bg='#0d1117', height=12).pack()

        # Emergency button
        emerg = tk.Frame(center, bg='#da3633',
                         padx=0, pady=0, cursor='hand2')
        emerg.pack(fill='x', pady=4)

        emerg_inner = tk.Frame(emerg, bg='#da3633')
        emerg_inner.pack(fill='x', padx=20, pady=14)

        tk.Label(emerg_inner, text="⚠",
                 font=('Arial', 18, 'bold'),
                 bg='#da3633', fg='white').pack(side='left', padx=(0, 12))

        emerg_txt = tk.Frame(emerg_inner, bg='#da3633')
        emerg_txt.pack(side='left', fill='x', expand=True)

        tk.Label(emerg_txt, text="EMERGENCY ALERT",
                 font=('Arial', 13, 'bold'),
                 bg='#da3633', fg='white',
                 anchor='w').pack(fill='x')

        tk.Label(emerg_txt,
                 text="Tap for immediate assistance",
                 font=('Arial', 9),
                 bg='#da3633', fg='#ffa8a0',
                 anchor='w').pack(fill='x')

        tk.Label(emerg_inner, text="→",
                 font=('Arial', 18, 'bold'),
                 bg='#da3633', fg='white').pack(side='right')

        for w in [emerg, emerg_inner, emerg_txt] + list(emerg_inner.winfo_children()) + list(emerg_txt.winfo_children()):
            w.bind('<Button-1>', lambda e: self.app_controller.show_emergency())
            w.bind('<Enter>', lambda e: emerg.config(bg='#b91c1c') or self._recolor(emerg, '#b91c1c'))
            w.bind('<Leave>', lambda e: emerg.config(bg='#da3633') or self._recolor(emerg, '#da3633'))

        # Exit link
        exit_lbl = tk.Label(center,
                            text="← Exit Application",
                            font=('Arial', 9),
                            bg='#0d1117', fg='#484f58',
                            cursor='hand2')
        exit_lbl.pack(pady=(14, 0))
        exit_lbl.bind('<Button-1>', lambda e: self.exit_app())
        exit_lbl.bind('<Enter>', lambda e: exit_lbl.config(fg='#8b949e'))
        exit_lbl.bind('<Leave>', lambda e: exit_lbl.config(fg='#484f58'))

        # ═══════════════════════════════════════════════════
        # BOTTOM STATUS BAR
        # ═══════════════════════════════════════════════════
        footer = tk.Frame(self, bg='#161b22', height=38)
        footer.pack(fill='x', side='bottom')
        footer.pack_propagate(False)

        tk.Label(footer,
                 text="SilentChat — Assistive Communication for Deaf & Mute Individuals  •  All processing is offline  •  Your data stays on this device",
                 font=('Arial', 8),
                 bg='#161b22', fg='#484f58').pack(side='left', padx=24, pady=10)

    # ── helpers ────────────────────────────────────────────
    def _recolor(self, root_frame, color):
        """Recursively recolor all children of a frame."""
        try:
            for w in root_frame.winfo_children():
                try:
                    w.config(bg=color)
                    self._recolor(w, color)
                except:
                    pass
        except:
            pass

    def _make_card(self, parent, card):
        """Create a clickable action card."""
        bg    = card['bg']
        hover = card['hover']

        frame = tk.Frame(parent, bg=bg, cursor='hand2')
        frame.pack(fill='x', pady=5)

        inner = tk.Frame(frame, bg=bg)
        inner.pack(fill='x', padx=20, pady=14)

        # Icon
        tk.Label(inner, text=card['icon'],
                 font=('Arial', 20, 'bold'),
                 bg=bg, fg='white',
                 width=3).pack(side='left')

        # Text block
        txt = tk.Frame(inner, bg=bg)
        txt.pack(side='left', fill='x', expand=True, padx=10)

        tk.Label(txt, text=card['title'],
                 font=('Arial', 12, 'bold'),
                 bg=bg, fg='white',
                 anchor='w').pack(fill='x')

        tk.Label(txt, text=card['sub'],
                 font=('Arial', 9),
                 bg=bg, fg='#c9d1d9' if bg != '#21262d' else '#8b949e',
                 anchor='w').pack(fill='x')

        # Arrow
        arrow = tk.Label(inner, text="→",
                         font=('Arial', 18, 'bold'),
                         bg=bg, fg='white')
        arrow.pack(side='right')

        # Bind click + hover to all children
        all_widgets = [frame, inner, txt, arrow] + \
                      list(inner.winfo_children()) + \
                      list(txt.winfo_children())

        for w in all_widgets:
            w.bind('<Button-1>', lambda e, c=card: c['cmd']())
            w.bind('<Enter>',    lambda e, f=frame, h=hover: (f.config(bg=h), self._recolor(f, h)))
            w.bind('<Leave>',    lambda e, f=frame, b=bg:    (f.config(bg=b),  self._recolor(f, b)))

    # ── navigation ─────────────────────────────────────────
    def start_guest(self):
        self.app_controller.show_guest_communication()

    def open_accounts(self):
        self.app_controller.show_account_selection()

    def create_account(self):
        self.app_controller.show_account_creation_step1()

    def open_settings(self):
        self.app_controller.show_settings()

    def exit_app(self):
        if messagebox.askyesno("Exit SilentChat",
                               "Are you sure you want to exit?",
                               icon='question'):
            self.app_controller.on_closing()
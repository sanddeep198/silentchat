# ui/how_to_use_screen.py
import tkinter as tk
from tkinter import ttk
import os
from PIL import Image, ImageTk
from ui.base_screen import BaseScreen
from ui.theme import *

class HowToUseScreen(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.photo_cache = {}
        self._scroll_bindings = []
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="📖  HOW TO USE SILENTCHAT",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        # Bottom bar first so it never gets pushed off
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=65)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')
        b = tk.Button(btn_c, text="⬅  BACK TO MAIN MENU",
                      command=self.back_to_main,
                      font=FONT_BTN, bg=BG_HOVER, fg=TEXT_WHITE,
                      activebackground=BORDER, width=22, height=2,
                      cursor='hand2', relief='flat')
        b.pack()
        b.bind('<Enter>', lambda e: b.config(bg=BORDER))
        b.bind('<Leave>', lambda e: b.config(bg=BG_HOVER))

        # Notebook
        nb_frame = tk.Frame(self, bg=BG_MAIN)
        nb_frame.pack(fill='both', expand=True, padx=0, pady=0)

        style = ttk.Style()
        style.configure("Manual.TNotebook", background=BG_MAIN)
        style.configure("Manual.TNotebook.Tab",
                        font=('Arial', 13, 'bold'), padding=[20, 8])

        self.notebook = ttk.Notebook(nb_frame, style="Manual.TNotebook")
        self.notebook.pack(fill='both', expand=True)

        self.tab_usage    = tk.Frame(self.notebook, bg=BG_MAIN)
        self.tab_gestures = tk.Frame(self.notebook, bg=BG_MAIN)
        self.notebook.add(self.tab_usage,    text="📋  How To Use")
        self.notebook.add(self.tab_gestures, text="✋  Gesture Signs")

        self._build_usage_tab()
        self._build_gestures_tab()

    # ── Scrollable frame helper ──────────────────────────
    def _make_scroll_area(self, parent):
        """Returns (canvas, inner_frame). Handles proper full-width expansion."""
        outer = tk.Frame(parent, bg=BG_MAIN)
        outer.pack(fill='both', expand=True)
        outer.grid_rowconfigure(0, weight=1)
        outer.grid_columnconfigure(0, weight=1)

        canvas = tk.Canvas(outer, bg=BG_MAIN, highlightthickness=0)
        sb = ttk.Scrollbar(outer, orient='vertical', command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)

        canvas.grid(row=0, column=0, sticky='nsew')
        sb.grid(row=0, column=1, sticky='ns')

        inner = tk.Frame(canvas, bg=BG_MAIN)
        win_id = canvas.create_window((0, 0), window=inner, anchor='nw')

        # Make inner frame always fill full canvas width
        def _on_canvas_resize(e):
            canvas.itemconfig(win_id, width=e.width)
        canvas.bind('<Configure>', _on_canvas_resize)

        inner.bind("<Configure>",
                   lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        # Scroll only when mouse is over THIS canvas
        def _on_enter(e):
            canvas.bind_all("<MouseWheel>",
                lambda ev: canvas.yview_scroll(int(-1*(ev.delta/120)), "units"))
        def _on_leave(e):
            canvas.unbind_all("<MouseWheel>")

        canvas.bind('<Enter>', _on_enter)
        canvas.bind('<Leave>', _on_leave)

        return canvas, inner

    # ── TAB 1 — HOW TO USE ──────────────────────────────
    def _build_usage_tab(self):
        _, inner = self._make_scroll_area(self.tab_usage)

        sections = [
            ("🚀  GETTING STARTED", BLUE, [
                ("1. Guest Mode — No Account Needed",
                 "Click START AS GUEST on the main screen.\n"
                 "Show any of the 9 basic hand gestures to the camera.\n"
                 "Hold the gesture steady for 1.5 seconds.\n"
                 "The app speaks your message aloud automatically."),
                ("2. Creating Your Account",
                 "Click CREATE NEW ACCOUNT on the main screen.\n"
                 "Enter your name and choose your dominant hand (Left / Right / Both).\n"
                 "Complete hand calibration — show your hand 10 times.\n"
                 "Practice 3 basic gestures to confirm everything works.\n"
                 "Your account is saved — custom gestures persist between sessions."),
                ("3. Logging In",
                 "Click MY ACCOUNT on the main screen.\n"
                 "Click your name card to log in.\n"
                 "You will go to your personal dashboard."),
            ]),
            ("🤚  GESTURE COMMUNICATION", GREEN, [
                ("How It Works",
                 "Show your hand clearly inside the green guide box.\n"
                 "Hold the gesture still — the progress bar fills up.\n"
                 "After 1.5 seconds the app speaks the message aloud.\n"
                 "The bottom bar shows the last confirmed gesture."),
                ("Tips for Best Recognition",
                 "Good lighting — face a light source, avoid backlight.\n"
                 "Keep hand 30–80 cm from camera.\n"
                 "Plain background works best — avoid busy patterns.\n"
                 "If orange 'Low confidence' warning shows — adjust hand position.\n"
                 "Use REPEAT LAST MESSAGE to say the same thing again."),
                ("When Gestures Fail",
                 "Use Picture Communication — tap pictures instead of gestures.\n"
                 "Use Text to Speech — type your message for the app to speak.\n"
                 "Press Emergency for urgent situations."),
            ]),
            ("🖼️  PICTURE COMMUNICATION", PURPLE, [
                ("How It Works",
                 "Open from dashboard or guest screen.\n"
                 "Tap any picture card — app speaks that message immediately.\n"
                 "No hand gestures needed. Works for everyone."),
                ("Custom Pictures",
                 "After training a custom gesture, its photo appears here.\n"
                 "Photo shows your actual hand doing the gesture.\n"
                 "Makes it easy to find and tap the right picture."),
            ]),
            ("➕  TRAINING CUSTOM GESTURES", ORANGE, [
                ("What Are Custom Gestures?",
                 "9 basic gestures come pre-installed (HELP, WATER, etc.).\n"
                 "Add your own personal gestures on top.\n"
                 "Example: DOCTOR  →  'I need the doctor'\n"
                 "Example: FAMILY  →  'Please call my family'\n"
                 "Example: TIRED   →  'I am very tired'"),
                ("Step-by-Step",
                 "Step 1  Enter a name (e.g. NURSE) and message (e.g. I need the nurse).\n"
                 "Step 2  Choose sample count — 50 is recommended.\n"
                 "Step 3  Show your gesture to camera — samples captured automatically.\n"
                 "Step 4  Click CAPTURE GESTURE PHOTO — 10 second countdown.\n"
                 "        Position your hand clearly before countdown ends.\n"
                 "Step 5  Test your gesture 3 times to confirm recognition.\n"
                 "Step 6  Gesture saved to your account automatically."),
                ("Two-Hand Users",
                 "Select 'Both Hands' when creating account.\n"
                 "System trains on left and right hand data.\n"
                 "Either hand triggers your gestures during use."),
            ]),
            ("🗣  TEXT TO SPEECH", '#0d9488', [
                ("Speak Tab",
                 "Type any message → click SPEAK → app reads it aloud.\n"
                 "Use Quick Phrases for common messages.\n"
                 "Recent messages saved for quick repeat."),
                ("Listen Tab — 2-Way Communication",
                 "For the OTHER person (doctor, nurse, family).\n"
                 "They click START, speak into microphone, click STOP.\n"
                 "Their words appear as text on screen for you to read."),
            ]),
            ("🚨  EMERGENCY", RED, [
                ("Triggering",
                 "Click any EMERGENCY button on any screen.\n"
                 "Screen flashes red and white — alarm sounds immediately.\n"
                 "Draws attention from nearby staff."),
                ("Cancelling",
                 "Hold HOLD TO CANCEL button for 3 full seconds.\n"
                 "Prevents accidental cancellation.\n"
                 "Returns to the screen you were on before."),
            ]),
        ]

        for sec_title, color, items in sections:
            hdr = tk.Frame(inner, bg=color)
            hdr.pack(fill='x', padx=0, pady=(18, 0))
            tk.Label(hdr, text=sec_title,
                     font=('Arial', 14, 'bold'),
                     bg=color, fg=TEXT_WHITE).pack(
                         pady=10, padx=20, anchor='w')
            for title, body in items:
                card = tk.Frame(inner, bg=BG_CARD)
                card.pack(fill='x', padx=0, pady=1)
                tk.Label(card, text=title,
                         font=('Arial', 11, 'bold'),
                         bg=BG_CARD, fg=color,
                         anchor='w').pack(fill='x', padx=20, pady=(10, 3))
                tk.Label(card, text=body,
                         font=('Arial', 10),
                         bg=BG_CARD, fg=TEXT_SECONDARY,
                         justify='left', anchor='w',
                         wraplength=1100).pack(
                             fill='x', padx=20, pady=(0, 12))

        # Spacer at bottom
        tk.Frame(inner, bg=BG_MAIN, height=30).pack()

    # ── TAB 2 — GESTURE SIGNS ───────────────────────────
    def _build_gestures_tab(self):
        _, inner = self._make_scroll_area(self.tab_gestures)

        tk.Label(inner,
                 text="These are the 9 built-in hand signs recognised by SilentChat.\n"
                      "Add your hand sign photos to  data/images/hand_signs/  to display them here.",
                 font=('Arial', 11), bg=BG_MAIN,
                 fg=TEXT_SECONDARY, justify='center').pack(pady=(15, 10))

        # ── ADD YOUR HAND SIGN IMAGE PATHS HERE ──
        # Put images in:  data/images/hand_signs/
        # Name them exactly as listed in the third column below.
        # Any missing image shows a placeholder card automatically.
        gestures = [
            ("HELP",      "I need help",                 "help.png"),
            ("YES",       "Yes",                         "yes.png"),
            ("NO",        "No",                          "no.png"),
            ("PAIN",      "I am in pain",                "pain.png"),
            ("THANK YOU", "Thank you",                   "thank_you.png"),
            ("WATER",     "I need water",                "water.png"),
            ("FOOD",      "I need food",                 "food.png"),
            ("MEDICINE",  "I need medicine",             "medicine.png"),
            ("TOILET",    "I need to use the bathroom",  "toilet.png"),
        ]

        grid = tk.Frame(inner, bg=BG_MAIN)
        grid.pack(fill='both', expand=True, padx=20, pady=10)
        for col in range(3):
            grid.grid_columnconfigure(col, weight=1)

        for idx, (name, message, fname) in enumerate(gestures):
            row, col = divmod(idx, 3)
            path = os.path.join("data", "images", "hand_signs", fname)
            self._gesture_card(grid, name, message, path, row, col)

        # How-to-add note
        note = tk.Frame(inner, bg=BG_CARD)
        note.pack(fill='x', padx=20, pady=20)
        tk.Label(note, text="📂  To add gesture photos:",
                 font=('Arial', 11, 'bold'),
                 bg=BG_CARD, fg=ORANGE).pack(anchor='w', padx=16, pady=(12, 3))
        tk.Label(note,
                 text="Place your hand sign images in:  data/images/hand_signs/\n"
                      "Name them exactly:  help.png  yes.png  no.png  pain.png  "
                      "thank_you.png  water.png  food.png  medicine.png  toilet.png\n"
                      "Recommended: clear photo of hand sign, white or plain background, ~300×400 px.",
                 font=('Arial', 10),
                 bg=BG_CARD, fg=TEXT_SECONDARY,
                 justify='left').pack(anchor='w', padx=16, pady=(0, 12))

        tk.Frame(inner, bg=BG_MAIN, height=30).pack()

    def _gesture_card(self, parent, name, message, img_path, row, col):
        card = tk.Frame(parent, bg=BG_CARD, relief='flat')
        card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')

        photo = self._load_image(img_path)
        if photo:
            lbl = tk.Label(card, image=photo, bg=BG_CARD)
            lbl.image = photo
            lbl.pack(pady=(15, 8))
        else:
            ph = tk.Frame(card, bg=BG_MAIN, width=200, height=240)
            ph.pack(pady=(15, 8))
            ph.pack_propagate(False)
            tk.Label(ph, text="✋", font=('Arial', 60),
                     bg=BG_MAIN).place(relx=0.5, rely=0.35, anchor='center')
            tk.Label(ph,
                     text="Add image:\ndata/images/hand_signs/",
                     font=('Arial', 9), bg=BG_MAIN,
                     fg=TEXT_MUTED, justify='center').place(
                         relx=0.5, rely=0.78, anchor='center')

        tk.Label(card, text=name,
                 font=('Arial', 14, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE).pack(pady=(0, 4))
        tk.Frame(card, bg=GREEN, height=2).pack(fill='x', padx=20)
        tk.Label(card, text=f'"{message}"',
                 font=('Arial', 10), bg=BG_CARD,
                 fg=TEXT_GREEN, wraplength=200,
                 justify='center').pack(pady=(5, 15))

    def _load_image(self, path):
        if path in self.photo_cache:
            return self.photo_cache[path]
        if not os.path.exists(path):
            return None
        try:
            img = Image.open(path)
            img.thumbnail((220, 280), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            self.photo_cache[path] = photo
            return photo
        except:
            return None

    def show(self):
        super().show()

    def hide(self):
        try:
            self.unbind_all("<MouseWheel>")
        except:
            pass
        super().hide()

    def back_to_main(self):
        self.app_controller.show_welcome()
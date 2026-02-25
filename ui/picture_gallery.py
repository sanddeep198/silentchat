# ui/picture_gallery.py
import tkinter as tk
from tkinter import ttk
import threading
import os
from PIL import Image, ImageTk
from ui.base_screen import BaseScreen
from ui.theme import *

class PictureGalleryScreen(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.last_spoken_picture = None
        self.speaking = False
        self.photo_cache = {}
        self.default_gestures = {
            "help":      ("I need help",              "🆘"),
            "yes":       ("Yes",                      "✅"),
            "no":        ("No",                       "❌"),
            "pain":      ("I am in pain",             "😖"),
            "thank_you": ("Thank you",                "🙏"),
            "water":     ("I need water",             "💧"),
            "food":      ("I need food",              "🍽️"),
            "medicine":  ("I need medicine",          "💊"),
            "toilet":    ("I need to use the bathroom","🚽"),
        }
        self.create_widgets()

    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="🖼️  PICTURE COMMUNICATION",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        # Scrollable main area
        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=15, pady=15)

        canvas = tk.Canvas(main, bg=BG_MAIN, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main, orient='vertical', command=canvas.yview)
        content_frame = tk.Frame(canvas, bg=BG_MAIN)
        content_frame.bind("<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=content_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        def _scroll(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _scroll)

        # Basic gestures
        self.create_section(content_frame, "DEFAULT GESTURES (9)",
                            self.default_gestures, is_custom=False)

        # Custom gestures placeholder
        self.custom_section = tk.Frame(content_frame, bg=BG_MAIN)
        self.custom_section.pack(fill='x', pady=20)

        # Last message display
        msg_frame = tk.Frame(self, bg=BG_PANEL)
        msg_frame.pack(fill='x', side='bottom')
        tk.Label(msg_frame, text="Last Message:",
                 font=('Arial', 9, 'bold'),
                 bg=BG_PANEL, fg=TEXT_SECONDARY).pack(pady=(8, 2))
        self.last_message_label = tk.Label(msg_frame, text="(None yet — click a picture)",
                                           font=('Arial', 16, 'bold'),
                                           bg=BG_PANEL, fg=TEXT_GREEN,
                                           wraplength=1000)
        self.last_message_label.pack(pady=(0, 8))

        # Bottom nav
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=70)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        self.repeat_btn = tk.Button(btn_c, text="🔊  REPEAT LAST",
                                    command=self.repeat_last,
                                    font=FONT_BTN, bg=BLUE, fg=TEXT_WHITE,
                                    activebackground=BLUE_HOVER,
                                    width=14, height=2, cursor='hand2',
                                    relief='flat', state='disabled')
        self.repeat_btn.pack(side='left', padx=8)

        tk.Button(btn_c, text="⬅  BACK",
                  command=self.back_to_previous,
                  font=FONT_BTN, bg=BG_HOVER, fg=TEXT_WHITE,
                  activebackground=BORDER, width=10, height=2,
                  cursor='hand2', relief='flat').pack(side='left', padx=8)

        tk.Button(btn_c, text="⚠  EMERGENCY ⚠",
                  command=self.app_controller.show_emergency,
                  font=FONT_BTN, bg=RED, fg=TEXT_WHITE,
                  activebackground=RED_HOVER, width=14, height=2,
                  cursor='hand2', relief='flat').pack(side='left', padx=8)

    def create_section(self, parent, title, gestures_dict, is_custom=False):
        section = tk.LabelFrame(parent, text=f"  {title}  ",
                                font=('Arial', 13, 'bold'),
                                bg=BG_MAIN, fg=TEXT_SECONDARY,
                                padx=15, pady=15)
        section.pack(fill='x', pady=15)
        grid = tk.Frame(section, bg=BG_MAIN)
        grid.pack(fill='x', expand=True)
        for idx, (key, (message, emoji)) in enumerate(gestures_dict.items()):
            row, col = idx // 5, idx % 5
            self.create_picture_button(grid, key.upper(), message,
                                       emoji, key, row, col, is_custom)

    def create_picture_button(self, parent, name, message, emoji,
                              key, row, col, is_custom=False):
        btn = tk.Frame(parent, bg=BG_CARD, relief='flat', bd=0, cursor='hand2')
        btn.grid(row=row, column=col, padx=10, pady=8, sticky='nsew')
        parent.grid_columnconfigure(col, weight=1)

        if is_custom:
            username = self.app_controller.user_manager.current_user
            img_path = f"data/images/user_pictures/{username}/{key.lower()}.png"
        else:
            img_path = f"data/images/basic_gestures/{key}.png"

        photo = self.load_image(img_path)
        if photo:
            lbl = tk.Label(btn, image=photo, bg=BG_CARD, cursor='hand2')
            lbl.image = photo
            lbl.pack(pady=(8, 5))
        else:
            tk.Label(btn, text=emoji, font=('Arial', 50),
                     bg=BG_CARD, cursor='hand2').pack(pady=(12, 5))

        tk.Label(btn, text=name, font=('Arial', 10, 'bold'),
                 bg=BG_CARD, fg=TEXT_WHITE, cursor='hand2').pack(pady=(0, 2))
        tk.Label(btn, text=message, font=FONT_SMALL,
                 bg=BG_CARD, fg=TEXT_SECONDARY,
                 wraplength=120, cursor='hand2').pack(pady=(0, 8))

        all_w = [btn] + list(btn.winfo_children())

        def on_click(e=None):
            self.speak_picture(name, message)

        def on_enter(e):
            for w in all_w:
                try: w.config(bg=BG_HOVER)
                except: pass

        def on_leave(e):
            for w in all_w:
                try: w.config(bg=BG_CARD)
                except: pass

        for w in all_w:
            w.bind('<Button-1>', on_click)
            w.bind('<Enter>', on_enter)
            w.bind('<Leave>', on_leave)

    def load_image(self, path):
        if path in self.photo_cache:
            return self.photo_cache[path]
        if not os.path.exists(path):
            return None
        try:
            img = Image.open(path)
            img.thumbnail((140, 180), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            self.photo_cache[path] = photo
            return photo
        except:
            return None

    def show(self):
        super().show()
        self.load_custom_gestures()

    def hide(self):
        try:
            self.unbind_all("<MouseWheel>")
        except:
            pass
        super().hide()

    def load_custom_gestures(self):
        for w in self.custom_section.winfo_children():
            w.destroy()

        um = self.app_controller.user_manager

        # Clear cached user-specific images so switching users shows correct photos
        user_cache_keys = [k for k in self.photo_cache 
                        if 'user_pictures' in k]
        for k in user_cache_keys:
            del self.photo_cache[k]

        if not um.current_user_data:
            return

        custom = um.current_user_data.get('custom_gestures', [])
        if not custom:
            return

        custom_dict = {g.get('name','?').lower(): (g.get('message',''), '👍')
                    for g in custom}
        if custom_dict:
            self.create_section(self.custom_section,
                                f"YOUR CUSTOM GESTURES ({len(custom_dict)})",
                                custom_dict, is_custom=True)


    def speak_picture(self, name, message):
        if self.speaking:
            return
        self.last_message_label.config(text=message, fg=ORANGE)
        self.after(300, lambda: self.last_message_label.config(fg=TEXT_GREEN))

        def speak_thread():
            self.speaking = True
            self.app_controller.audio.speak(message, wait=True)
            self.speaking = False
            self.last_spoken_picture = name
            self.after(0, lambda: self.repeat_btn.config(state='normal'))
            um = self.app_controller.user_manager
            if um.current_user_data:
                um.add_message_to_history(message, name)
                um.increment_message_count()

        threading.Thread(target=speak_thread, daemon=True).start()

    def repeat_last(self):
        if self.last_spoken_picture and not self.speaking:
            message = self.last_message_label.cget('text')
            self.speak_picture(self.last_spoken_picture, message)

    def back_to_previous(self):
        if self.app_controller.user_manager.current_user:
            self.app_controller.show_user_dashboard()
        else:
            self.app_controller.show_guest_communication()
            

    def cleanup(self):
        if self.app_controller.audio:
            self.app_controller.audio.stop_all()
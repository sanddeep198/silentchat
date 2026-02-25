# # ui/picture_gallery.py
# # ============================================================
# # PICTURE GALLERY - FULL SCREEN LAYOUT
# # ============================================================
# # Features:
# # - Full horizontal screen usage
# # - Default gestures in one category
# # - Custom gestures in separate category
# # - Placeholder images for custom gestures
# # - Sound on click
# # - Bottom message display
# # ============================================================

# import tkinter as tk
# from tkinter import ttk
# import threading
# import os
# from PIL import Image, ImageTk
# from ui.base_screen import BaseScreen

# class PictureGalleryScreen(BaseScreen):
#     """Picture gallery with full-screen layout."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
#         self.last_spoken_picture = None
#         self.speaking = False
#         self.photo_cache = {}
        
#         # Default gestures with emoji
#         self.default_gestures = {
#             "help": ("I need help", "🆘"),
#             "yes": ("Yes", "✅"),
#             "no": ("No", "❌"),
#             "pain": ("I am in pain", "😖"),
#             "thank_you": ("Thank you", "🙏"),
#             "water": ("I need water", "💧"),
#             "food": ("I need food", "🍽️"),
#             "medicine": ("I need medicine", "💊"),
#             "toilet": ("I need to use the bathroom", "🚽")
#         }
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create full-screen gallery UI."""
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
#         tk.Label(
#             title_frame,
#             text="📸 PICTURE COMMUNICATION",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content with full width
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=15, pady=15)
        
#         # Canvas with scrollbar for full content
#         canvas = tk.Canvas(main_container, bg='#ecf0f1',
#                           highlightthickness=0)
#         scrollbar = ttk.Scrollbar(main_container, orient='vertical',
#                                  command=canvas.yview)
        
#         content_frame = tk.Frame(canvas, bg='#ecf0f1')
#         content_frame.bind(
#             "<Configure>",
#             lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
#         )
        
#         canvas.create_window((0, 0), window=content_frame, anchor='nw')
#         canvas.configure(yscrollcommand=scrollbar.set)
#         canvas.pack(side='left', fill='both', expand=True)
#         scrollbar.pack(side='right', fill='y')
        
#         # Mousewheel support
#         def _on_mousewheel(event):
#             canvas.yview_scroll(int(-1*(event.delta/120)), "units")
#         canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
#         # DEFAULT GESTURES SECTION
#         self.create_category_section(
#             content_frame,
#             "DEFAULT GESTURES (9)",
#             self.default_gestures,
#             is_custom=False
#         )
        
#         # CUSTOM GESTURES SECTION
#         self.custom_section = tk.Frame(content_frame, bg='#ecf0f1')
#         self.custom_section.pack(fill='x', pady=20)
        
#         # Bottom message display
#         message_frame = tk.Frame(self, bg='#34495e', relief='solid',
#                                 bd=2)
#         message_frame.pack(fill='x', side='bottom')
#         tk.Label(
#             message_frame,
#             text="Last Message:",
#             font=('Arial', 9, 'bold'),
#             bg='#34495e',
#             fg='#95a5a6'
#         ).pack(pady=(8, 2))
        
#         self.last_message_label = tk.Label(
#             message_frame,
#             text="(None yet - Click a picture)",
#             font=('Arial', 16, 'bold'),
#             bg='#34495e',
#             fg='#27ae60',
#             wraplength=1000
#         )
#         self.last_message_label.pack(pady=(0, 8))
        
#         # Bottom navigation bar
#         bottom_frame = tk.Frame(self, bg='#34495e', height=70)
#         bottom_frame.pack(fill='x', side='bottom')
#         bottom_frame.pack_propagate(False)
        
#         button_container = tk.Frame(bottom_frame, bg='#34495e')
#         button_container.place(relx=0.5, rely=0.5, anchor='center')
        
#         self.repeat_btn = tk.Button(
#             button_container,
#             text="🔊 REPEAT LAST",
#             command=self.repeat_last,
#             font=('Arial', 10, 'bold'),
#             bg='#3498db',
#             fg='white',
#             activebackground='#2980b9',
#             width=14,
#             height=2,
#             cursor='hand2',
#             relief='flat',
#             state='disabled'
#         )
#         self.repeat_btn.pack(side='left', padx=8)
        
#         tk.Button(
#             button_container,
#             text="⬅ BACK",
#             command=self.back_to_previous,
#             font=('Arial', 10, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=10,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=8)
        
#         tk.Button(
#             button_container,
#             text="⚠ EMERGENCY ⚠",
#             command=self.app_controller.show_emergency,
#             font=('Arial', 10, 'bold'),
#             bg='#e74c3c',
#             fg='white',
#             activebackground='#c0392b',
#             width=14,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=8)
    
#     def create_category_section(self, parent, category_name,
#                                gestures_dict, is_custom=False):
#         """Create category section with picture buttons."""
#         category_frame = tk.LabelFrame(
#             parent,
#             text=category_name,
#             font=('Arial', 14, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50',
#             padx=15,
#             pady=15
#         )
#         category_frame.pack(fill='x', pady=15)
        
#         # Grid of buttons - use full width
#         pictures_grid = tk.Frame(category_frame, bg='#ecf0f1')
#         pictures_grid.pack(fill='x')
        
#         # Configure grid to use full width
#         grid_frame = tk.Frame(pictures_grid, bg='#ecf0f1')
#         grid_frame.pack(fill='x', expand=True)
        
#         for idx, (gesture_key, (message, emoji)) in enumerate(
#             gestures_dict.items()
#         ):
#             row = idx // 5  # 5 columns for full width
#             col = idx % 5
#             self.create_picture_button(
#                 grid_frame,
#                 gesture_key.upper(),
#                 message,
#                 emoji,
#                 gesture_key,
#                 row,
#                 col,
#                 is_custom=is_custom
#             )
    
#     def create_picture_button(self, parent, name, message, emoji,
#                              key, row, col, is_custom=False):
#         """Create individual picture button."""
#         btn_frame = tk.Frame(
#             parent,
#             bg='white',
#             relief='raised',
#             bd=3,
#             cursor='hand2'
#         )
#         btn_frame.grid(row=row, column=col, padx=10, pady=8, sticky='nsew')

        
#         # Make columns equal width
#         parent.grid_columnconfigure(col, weight=1)
        
#         # Try to load image
#         if not is_custom:
#             image_path = f"data/images/basic_gestures/{key}.png"
#         else:
#             image_path = f"data/images/user_pictures/{self.app_controller.user_manager.current_user}/{key.lower()}.png"
        
#         photo = self.load_image(image_path)
        
#         if photo:
#             # Display image
#             img_label = tk.Label(
#                 btn_frame,
#                 image=photo,
#                 bg='white',
#                 cursor='hand2'
#             )
#             img_label.image = photo
#             img_label.pack(pady=(5, 5))
#         else:
#             # Fallback: Emoji + colored background
#             emoji_label = tk.Label(
#                 btn_frame,
#                 text=emoji,
#                 font=('Arial', 50),
#                 bg='white',
#                 cursor='hand2'
#             )
#             emoji_label.pack(pady=(10, 5))
        
#         # Name label
#         name_label = tk.Label(
#             btn_frame,
#             text=name,
#             font=('Arial', 10, 'bold'),
#             bg='white',
#             fg='#2c3e50',
#             cursor='hand2'
#         )
#         name_label.pack(pady=(0, 2))
        
#         # Message preview
#         preview_label = tk.Label(
#             btn_frame,
#             text=message,
#             font=('Arial', 8),
#             bg='white',
#             fg='#7f8c8d',
#             wraplength=120,
#             cursor='hand2'
#         )
#         preview_label.pack(pady=(0, 8))
        
#         # Click handler
#         def on_click(event=None):
#             self.speak_picture(name, message)
        
#         btn_frame.bind('<Button-1>', on_click)
#         name_label.bind('<Button-1>', on_click)
#         preview_label.bind('<Button-1>', on_click)
        
#         # Hover effects
#         def on_enter(event):
#             btn_frame.config(bg='#e8f8f5', relief='sunken')
#             name_label.config(bg='#e8f8f5')
#             preview_label.config(bg='#e8f8f5')
        
#         def on_leave(event):
#             btn_frame.config(bg='white', relief='raised')
#             name_label.config(bg='white')
#             preview_label.config(bg='white')
        
#         btn_frame.bind('<Enter>', on_enter)
#         btn_frame.bind('<Leave>', on_leave)
#         name_label.bind('<Enter>', on_enter)
#         name_label.bind('<Leave>', on_leave)
#         preview_label.bind('<Enter>', on_enter)
#         preview_label.bind('<Leave>', on_leave)
    
#     def load_image(self, image_path):
#         """Load and cache image as PhotoImage."""
#         if image_path in self.photo_cache:
#             return self.photo_cache[image_path]
        
#         if not os.path.exists(image_path):
#             return None
        
#         try:
#             img = Image.open(image_path)
#             img.thumbnail((140, 180), Image.Resampling.LANCZOS)
#             photo = ImageTk.PhotoImage(img)
#             self.photo_cache[image_path] = photo
#             return photo
#         except Exception as e:
#             print(f"[PictureGallery] Error loading {image_path}: {e}")
#             return None
    
#     def show(self):
#         """Load and display."""
#         super().show()
#         self.load_custom_gestures()
    
#     def load_custom_gestures(self):
#         """Load and display custom gestures."""
#         # Clear previous
#         for widget in self.custom_section.winfo_children():
#             widget.destroy()
        
#         # Check if user logged in
#         user_manager = self.app_controller.user_manager
#         if not user_manager.current_user_data:
#             return
        
#         user_data = user_manager.current_user_data
#         custom_gestures = user_data.get('custom_gestures', [])
        
#         if not custom_gestures:
#             return
        
#         # Build custom dictionary
#         custom_dict = {}
#         for gesture in custom_gestures:
#             gesture_name = gesture.get('name', 'UNKNOWN').upper()
#             gesture_message = gesture.get('message',
#                                          f'Gesture: {gesture_name}')
#             emoji = "👍"  # Default emoji
#             custom_dict[gesture_name.lower()] = (gesture_message,
#                                                 emoji)
        
#         # Create section
#         if custom_dict:
#             self.create_category_section(
#                 self.custom_section,
#                 f"YOUR CUSTOM GESTURES ({len(custom_dict)})",
#                 custom_dict,
#                 is_custom=True
#             )
    
#     def speak_picture(self, picture_name, message):
#         """Speak picture message with sound."""
#         if self.speaking:
#             return
        
#         print(f"[PictureGallery] Speaking: {picture_name}")
        
#         # Update display
#         self.last_message_label.config(
#             text=message,
#             fg='#27ae60'
#         )
        
#         # Flash effect
#         self.last_message_label.config(fg='#f39c12')
#         self.after(300, lambda:
#                   self.last_message_label.config(fg='#27ae60'))
        
#         # Play sound effect if available
#         self.play_click_sound()
        

#         def speak_thread():
#             self.speaking = True
#             self.app_controller.audio.speak(message, wait=True)
#             self.speaking = False
#             self.last_spoken_picture = picture_name
#             self.after(0, lambda: self.repeat_btn.config(state='normal'))  # ← safe
#             user_manager = self.app_controller.user_manager
#             if user_manager.current_user_data:
#                 user_manager.add_message_to_history(message, picture_name)
#                 user_manager.increment_message_count()

#         thread = threading.Thread(target=speak_thread)
#         thread.daemon = True
#         thread.start()
    
#     def play_click_sound(self):
#         """Play click sound."""
#         try:
#             import pygame
#             if not pygame.mixer.get_init():
#                 pygame.mixer.init()
#             # Create simple beep
#             sample_rate = 22050
#             duration = 0.1
#             freq = 1000
            
#             import numpy as np
#             frames = int(sample_rate * duration)
#             arr = np.sin(2.0 * np.pi * freq * np.linspace(0, duration,
#                                                           frames))
#             arr = (arr * 32767).astype(np.int16)
#             arr = np.repeat(arr.reshape(frames, 1), 2, axis=1)
            
#             sound = pygame.sndarray.make_sound(arr)
#             sound.play()
#         except Exception as e:
#             print(f"[PictureGallery] Could not play sound: {e}")
    
#     def repeat_last(self):
#         """Repeat last picture."""
#         if self.last_spoken_picture and not self.speaking:
#             message = self.last_message_label.cget('text')
#             self.speak_picture(self.last_spoken_picture, message)
    
#     def back_to_previous(self):
#         """Smart back routing."""
#         user_manager = self.app_controller.user_manager
#         if user_manager.current_user:
#             print("[PictureGallery] Back to Dashboard")
#             self.app_controller.show_user_dashboard()
#         else:
#             print("[PictureGallery] Back to Communication")
#             self.app_controller.show_guest_communication()
    
#     def cleanup(self):
#         """Cleanup."""
#         if self.app_controller.audio:
#             self.app_controller.audio.stop_all()
#     def hide(self):
#         try:
#             self.unbind_all("<MouseWheel>")
#         except:
#             pass
#         super().hide()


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
# # ui/custom_gesture_step1.py
# # ============================================================
# # CUSTOM GESTURE TRAINING - STEP 1: NAME YOUR GESTURE (FIXED)
# # ============================================================
# # Fixes:
# # - Proper scrolling for tall content
# # - Compact layout to fit standard screens
# # - Bottom bar always visible
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox, ttk
# from ui.base_screen import BaseScreen

# class CustomGestureStep1(BaseScreen):
#     """Step 1: Name and describe the custom gesture."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create naming interface with proper scrolling."""
        
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
        
#         tk.Label(
#             title_frame,
#             text="TRAIN CUSTOM GESTURE - STEP 1 OF 4",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content with scrolling
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=40, pady=(20, 10))
        
#         # Create canvas for scrolling
#         canvas = tk.Canvas(main_container, bg='#ecf0f1', highlightthickness=0)
#         scrollbar = ttk.Scrollbar(main_container, orient='vertical', command=canvas.yview)
        
#         # Scrollable frame
#         scrollable_frame = tk.Frame(canvas, bg='#ecf0f1')
#         scrollable_frame.bind(
#             "<Configure>",
#             lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
#         )
        
#         canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
#         canvas.configure(yscrollcommand=scrollbar.set)
        
#         canvas.pack(side='left', fill='both', expand=True)
#         scrollbar.pack(side='right', fill='y')
        
#         # Enable mousewheel scrolling
#         def _on_mousewheel(event):
#             canvas.yview_scroll(int(-1*(event.delta/120)), "units")
#         canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
#         # Content inside scrollable frame
#         content_frame = tk.Frame(scrollable_frame, bg='#ecf0f1')
#         content_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
#         # Icon (smaller)
#         tk.Label(
#             content_frame,
#             text="✋",
#             font=('Arial', 40),
#             bg='#ecf0f1'
#         ).pack(pady=(0, 15))
        
#         # Instructions (compact)
#         tk.Label(
#             content_frame,
#             text="Create Your Custom Gesture",
#             font=('Arial', 16, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(pady=(0, 8))
        
#         tk.Label(
#             content_frame,
#             text="Give your gesture a name and message.",
#             font=('Arial', 10),
#             bg='#ecf0f1',
#             fg='#7f8c8d',
#             justify='center'
#         ).pack(pady=(0, 20))
        
#         # Gesture name field
#         name_container = tk.Frame(content_frame, bg='#ecf0f1')
#         name_container.pack(pady=10, fill='x')
        
#         tk.Label(
#             name_container,
#             text="Gesture Name:",
#             font=('Arial', 11, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(anchor='w')
        
#         self.name_entry = tk.Entry(
#             name_container,
#             font=('Arial', 13),
#             width=40,
#             relief='solid',
#             bd=2
#         )
#         self.name_entry.pack(pady=(5, 0))
#         self.name_entry.focus()
        
#         tk.Label(
#             name_container,
#             text="Example: DOCTOR, NURSE, TIRED, HOT, COLD",
#             font=('Arial', 8),
#             bg='#ecf0f1',
#             fg='#95a5a6'
#         ).pack(anchor='w', pady=(3, 0))
        
#         # Message field
#         message_container = tk.Frame(content_frame, bg='#ecf0f1')
#         message_container.pack(pady=10, fill='x')
        
#         tk.Label(
#             message_container,
#             text="What should it say?",
#             font=('Arial', 11, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(anchor='w')
        
#         self.message_entry = tk.Entry(
#             message_container,
#             font=('Arial', 13),
#             width=40,
#             relief='solid',
#             bd=2
#         )
#         self.message_entry.pack(pady=(5, 0))
        
#         tk.Label(
#             message_container,
#             text="Example: I need the doctor, Call my nurse",
#             font=('Arial', 8),
#             bg='#ecf0f1',
#             fg='#95a5a6'
#         ).pack(anchor='w', pady=(3, 0))
        
#         # Examples panel (compact)
#         examples_panel = tk.Frame(content_frame, bg='white', relief='solid', bd=2)
#         examples_panel.pack(pady=(15, 0), fill='x')
        
#         tk.Label(
#             examples_panel,
#             text="💡 Good Custom Gesture Ideas:",
#             font=('Arial', 10, 'bold'),
#             bg='white',
#             fg='#2c3e50'
#         ).pack(pady=(8, 5))
        
#         examples = [
#             "Family: MOM, DAD, SISTER, BROTHER",
#             "Needs: BLANKET, PILLOW, TV, PHONE",
#             "Feelings: TIRED, HOT, COLD, SCARED",
#             "Medical: DOCTOR, NURSE, INJECTION"
#         ]
        
#         for example in examples:
#             tk.Label(
#                 examples_panel,
#                 text=f"• {example}",
#                 font=('Arial', 8),
#                 bg='white',
#                 fg='#34495e',
#                 anchor='w'
#             ).pack(anchor='w', padx=15, pady=1)
        
#         tk.Label(
#             examples_panel,
#             text="",
#             bg='white'
#         ).pack(pady=3)
        
#         # Add some bottom padding for scroll
#         tk.Frame(content_frame, bg='#ecf0f1', height=20).pack()
        
#         # FIXED BOTTOM BAR - Always visible
#         bottom_frame = tk.Frame(self, bg='#34495e', height=80)
#         bottom_frame.pack(fill='x', side='bottom')
#         bottom_frame.pack_propagate(False)
        
#         button_container = tk.Frame(bottom_frame, bg='#34495e')
#         button_container.place(relx=0.5, rely=0.5, anchor='center')
        
#         tk.Button(
#             button_container,
#             text="⬅ CANCEL",
#             command=self.cancel_training,
#             font=('Arial', 11, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=15,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
        
#         tk.Button(
#             button_container,
#             text="CONTINUE →",
#             command=self.validate_and_continue,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=15,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
    
#     def show(self):
#         """Reset form when showing."""
#         super().show()
#         self.name_entry.delete(0, tk.END)
#         self.message_entry.delete(0, tk.END)
#         self.name_entry.focus()
    
#     def validate_and_continue(self):
#         """Validate inputs and proceed to recording."""
        
#         # Get values
#         gesture_name = self.name_entry.get().strip().upper()
#         gesture_message = self.message_entry.get().strip()
        
#         # Validate name
#         if not gesture_name:
#             messagebox.showerror(
#                 "Validation Error",
#                 "Please enter a gesture name."
#             )
#             self.name_entry.focus()
#             return
        
#         if len(gesture_name) < 2:
#             messagebox.showerror(
#                 "Validation Error",
#                 "Gesture name must be at least 2 characters."
#             )
#             self.name_entry.focus()
#             return
        
#         if len(gesture_name) > 20:
#             messagebox.showerror(
#                 "Validation Error",
#                 "Gesture name must be 20 characters or less."
#             )
#             self.name_entry.focus()
#             return
        
#         # Check for alphanumeric and underscores only
#         if not gesture_name.replace('_', '').isalnum():
#             messagebox.showerror(
#                 "Validation Error",
#                 "Gesture name can only contain letters, numbers, and underscores."
#             )
#             self.name_entry.focus()
#             return
        
#         # Validate message
#         if not gesture_message:
#             messagebox.showerror(
#                 "Validation Error",
#                 "Please enter what the gesture should say."
#             )
#             self.message_entry.focus()
#             return
        
#         if len(gesture_message) < 3:
#             messagebox.showerror(
#                 "Validation Error",
#                 "Message must be at least 3 characters."
#             )
#             self.message_entry.focus()
#             return
        
#         # Check if gesture name already exists
#         user_data = self.app_controller.user_manager.current_user_data
#         if user_data:
#             existing_gestures = user_data.get('custom_gestures', [])
#             for gesture in existing_gestures:
#                 if gesture.get('name', '').upper() == gesture_name:
#                     messagebox.showerror(
#                         "Duplicate Gesture",
#                         f"You already have a gesture named '{gesture_name}'.\n"
#                         "Please choose a different name."
#                     )
#                     self.name_entry.focus()
#                     return
        
#         # Check against basic gestures
#         basic_gestures = ['HELP', 'YES', 'NO', 'PAIN', 'THANK_YOU', 'WATER', 'FOOD', 'MEDICINE', 'TOILET']
#         if gesture_name in basic_gestures:
#             messagebox.showerror(
#                 "Reserved Name",
#                 f"'{gesture_name}' is a basic gesture name.\n"
#                 "Please choose a different name for your custom gesture."
#             )
#             self.name_entry.focus()
#             return
        
#         # Store data
#         self.app_controller.custom_gesture_data = {
#             'name': gesture_name,
#             'message': gesture_message
#         }
        
#         print(f"[CustomGesture] Step 1 complete: {gesture_name} -> '{gesture_message}'")
        
#         # Proceed to step 2
#         # self.app_controller.show_custom_gesture_step2()
#         # Proceed to sample count selection (NEW intermediate step)
#         self.app_controller.show_custom_gesture_sample_count()
    
#     def cancel_training(self):
#         """Cancel and return to dashboard."""
#         result = messagebox.askyesno(
#             "Cancel Training",
#             "Cancel custom gesture training?\n\n"
#             "Your progress will not be saved.",
#             icon='warning'
#         )
        
#         if result:
#             print("[CustomGesture] Training cancelled")
#             self.app_controller.show_user_dashboard()
#     def hide(self):
#         """Unbind mousewheel when hiding."""
#         try:
#             self.unbind_all("<MouseWheel>")
#         except:
#             pass
#         super().hide()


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
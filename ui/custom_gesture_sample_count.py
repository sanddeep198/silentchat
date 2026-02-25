# # ui/custom_gesture_sample_count.py
# # ============================================================
# # CUSTOM GESTURE TRAINING - SAMPLE COUNT SELECTION
# # ============================================================
# # Inserted between Step 1 and Step 2
# # Allows user to choose sample count with accuracy prediction
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox
# from ui.base_screen import BaseScreen

# class CustomGestureSampleCount(BaseScreen):
#     """Sample count selection with accuracy prediction."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
#         self.selected_count = 50  # Default recommendation
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create sample count selection interface."""
        
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
        
#         tk.Label(
#             title_frame,
#             text="TRAIN CUSTOM GESTURE - SAMPLE COUNT",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=40, pady=(30, 20))
        
#         # Center content
#         center_frame = tk.Frame(main_container, bg='#ecf0f1')
#         center_frame.place(relx=0.5, rely=0.5, anchor='center')
        
#         # Icon
#         tk.Label(
#             center_frame,
#             text="🎯",
#             font=('Arial', 50),
#             bg='#ecf0f1'
#         ).pack(pady=(0, 15))
        
#         # Main instruction
#         tk.Label(
#             center_frame,
#             text="How many samples do you want to record?",
#             font=('Arial', 16, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(pady=(0, 10))
        
#         tk.Label(
#             center_frame,
#             text="More samples = better accuracy, but takes longer to train",
#             font=('Arial', 10),
#             bg='#ecf0f1',
#             fg='#7f8c8d'
#         ).pack(pady=(0, 25))
        
#         # Sample count options panel
#         options_frame = tk.Frame(center_frame, bg='white', relief='solid', bd=2)
#         options_frame.pack(pady=(0, 20))
        
#         tk.Label(
#             options_frame,
#             text="Choose Sample Count:",
#             font=('Arial', 12, 'bold'),
#             bg='white',
#             fg='#2c3e50'
#         ).pack(pady=(15, 10))
        
#         # Radio buttons for preset counts
#         self.count_var = tk.IntVar(value=50)
        
#         options = [
#             (30, "Quick Training", "~75-80% accuracy", "5-8 minutes", '#e67e22'),
#             (50, "Recommended", "~85-90% accuracy", "8-12 minutes", '#27ae60'),
#             (70, "High Accuracy", "~90-95% accuracy", "12-18 minutes", '#3498db'),
#             (100, "Maximum", "~92-96% accuracy", "18-25 minutes", '#9b59b6')
#         ]
        
#         for count, label, accuracy, time_est, color in options:
#             option_container = tk.Frame(options_frame, bg='white')
#             option_container.pack(fill='x', padx=20, pady=5)
            
#             # Radio button
#             rb = tk.Radiobutton(
#                 option_container,
#                 text="",
#                 variable=self.count_var,
#                 value=count,
#                 bg='white',
#                 activebackground='white',
#                 command=lambda c=count: self.update_selection(c)
#             )
#             rb.pack(side='left')
            
#             # Label frame
#             label_frame = tk.Frame(option_container, bg='white')
#             label_frame.pack(side='left', fill='x', expand=True)
            
#             # Title
#             title_text = f"{count} samples - {label}"
#             if count == 50:
#                 title_text += " ⭐"
            
#             tk.Label(
#                 label_frame,
#                 text=title_text,
#                 font=('Arial', 11, 'bold'),
#                 bg='white',
#                 fg=color,
#                 anchor='w'
#             ).pack(anchor='w')
            
#             # Details
#             tk.Label(
#                 label_frame,
#                 text=f"{accuracy} • Training time: {time_est}",
#                 font=('Arial', 8),
#                 bg='white',
#                 fg='#7f8c8d',
#                 anchor='w'
#             ).pack(anchor='w')
        
#         tk.Frame(options_frame, bg='white', height=10).pack()
        
#         # Custom count option
#         custom_frame = tk.Frame(options_frame, bg='#ecf0f1', relief='solid', bd=1)
#         custom_frame.pack(fill='x', padx=20, pady=(10, 15))
        
#         tk.Label(
#             custom_frame,
#             text="Or enter custom count (30-100):",
#             font=('Arial', 9, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(pady=(8, 5))
        
#         custom_input_frame = tk.Frame(custom_frame, bg='#ecf0f1')
#         custom_input_frame.pack(pady=(0, 8))
        
#         self.custom_entry = tk.Entry(
#             custom_input_frame,
#             font=('Arial', 12),
#             width=10,
#             relief='solid',
#             bd=2,
#             justify='center'
#         )
#         self.custom_entry.pack(side='left', padx=5)
        
#         tk.Button(
#             custom_input_frame,
#             text="Use Custom",
#             command=self.use_custom_count,
#             font=('Arial', 9, 'bold'),
#             bg='#3498db',
#             fg='white',
#             activebackground='#2980b9',
#             width=12,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=5)
        
#         # Why this matters panel
#         info_panel = tk.Frame(center_frame, bg='#d4edda', relief='solid', bd=2)
#         info_panel.pack(pady=(10, 0), fill='x')
        
#         tk.Label(
#             info_panel,
#             text="💡 Why More Samples = Better Accuracy:",
#             font=('Arial', 10, 'bold'),
#             bg='#d4edda',
#             fg='#155724'
#         ).pack(pady=(8, 5))
        
#         reasons = [
#             "✓ Captures natural hand movement variations",
#             "✓ Works better with different angles/distances",
#             "✓ More reliable in various lighting conditions",
#             "✓ Reduces false positive detections"
#         ]
        
#         for reason in reasons:
#             tk.Label(
#                 info_panel,
#                 text=reason,
#                 font=('Arial', 8),
#                 bg='#d4edda',
#                 fg='#155724',
#                 anchor='w'
#             ).pack(anchor='w', padx=15, pady=1)
        
#         tk.Frame(info_panel, bg='#d4edda', height=5).pack()
        
#         # Selected count display
#         self.selection_label = tk.Label(
#             center_frame,
#             text="Selected: 50 samples (Recommended)",
#             font=('Arial', 11, 'bold'),
#             bg='#ecf0f1',
#             fg='#27ae60'
#         )
#         self.selection_label.pack(pady=(15, 0))
        
#         # Bottom buttons
#         bottom_frame = tk.Frame(self, bg='#34495e', height=80)
#         bottom_frame.pack(fill='x', side='bottom')
#         bottom_frame.pack_propagate(False)
        
#         button_container = tk.Frame(bottom_frame, bg='#34495e')
#         button_container.place(relx=0.5, rely=0.5, anchor='center')
        
#         tk.Button(
#             button_container,
#             text="⬅ BACK",
#             command=self.go_back,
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
#             text="START RECORDING →",
#             command=self.proceed_to_recording,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=18,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
    
#     def show(self):
#         """Reset selection when showing."""
#         super().show()
#         self.count_var.set(50)
#         self.selected_count = 50
#         self.custom_entry.delete(0, tk.END)
#         self.update_selection(50)
    
#     def update_selection(self, count):
#         """Update selection display."""
#         self.selected_count = count
        
#         labels = {
#             30: "Quick Training",
#             50: "Recommended ⭐",
#             70: "High Accuracy",
#             100: "Maximum"
#         }
        
#         label = labels.get(count, "Custom")
        
#         self.selection_label.config(
#             text=f"Selected: {count} samples ({label})"
#         )
    
#     def use_custom_count(self):
#         """Use custom sample count."""
#         try:
#             custom = int(self.custom_entry.get().strip())
            
#             if custom < 30:
#                 messagebox.showerror(
#                     "Invalid Count",
#                     "Minimum 30 samples required for reliable accuracy.\n\n"
#                     "With fewer samples, your gesture may not work properly."
#                 )
#                 return
            
#             if custom > 100:
#                 messagebox.showwarning(
#                     "High Sample Count",
#                     f"{custom} samples will take a long time to record.\n\n"
#                     "Recommended maximum is 100 samples.\n"
#                     f"Training time: ~{custom // 4} minutes"
#                 )
#                 # Allow but warn
            
#             self.selected_count = custom
#             self.count_var.set(0)  # Deselect radio buttons
#             self.selection_label.config(
#                 text=f"Selected: {custom} samples (Custom)"
#             )
            
#             print(f"[SampleCount] Custom count: {custom}")
            
#         except ValueError:
#             messagebox.showerror(
#                 "Invalid Input",
#                 "Please enter a valid number between 30 and 100."
#             )
#             self.custom_entry.focus()
    
#     def proceed_to_recording(self):
#         """Save selection and proceed to Step 2."""
        
#         if self.selected_count < 30:
#             messagebox.showerror(
#                 "Invalid Selection",
#                 "Please select at least 30 samples."
#             )
#             return
        
#         # Store sample count in app data
#         self.app_controller.custom_gesture_data['sample_count'] = self.selected_count
        
#         print(f"[SampleCount] Proceeding with {self.selected_count} samples")
        
#         # Show time estimate
#         time_est = self.selected_count / 4  # Rough estimate: 4 samples/minute
        
#         messagebox.showinfo(
#             "Ready to Record",
#             f"You'll record {self.selected_count} samples.\n\n"
#             f"Estimated time: {time_est:.0f}-{time_est*1.5:.0f} minutes\n\n"
#             f"Tips:\n"
#             f"• Vary hand angles slightly\n"
#             f"• Keep gesture shape consistent\n"
#             f"• System captures automatically\n\n"
#             f"Press OK to start!"
#         )
        
#         # Proceed to Step 2 (recording)
#         self.app_controller.show_custom_gesture_step2()
    
#     def go_back(self):
#         """Go back to Step 1."""
#         self.app_controller.show_custom_gesture_step1()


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
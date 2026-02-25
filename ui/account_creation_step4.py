# # ui/account_creation_step4.py
# # ============================================================
# # ACCOUNT CREATION - STEP 4: ACCOUNT CREATED
# # ============================================================
# # Confirmation and welcome screen
# # ============================================================

# import tkinter as tk
# from ui.base_screen import BaseScreen

# class AccountCreationStep4(BaseScreen):
#     """Step 4: Account created confirmation."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create confirmation UI."""
        
#         # Title bar
#         title_frame = tk.Frame(self, bg='#27ae60', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
        
#         tk.Label(
#             title_frame,
#             text="✓ ACCOUNT CREATED SUCCESSFULLY!",
#             font=('Arial', 20, 'bold'),
#             bg='#27ae60',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content
#         # Main content (leave space for bottom bar)
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=40, pady=(40, 20))
        
#         # Center content
#         center_frame = tk.Frame(main_container, bg='#ecf0f1')
#         center_frame.place(relx=0.5, rely=0.5, anchor='center')
        
#         # Success icon
#         tk.Label(
#             center_frame,
#             text="🎉",
#             font=('Arial', 80),
#             bg='#ecf0f1'
#         ).pack(pady=(0, 20))
        
#         # Welcome message
#         self.welcome_label = tk.Label(
#             center_frame,
#             text="Welcome!",
#             font=('Arial', 24, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         )
#         self.welcome_label.pack(pady=(0, 10))
        
#         tk.Label(
#             center_frame,
#             text="Your personalized communication system is ready!",
#             font=('Arial', 13),
#             bg='#ecf0f1',
#             fg='#34495e'
#         ).pack(pady=(0, 30))
        
#         # Summary panel
#         summary_frame = tk.Frame(center_frame, bg='white', relief='solid', bd=2)
#         summary_frame.pack(pady=(0, 30))
        
#         self.summary_labels = []
        
#         summary_items = [
#             ("Account Created", "✓", '#27ae60'),
#             ("Hand Calibration", "✓", '#27ae60'),
#             ("Gesture Practice", "✓", '#27ae60'),
#             ("9 Basic Gestures Ready", "✓", '#27ae60'),
#             ("Picture Communication Available", "✓", '#27ae60')
#         ]
        
#         for item, status, color in summary_items:
#             item_frame = tk.Frame(summary_frame, bg='white')
#             item_frame.pack(fill='x', padx=20, pady=5)
            
#             tk.Label(
#                 item_frame,
#                 text=status,
#                 font=('Arial', 14, 'bold'),
#                 bg='white',
#                 fg=color,
#                 width=3
#             ).pack(side='left')
            
#             label = tk.Label(
#                 item_frame,
#                 text=item,
#                 font=('Arial', 12),
#                 bg='white',
#                 fg='#2c3e50',
#                 anchor='w'
#             )
#             label.pack(side='left', fill='x', expand=True)
#             self.summary_labels.append(label)
        
#         # Action buttons
#         # FIXED BOTTOM BAR - ALWAYS FULLY VISIBLE
#         bottom_frame = tk.Frame(self, bg='#34495e', height=80)
#         bottom_frame.pack(fill='x', side='bottom')
#         bottom_frame.pack_propagate(False)
        
#         button_container = tk.Frame(bottom_frame, bg='#34495e')
#         button_container.place(relx=0.5, rely=0.5, anchor='center')
        
#         # Three action buttons
#         tk.Button(
#             button_container,
#             text="🤚 START COMMUNICATING",
#             command=self.start_communicating,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=24,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=8)
        
#         tk.Button(
#             button_container,
#             text="📚 LEARN GESTURES",
#             command=self.learn_gestures,
#             font=('Arial', 11, 'bold'),
#             bg='#3498db',
#             fg='white',
#             activebackground='#2980b9',
#             width=18,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=8)
        
#         tk.Button(
#             button_container,
#             text="⬅ MAIN MENU",
#             command=self.back_to_main,
#             font=('Arial', 11, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=15,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=8)
    
#     def show(self):
#         """Update display with account data when showing."""
#         super().show()
#         self.update_display()
#         # Only create account if not already created
#         if not self.app_controller.user_manager.current_user:
#             self.create_account()
    
#     def update_display(self):
#         """Update display with user's information."""
#         data = self.app_controller.account_creation_data
        
#         # Update welcome message
#         name = data.get('name', 'User')
#         self.welcome_label.config(text=f"Welcome, {name}!")
        
#         # Update calibration status
#         if data.get('calibration_complete', False):
#             calib_text = "Hand Calibration: Complete"
#         else:
#             calib_text = "Hand Calibration: Skipped"
        
#         # Update practice status
#         practiced = data.get('practiced_gestures', 0)
#         if data.get('practice_complete', False):
#             practice_text = f"Gesture Practice: {practiced}/3 completed"
#         else:
#             practice_text = "Gesture Practice: Skipped"
        
#         # Update summary (indices 1 and 2)
#         if len(self.summary_labels) > 1:
#             self.summary_labels[1].config(text=calib_text)
#         if len(self.summary_labels) > 2:
#             self.summary_labels[2].config(text=practice_text)
    
#     def create_account(self):
#         """Actually create the user account in storage."""
#         data = self.app_controller.account_creation_data
        
#         # Create user profile
#         user_data = {
#             'name': data.get('name'),
#             'dominant_hand': data.get('dominant_hand'),
#             'age_group': data.get('age_group'),
#             'calibration_complete': data.get('calibration_complete', False),
#             'calibration_samples': data.get('calibration_samples', []),
#             'practice_complete': data.get('practice_complete', False),
#             'practiced_gestures': data.get('practiced_gestures', 0)
#         }
        
#         username = data.get('username')
        
#         # Save to disk
#         success = self.app_controller.user_manager.create_user(username, user_data)
        
#         if success:
#             print(f"[AccountStep4] Account created: {username}")
#             # Load the user immediately
#             self.app_controller.user_manager.load_user(username)
#         else:
#             print(f"[AccountStep4] ERROR: Failed to create account")
    
    
#     def start_communicating(self):
#         """Start communication with new account."""
#         print("[AccountStep4] Starting communication")
#         self.app_controller.show_user_dashboard()
    
#     def learn_gestures(self):
#         """Show gesture gallery."""
#         print("[AccountStep4] Opening gesture gallery")
#         # Show picture gallery to learn gestures
#         self.app_controller.show_picture_gallery()
    
#     def back_to_main(self):
#         """Return to main menu."""
#         print("[AccountStep4] Returning to main menu")
#         self.app_controller.show_welcome()



# ui/account_creation_step4.py
import tkinter as tk
from ui.base_screen import BaseScreen
from ui.theme import *

class AccountCreationStep4(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=GREEN, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="✓  ACCOUNT CREATED SUCCESSFULLY!",
                 font=FONT_TITLE, bg=GREEN, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=40, pady=(40, 20))

        center = tk.Frame(main, bg=BG_MAIN)
        center.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(center, text="🎉", font=('Arial', 80), bg=BG_MAIN).pack(pady=(0, 20))

        self.welcome_label = tk.Label(center, text="Welcome!",
                                      font=('Arial', 24, 'bold'),
                                      bg=BG_MAIN, fg=TEXT_WHITE)
        self.welcome_label.pack(pady=(0, 10))

        tk.Label(center,
                 text="Your personalized communication system is ready!",
                 font=('Arial', 13), bg=BG_MAIN, fg=TEXT_SECONDARY).pack(pady=(0, 30))

        summary_frame = tk.Frame(center, bg=BG_CARD, relief='flat')
        summary_frame.pack(pady=(0, 30))

        self.summary_labels = []
        for item, status, color in [
            ("Account Created",               "✓", TEXT_GREEN),
            ("Hand Calibration",              "✓", TEXT_GREEN),
            ("Gesture Practice",              "✓", TEXT_GREEN),
            ("9 Basic Gestures Ready",        "✓", TEXT_GREEN),
            ("Picture Communication Available","✓", TEXT_GREEN),
        ]:
            row = tk.Frame(summary_frame, bg=BG_CARD)
            row.pack(fill='x', padx=20, pady=5)
            tk.Label(row, text=status, font=('Arial', 14, 'bold'),
                     bg=BG_CARD, fg=color, width=3).pack(side='left')
            lbl = tk.Label(row, text=item, font=('Arial', 12),
                           bg=BG_CARD, fg=TEXT_WHITE, anchor='w')
            lbl.pack(side='left', fill='x', expand=True)
            self.summary_labels.append(lbl)

        bottom = tk.Frame(self, bg=BOTTOM_BG, height=80)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("🤚  START COMMUNICATING", self.start_communicating, GREEN,    GREEN_HOVER),
            ("📚  LEARN GESTURES",      self.learn_gestures,      BLUE,     BLUE_HOVER),
            ("⬅  MAIN MENU",           self.back_to_main,        BG_HOVER, BORDER),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=22, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=8)
            b.bind('<Enter>', lambda e, btn=b, h=hv: btn.config(bg=h))
            b.bind('<Leave>', lambda e, btn=b, c=bg: btn.config(bg=c))


    def show(self):
        super().show()
        self.update_display()
        # Use a flag — not current_user check — to decide if account needs creating
        data = self.app_controller.account_creation_data
        if data and not data.get('account_created', False):
            self.create_account()

    def create_account(self):
        data = self.app_controller.account_creation_data
        if not data:
            return

        # Logout any previous user first
        self.app_controller.user_manager.logout()

        user_data = {
            'name':                data.get('name'),
            'dominant_hand':       data.get('dominant_hand'),
            'age_group':           data.get('age_group'),
            'calibration_complete': data.get('calibration_complete', False),
            'calibration_samples': data.get('calibration_samples', []),
            'practice_complete':   data.get('practice_complete', False),
            'practiced_gestures':  data.get('practiced_gestures', 0),
        }
        username = data.get('username')
        if not username:
            print("[AccountStep4] ERROR: No username in creation data")
            return

        success = self.app_controller.user_manager.create_user(username, user_data)
        if success:
            data['account_created'] = True  # Prevents double-creation
            self.app_controller.user_manager.load_user(username)
            self.app_controller.build_user_model_on_login(username)
            print(f"[AccountStep4] ✓ Account created and loaded: {username}")
        else:
            print(f"[AccountStep4] ERROR: Failed to create account")

    def update_display(self):
        data = self.app_controller.account_creation_data
        name = data.get('name', 'User')
        self.welcome_label.config(text=f"Welcome, {name}!")
        calib_text = "Hand Calibration: Complete" if data.get('calibration_complete') else "Hand Calibration: Skipped"
        practiced = data.get('practiced_gestures', 0)
        practice_text = f"Gesture Practice: {practiced}/3 completed" if data.get('practice_complete') else "Gesture Practice: Skipped"
        if len(self.summary_labels) > 1:
            self.summary_labels[1].config(text=calib_text)
        if len(self.summary_labels) > 2:
            self.summary_labels[2].config(text=practice_text)


    def start_communicating(self):
        self.app_controller.show_user_dashboard()

    def learn_gestures(self):
        self.app_controller.show_picture_gallery()

    def back_to_main(self):
        self.app_controller.show_welcome()
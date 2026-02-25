# # ui/account_creation_step1.py
# # ============================================================
# # ACCOUNT CREATION - STEP 1: BASIC INFORMATION
# # ============================================================
# # Collects: Name, Dominant Hand, Age Group
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox
# from ui.base_screen import BaseScreen

# class AccountCreationStep1(BaseScreen):
#     """Step 1: Collect basic user information."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
        
#         # Store form data
#         self.form_data = {}
        
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create form UI."""
        
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
        
#         tk.Label(
#             title_frame,
#             text="CREATE ACCOUNT - STEP 1 OF 4",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=40, pady=40)
        
#         # Center the form
#         form_frame = tk.Frame(main_container, bg='#ecf0f1')
#         form_frame.place(relx=0.5, rely=0.5, anchor='center')
        
#         # Instruction
#         tk.Label(
#             form_frame,
#             text="Let's set up your personal communication profile",
#             font=('Arial', 14),
#             bg='#ecf0f1',
#             fg='#34495e'
#         ).pack(pady=(0, 30))
        
#         # Name field
#         name_container = tk.Frame(form_frame, bg='#ecf0f1')
#         name_container.pack(pady=15, fill='x')
        
#         tk.Label(
#             name_container,
#             text="Your Name:",
#             font=('Arial', 12, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(anchor='w')
        
#         self.name_entry = tk.Entry(
#             name_container,
#             font=('Arial', 14),
#             width=30,
#             relief='solid',
#             bd=2
#         )
#         self.name_entry.pack(pady=(5, 0))
#         self.name_entry.focus()
        
#         # Dominant hand selection
#         hand_container = tk.Frame(form_frame, bg='#ecf0f1')
#         hand_container.pack(pady=15, fill='x')
        
#         tk.Label(
#             hand_container,
#             text="Which hand do you use most?",
#             font=('Arial', 12, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(anchor='w', pady=(0, 8))
        
#         self.hand_var = tk.StringVar(value='Right')
        
#         hand_options = tk.Frame(hand_container, bg='#ecf0f1')
#         hand_options.pack(anchor='w')
        
#         for hand in ['Left', 'Right', 'Both']:
#             tk.Radiobutton(
#                 hand_options,
#                 text=hand,
#                 variable=self.hand_var,
#                 value=hand,
#                 font=('Arial', 11),
#                 bg='#ecf0f1',
#                 activebackground='#ecf0f1',
#                 selectcolor='white'
#             ).pack(side='left', padx=15)
        
#         # Age group selection
#         age_container = tk.Frame(form_frame, bg='#ecf0f1')
#         age_container.pack(pady=15, fill='x')
        
#         tk.Label(
#             age_container,
#             text="Your age group (helps with detection):",
#             font=('Arial', 12, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(anchor='w', pady=(0, 8))
        
#         self.age_var = tk.StringVar(value='Adult')
        
#         age_options = tk.Frame(age_container, bg='#ecf0f1')
#         age_options.pack(anchor='w')
        
#         age_groups = [
#             ('Child (5-12)', 'Child'),
#             ('Teen (13-17)', 'Teen'),
#             ('Adult (18+)', 'Adult')
#         ]
        
#         for label, value in age_groups:
#             tk.Radiobutton(
#                 age_options,
#                 text=label,
#                 variable=self.age_var,
#                 value=value,
#                 font=('Arial', 11),
#                 bg='#ecf0f1',
#                 activebackground='#ecf0f1',
#                 selectcolor='white'
#             ).pack(anchor='w', pady=2)
        
#         # Bottom buttons
#         bottom_frame = tk.Frame(self, bg='#34495e', height=70)
#         bottom_frame.pack(fill='x', side='bottom')
#         bottom_frame.pack_propagate(False)
        
#         button_container = tk.Frame(bottom_frame, bg='#34495e')
#         button_container.place(relx=0.5, rely=0.5, anchor='center')
        
#         tk.Button(
#             button_container,
#             text="⬅ BACK TO MAIN MENU",
#             command=self.cancel_creation,
#             font=('Arial', 11, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=20,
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
#             width=20,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
    
#     def validate_and_continue(self):
#         """Validate form and proceed to next step."""
        
#         # Get form values
#         name = self.name_entry.get().strip()
#         hand = self.hand_var.get()
#         age_group = self.age_var.get()
        
#         # Validate name
#         if not name:
#             messagebox.showerror(
#                 "Validation Error",
#                 "Please enter your name."
#             )
#             self.name_entry.focus()
#             return
        
#         if len(name) < 2:
#             messagebox.showerror(
#                 "Validation Error",
#                 "Name must be at least 2 characters long."
#             )
#             self.name_entry.focus()
#             return
        
#         # Check if username already exists
#         username = name.lower().replace(' ', '_')
#         if self.app_controller.user_manager.user_exists(username):
#             messagebox.showerror(
#                 "Account Exists",
#                 f"An account with the name '{name}' already exists.\n"
#                 "Please choose a different name."
#             )
#             self.name_entry.focus()
#             return
        
#         # Store data for next steps
#         self.form_data = {
#             'name': name,
#             'username': username,
#             'dominant_hand': hand,
#             'age_group': age_group
#         }
        
#         print(f"[AccountStep1] Form validated: {self.form_data}")
        
#         # Pass data to app controller and proceed to step 2
#         self.app_controller.account_creation_data = self.form_data
#         self.app_controller.show_account_creation_step2()
    
#     def cancel_creation(self):
#         """Cancel account creation and return to main menu."""
#         result = messagebox.askyesno(
#             "Cancel Account Creation",
#             "Are you sure you want to cancel?\n"
#             "Your progress will not be saved.",
#             icon='warning'
#         )
        
#         if result:
#             print("[AccountStep1] Account creation cancelled")
#             self.app_controller.show_welcome()
    
#     def show(self):
#         """Reset form when showing."""
#         super().show()
#         self.name_entry.delete(0, tk.END)
#         self.hand_var.set('Right')
#         self.age_var.set('Adult')
#         self.name_entry.focus()


# ui/account_creation_step1.py
import tkinter as tk
from tkinter import messagebox
from ui.base_screen import BaseScreen
from ui.theme import *

class AccountCreationStep1(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.form_data = {}
        self.create_widgets()

    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="CREATE ACCOUNT — STEP 1 OF 4",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        # Main
        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=40, pady=40)

        form = tk.Frame(main, bg=BG_MAIN)
        form.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(form, text="Let's set up your personal communication profile",
                 font=FONT_SUBTITLE, bg=BG_MAIN, fg=TEXT_SECONDARY).pack(pady=(0, 30))

        # Name
        name_c = tk.Frame(form, bg=BG_MAIN)
        name_c.pack(pady=15, fill='x')
        tk.Label(name_c, text="Your Name:", font=('Arial', 12, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(anchor='w')
        self.name_entry = tk.Entry(name_c, font=('Arial', 14), width=30,
                                   relief='flat', bd=2,
                                   bg=BG_CARD, fg=TEXT_WHITE,
                                   insertbackground=TEXT_WHITE)
        self.name_entry.pack(pady=(5, 0), ipady=6)
        self.name_entry.focus()

        # Hand
        hand_c = tk.Frame(form, bg=BG_MAIN)
        hand_c.pack(pady=15, fill='x')
        tk.Label(hand_c, text="Which hand do you use most?",
                 font=('Arial', 12, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(anchor='w', pady=(0, 8))
        self.hand_var = tk.StringVar(value='Right')
        hand_opts = tk.Frame(hand_c, bg=BG_MAIN)
        hand_opts.pack(anchor='w')
        for hand in ['Left', 'Right', 'Both']:
            tk.Radiobutton(hand_opts, text=hand, variable=self.hand_var,
                           value=hand, font=FONT_BODY,
                           bg=BG_MAIN, fg=TEXT_WHITE,
                           activebackground=BG_MAIN,
                           activeforeground=TEXT_WHITE,
                           selectcolor=BG_CARD).pack(side='left', padx=15)

        # Age
        age_c = tk.Frame(form, bg=BG_MAIN)
        age_c.pack(pady=15, fill='x')
        tk.Label(age_c, text="Your age group (helps with detection):",
                 font=('Arial', 12, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(anchor='w', pady=(0, 8))
        self.age_var = tk.StringVar(value='Adult')
        for label, value in [('Child (5-12)', 'Child'),
                              ('Teen (13-17)', 'Teen'),
                              ('Adult (18+)', 'Adult')]:
            tk.Radiobutton(age_c, text=label, variable=self.age_var,
                           value=value, font=FONT_BODY,
                           bg=BG_MAIN, fg=TEXT_WHITE,
                           activebackground=BG_MAIN,
                           activeforeground=TEXT_WHITE,
                           selectcolor=BG_CARD).pack(anchor='w', pady=2)

        # Bottom
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=70)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("⬅  BACK TO MAIN MENU", self.cancel_creation, BG_HOVER, BORDER),
            ("CONTINUE →",            self.validate_and_continue, GREEN, GREEN_HOVER),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=20, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=10)
            b.bind('<Enter>', lambda e, btn=b, h=hv: btn.config(bg=h))
            b.bind('<Leave>', lambda e, btn=b, c=bg: btn.config(bg=c))

    def validate_and_continue(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Validation Error", "Please enter your name.")
            self.name_entry.focus(); return
        if len(name) < 2:
            messagebox.showerror("Validation Error", "Name must be at least 2 characters.")
            self.name_entry.focus(); return
        username = name.lower().replace(' ', '_')
        if self.app_controller.user_manager.user_exists(username):
            messagebox.showerror("Account Exists",
                f"An account named '{name}' already exists.")
            self.name_entry.focus(); return
        self.app_controller.account_creation_data = {
            'name': name, 'username': username,
            'dominant_hand': self.hand_var.get(),
            'age_group': self.age_var.get()
        }
        self.app_controller.show_account_creation_step2()

    def cancel_creation(self):
        if messagebox.askyesno("Cancel", "Cancel account creation?\nProgress will not be saved.", icon='warning'):
            self.app_controller.show_welcome()

    def show(self):
        super().show()
        self.name_entry.delete(0, tk.END)
        self.hand_var.set('Right')
        self.age_var.set('Adult')
        self.name_entry.focus()
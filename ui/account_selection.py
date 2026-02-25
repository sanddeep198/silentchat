# # ui/account_selection.py
# # ============================================================
# # ACCOUNT SELECTION SCREEN - FIXED & COMPLETE
# # ============================================================
# # Features:
# # - Proper bottom navigation (always visible)
# # - Edit/Delete options for each account
# # - Better layout without unnecessary scrolling
# # - Leads to User Dashboard when account selected
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox
# from datetime import datetime
# import os
# from ui.base_screen import BaseScreen

# class AccountSelectionScreen(BaseScreen):
#     """Account selection and management screen."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create account selection UI with fixed layout."""
        
#         # Title bar
#         title_frame = tk.Frame(self, bg='#2c3e50', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
        
#         tk.Label(
#             title_frame,
#             text="SELECT YOUR ACCOUNT",
#             font=('Arial', 20, 'bold'),
#             bg='#2c3e50',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content area (FIXED HEIGHT - no unnecessary scrolling)
#         self.main_container = tk.Frame(self, bg='#ecf0f1')
#         self.main_container.pack(fill='both', expand=True, padx=40, pady=30)
        
#         # Container for accounts list (will show/hide based on content)
#         self.accounts_container = tk.Frame(self.main_container, bg='#ecf0f1')
        
#         # Instructions
#         tk.Label(
#             self.accounts_container,
#             text="Choose your account to continue with personalized settings",
#             font=('Arial', 12),
#             bg='#ecf0f1',
#             fg='#34495e'
#         ).pack(pady=(0, 20))
        
#         # Accounts list frame (NO SCROLL unless really needed)
#         self.accounts_frame = tk.Frame(self.accounts_container, bg='#ecf0f1')
#         self.accounts_frame.pack(fill='both', expand=True)
        
#         # No accounts message frame
#         self.no_accounts_frame = tk.Frame(self.main_container, bg='#ecf0f1')
        
#         tk.Label(
#             self.no_accounts_frame,
#             text="📭",
#             font=('Arial', 60),
#             bg='#ecf0f1'
#         ).pack(pady=(50, 20))
        
#         tk.Label(
#             self.no_accounts_frame,
#             text="No Accounts Found",
#             font=('Arial', 18, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         ).pack(pady=(0, 10))
        
#         tk.Label(
#             self.no_accounts_frame,
#             text="You haven't created any accounts yet.\n\n"
#                  "Create an account to:\n"
#                  "• Save custom gestures\n"
#                  "• Remember your preferences\n"
#                  "• Track your communication history\n\n"
#                  "Or use Guest Mode for immediate communication",
#             font=('Arial', 11),
#             bg='#ecf0f1',
#             fg='#7f8c8d',
#             justify='center'
#         ).pack(pady=(0, 30))
        
#         # FIXED BOTTOM BAR - ALWAYS VISIBLE
#         bottom_frame = tk.Frame(self, bg='#34495e', height=70)
#         bottom_frame.pack(fill='x', side='bottom')
#         bottom_frame.pack_propagate(False)
        
#         button_container = tk.Frame(bottom_frame, bg='#34495e')
#         button_container.place(relx=0.5, rely=0.5, anchor='center')
        
#         tk.Button(
#             button_container,
#             text="➕ CREATE NEW ACCOUNT",
#             command=self.create_new_account,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=22,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
        
#         tk.Button(
#             button_container,
#             text="⬅ BACK TO MAIN MENU",
#             command=self.back_to_main,
#             font=('Arial', 11, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=22,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(side='left', padx=10)
    
#     def show(self):
#         """Load and display accounts when showing."""
#         super().show()
#         self.load_accounts()
    
#     def load_accounts(self):
#         """Load and display all user accounts."""
        
#         # Clear existing account cards
#         for widget in self.accounts_frame.winfo_children():
#             widget.destroy()
        
#         # Get all users
#         users = self.app_controller.user_manager.get_all_users()
        
#         if not users:
#             # Show no accounts message
#             self.accounts_container.pack_forget()
#             self.no_accounts_frame.pack(fill='both', expand=True)
#             print("[AccountSelection] No accounts found")
#         else:
#             # Show accounts list
#             self.no_accounts_frame.pack_forget()
#             self.accounts_container.pack(fill='both', expand=True)
            
#             print(f"[AccountSelection] Found {len(users)} accounts")
            
#             for username in users:
#                 self.create_account_card(username)
    
#     def create_account_card(self, username):
#         """
#         Create a card for one account with Edit/Delete options.
        
#         Parameters:
#         -----------
#         username : str
#             Username to display
#         """
        
#         # Get user summary
#         summary = self.app_controller.user_manager.get_user_summary(username)
#         if not summary:
#             return
        
#         # Card container - FIXED SIZE, NO EXPANSION
#         card = tk.Frame(
#             self.accounts_frame,
#             bg='white',
#             relief='raised',
#             bd=3
#         )
#         card.pack(fill='x', pady=8, padx=10)
        
#         # Main clickable area
#         clickable_area = tk.Frame(card, bg='white', cursor='hand2')
#         clickable_area.pack(side='left', fill='both', expand=True, padx=20, pady=15)
        
#         # Top row - Name and hand
#         top_row = tk.Frame(clickable_area, bg='white')
#         top_row.pack(fill='x')
        
#         # Name
#         name_label = tk.Label(
#             top_row,
#             text=summary['name'],
#             font=('Arial', 16, 'bold'),
#             bg='white',
#             fg='#2c3e50',
#             cursor='hand2'
#         )
#         name_label.pack(side='left')
        
#         # Hand icon
#         hand_icons = {'Left': '🤚', 'Right': '👋', 'Both': '👐'}
#         hand_icon = hand_icons.get(summary['dominant_hand'], '👋')
        
#         tk.Label(
#             top_row,
#             text=f"{hand_icon} {summary['dominant_hand']} Hand",
#             font=('Arial', 11),
#             bg='white',
#             fg='#7f8c8d',
#             cursor='hand2'
#         ).pack(side='left', padx=(15, 0))
        
#         # Statistics row
#         stats_row = tk.Frame(clickable_area, bg='white')
#         stats_row.pack(fill='x', pady=(8, 0))
        
#         # Stats
#         stats = [
#             f"Age: {summary['age_group']}",
#             f"Sessions: {summary['total_sessions']}",
#             f"Messages: {summary['total_messages']}",
#             f"Custom Gestures: {summary['custom_gestures_count']}"
#         ]
        
#         tk.Label(
#             stats_row,
#             text=" | ".join(stats),
#             font=('Arial', 9),
#             bg='white',
#             fg='#95a5a6',
#             cursor='hand2'
#         ).pack(side='left')
        
#         # Last login
#         try:
#             last_login_dt = datetime.fromisoformat(summary['last_login'])
#             if last_login_dt.date() == datetime.now().date():
#                 last_login_str = "Today"
#             else:
#                 last_login_str = last_login_dt.strftime("%b %d, %Y")
#         except:
#             last_login_str = "Never"
        
#         tk.Label(
#             stats_row,
#             text=f"Last login: {last_login_str}",
#             font=('Arial', 9),
#             bg='white',
#             fg='#95a5a6',
#             cursor='hand2'
#         ).pack(side='right')
        
#         # Right side - Action buttons (Edit/Delete)
#         actions_frame = tk.Frame(card, bg='white')
#         actions_frame.pack(side='right', padx=15, pady=15)
        
#         # # Edit button
#         # tk.Button(
#         #     actions_frame,
#         #     text="EDIT",
#         #     command=lambda: self.edit_account(username, summary['name']),
#         #     font=('Arial', 9, 'bold'),
#         #     bg='#3498db',
#         #     fg='white',
#         #     activebackground='#2980b9',
#         #     width=12,
#         #     height=1,
#         #     cursor='hand2',
#         #     relief='flat'
#         # ).pack(pady=3)
        
#         # Delete button
#         tk.Button(
#             actions_frame,
#             text=" DELETE",
#             command=lambda: self.delete_account(username, summary['name']),
#             font=('Arial', 9, 'bold'),
#             bg='#e74c3c',
#             fg='white',
#             activebackground='#c0392b',
#             width=12,
#             height=1,
#             cursor='hand2',
#             relief='flat'
#         ).pack(pady=3)
        
#         # Click to select account
#         def select_account(event=None):
#             self.select_account(username, summary['name'])
        
#         clickable_area.bind('<Button-1>', select_account)
#         for widget in clickable_area.winfo_children():
#             widget.bind('<Button-1>', select_account)
#             for child in widget.winfo_children():
#                 child.bind('<Button-1>', select_account)
        
#         # Hover effects
#         def on_enter(event):
#             clickable_area.config(bg='#e8f8f5')
#             top_row.config(bg='#e8f8f5')
#             stats_row.config(bg='#e8f8f5')
#             name_label.config(bg='#e8f8f5', fg='#16a085')
            
#             for widget in top_row.winfo_children():
#                 widget.config(bg='#e8f8f5')
#             for widget in stats_row.winfo_children():
#                 widget.config(bg='#e8f8f5')
        
#         def on_leave(event):
#             clickable_area.config(bg='white')
#             top_row.config(bg='white')
#             stats_row.config(bg='white')
#             name_label.config(bg='white', fg='#2c3e50')
            
#             for widget in top_row.winfo_children():
#                 widget.config(bg='white')
#             for widget in stats_row.winfo_children():
#                 widget.config(bg='white')
        
#         clickable_area.bind('<Enter>', on_enter)
#         clickable_area.bind('<Leave>', on_leave)
    
#     def select_account(self, username, display_name):
#         """Select and load account."""
#         print(f"[AccountSelection] Selected: {username}")
        
#         user_data = self.app_controller.user_manager.load_user(username)
        
#         if user_data:
#             print(f"[AccountSelection] Loaded user: {display_name}")
            
#             # BUILD HAND-ADAPTIVE MODEL
#             self.app_controller.build_user_model_on_login(username)
            
#             messagebox.showinfo(
#                 "Account Loaded",
#                 f"Welcome back, {display_name}!"
#             )
            
#             # Navigate to User Dashboard
#             self.app_controller.show_user_dashboard()
        
#         else:
#             messagebox.showerror(
#                 "Error",
#                 "Failed to load account.\nPlease try again."
#             )
    

#     def edit_account(self, username, display_name):
#         """
#         Edit account settings (placeholder).
        
#         Parameters:
#         -----------
#         username : str
#             Username
#         display_name : str
#             Display name
#         """
        
#         print(f"[AccountSelection] Edit account: {username}")
        
#         # For now, show a simple dialog
#         # TODO: Create proper edit screen
#         messagebox.showinfo(
#             "Edit Account",
#             f"Edit account: {display_name}\n\n"
#             "Account editing screen coming in next phase.\n\n"
#             "You can:\n"
#             "• Change name\n"
#             "• Update hand preference\n"
#             "• Recalibrate hand detection\n"
#             "• Manage custom gestures"
#         )
    
#     def delete_account(self, username, display_name):
#         """
#         Delete an account with confirmation.
        
#         Parameters:
#         -----------
#         username : str
#             Username
#         display_name : str
#             Display name
#         """
        
#         print(f"[AccountSelection] Delete request: {username}")
        
#         # Confirmation dialog
#         result = messagebox.askyesno(
#             "Delete Account",
#             f"Delete account: {display_name}?\n\n"
#             "This will permanently delete:\n"
#             "• All custom gestures\n"
#             "• Message history\n"
#             "• Personal settings\n"
#             "• Calibration data\n\n"
#             "This action CANNOT be undone!",
#             icon='warning'
#         )
        
#         if result:
#             # Second confirmation for safety
#             confirm = messagebox.askyesno(
#                 "Final Confirmation",
#                 f"Are you ABSOLUTELY SURE you want to delete {display_name}?\n\n"
#                 "Type the account name to confirm deletion.",
#                 icon='warning'
#             )
#             if confirm:
#                 filepath = os.path.join(
#                     self.app_controller.user_manager.users_dir,
#                     f"{username}.json"
#                 )
#                 try:
#                     import shutil
#                     # Delete JSON
#                     if os.path.exists(filepath):
#                         os.remove(filepath)
                    
#                     # Delete model file
#                     model_path = f'models/gesture_models/{username}_hand_adaptive_model.pkl'
#                     if os.path.exists(model_path):
#                         os.remove(model_path)
                    
#                     # Delete user pictures folder
#                     pictures_path = f'data/images/user_pictures/{username}'
#                     if os.path.exists(pictures_path):
#                         shutil.rmtree(pictures_path)
                    
#                     print(f"[AccountSelection] Deleted: {username}")
#                     messagebox.showinfo(
#                         "Account Deleted",
#                         f"Account '{display_name}' has been deleted successfully."
#                     )
#                     self.load_accounts()
#                 except Exception as e:
#                     print(f"[AccountSelection] Delete error: {e}")
#                     messagebox.showerror("Error", f"Failed to delete account:\n{str(e)}")
            
           
#     def create_new_account(self):
#         """Start account creation."""
#         self.app_controller.show_account_creation_step1()
    
#     def back_to_main(self):
#         """Return to main menu."""
#         self.app_controller.show_welcome()


# ui/account_selection.py
import tkinter as tk
from tkinter import messagebox
from datetime import datetime, date
import os
from ui.base_screen import BaseScreen
from ui.theme import *

class AccountSelectionScreen(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.create_widgets()

    def create_widgets(self):
        # ── Title ──
        title_frame = tk.Frame(self, bg=BG_PANEL, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="SELECT YOUR ACCOUNT",
                 font=FONT_TITLE, bg=BG_PANEL, fg=TEXT_WHITE).pack(pady=18)

        # ── Bottom bar — packed BEFORE body so it never gets pushed off ──
        bottom_frame = tk.Frame(self, bg=BOTTOM_BG, height=70)
        bottom_frame.pack(fill='x', side='bottom')
        bottom_frame.pack_propagate(False)
        btn_c = tk.Frame(bottom_frame, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')
        for text, cmd, bg, hv in [
            ("➕  CREATE NEW ACCOUNT", self.create_new_account, GREEN,    GREEN_HOVER),
            ("⬅  BACK TO MAIN MENU",  self.back_to_main,       BG_HOVER, BORDER),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=22, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=10)
            b.bind('<Enter>', lambda e, btn=b, h=hv: btn.config(bg=h))
            b.bind('<Leave>', lambda e, btn=b, c=bg: btn.config(bg=c))

        # ── Body ──
        body = tk.Frame(self, bg=BG_MAIN)
        body.pack(fill='both', expand=True)

        # No-accounts state
        self.no_accounts_frame = tk.Frame(body, bg=BG_MAIN)
        tk.Label(self.no_accounts_frame, text="📭",
                 font=('Arial', 60), bg=BG_MAIN).pack(pady=(60, 20))
        tk.Label(self.no_accounts_frame, text="No Accounts Found",
                 font=('Arial', 18, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(pady=(0, 10))
        tk.Label(self.no_accounts_frame,
                 text="You haven't created any accounts yet.\n\n"
                      "Create an account to save custom gestures,\n"
                      "preferences and communication history.\n\n"
                      "Or use Guest Mode for immediate communication.",
                 font=FONT_BODY, bg=BG_MAIN,
                 fg=TEXT_SECONDARY, justify='center').pack(pady=(0, 30))

        # Accounts state — full-width scrollable
        self.accounts_outer = tk.Frame(body, bg=BG_MAIN)

        tk.Label(self.accounts_outer,
                 text="Choose your account to continue",
                 font=FONT_SUBTITLE, bg=BG_MAIN,
                 fg=TEXT_SECONDARY).pack(pady=(12, 8), padx=30, anchor='w')

        # Canvas + scrollbar inside a frame that fills everything
        scroll_host = tk.Frame(self.accounts_outer, bg=BG_MAIN)
        scroll_host.pack(fill='both', expand=True)
        scroll_host.grid_rowconfigure(0, weight=1)
        scroll_host.grid_columnconfigure(0, weight=1)

        self._canvas = tk.Canvas(scroll_host, bg=BG_MAIN, highlightthickness=0)
        sb = tk.Scrollbar(scroll_host, orient='vertical',
                          command=self._canvas.yview)
        self._canvas.configure(yscrollcommand=sb.set)
        self._canvas.grid(row=0, column=0, sticky='nsew')
        sb.grid(row=0, column=1, sticky='ns')

        self.accounts_frame = tk.Frame(self._canvas, bg=BG_MAIN)
        self._win_id = self._canvas.create_window(
            (0, 0), window=self.accounts_frame, anchor='nw')

        # Keep card width = canvas width always
        self._canvas.bind('<Configure>', self._on_canvas_resize)
        self.accounts_frame.bind(
            '<Configure>',
            lambda e: self._canvas.configure(
                scrollregion=self._canvas.bbox('all')))

        # Scroll only when hovering this canvas
        self._canvas.bind('<Enter>', self._bind_scroll)
        self._canvas.bind('<Leave>', self._unbind_scroll)

    def _on_canvas_resize(self, event):
        self._canvas.itemconfig(self._win_id, width=event.width)

    def _bind_scroll(self, event):
        self._canvas.bind_all('<MouseWheel>',
            lambda e: self._canvas.yview_scroll(
                int(-1*(e.delta/120)), 'units'))

    def _unbind_scroll(self, event):
        self._canvas.unbind_all('<MouseWheel>')

    # ── Data ──────────────────────────────────────────────

    def show(self):
        super().show()
        self.load_accounts()

    def hide(self):
        self._unbind_scroll(None)
        super().hide()
    def load_accounts(self):
        for w in self.accounts_frame.winfo_children():
            w.destroy()

        users = self.app_controller.user_manager.get_all_users()

        if not users:
            self.accounts_outer.pack_forget()
            self.no_accounts_frame.pack(fill='both', expand=True)
            return

        self.no_accounts_frame.pack_forget()
        self.accounts_outer.pack(fill='both', expand=True)

        # Sort by file modification time — most recently created/used first
        import os
        users_dir = self.app_controller.user_manager.users_dir

        def get_mtime(username):
            try:
                return os.path.getmtime(
                    os.path.join(users_dir, f"{username}.json"))
            except:
                return 0

        sorted_users = sorted(users, key=get_mtime, reverse=True)

        for username in sorted_users:
            self.create_account_card(username)

        self._canvas.yview_moveto(0)

        def _check_scroll(event=None):
            self.accounts_frame.update_idletasks()
            content_h = self.accounts_frame.winfo_reqheight()
            canvas_h  = self._canvas.winfo_height()
            if content_h > canvas_h:
                self._canvas.bind('<Enter>', self._bind_scroll)
                self._canvas.bind('<Leave>', self._unbind_scroll)
            else:
                self._canvas.unbind('<Enter>')
                self._canvas.unbind('<Leave>')
                self._unbind_scroll(None)
                self._canvas.configure(
                    scrollregion=(0, 0, 0, content_h))

        self._canvas.after(100, _check_scroll)
   
    

    # ── Card ──────────────────────────────────────────────

    def create_account_card(self, username):
        summary = self.app_controller.user_manager.get_user_summary(username)
        if not summary:
            return

        # Outer card — fills full width
        card = tk.Frame(self.accounts_frame, bg=BG_CARD)
        card.pack(fill='x', padx=20, pady=5)

        # Left — clickable info block
        click_area = tk.Frame(card, bg=BG_CARD, cursor='hand2')
        click_area.pack(side='left', fill='both', expand=True,
                        padx=(20, 0), pady=14)

        # Name + hand row
        top_row = tk.Frame(click_area, bg=BG_CARD)
        top_row.pack(fill='x')

        name_lbl = tk.Label(top_row, text=summary['name'],
                            font=('Arial', 16, 'bold'),
                            bg=BG_CARD, fg=TEXT_WHITE, cursor='hand2')
        name_lbl.pack(side='left')

        hand_icons = {'Left': '🤚', 'Right': '👋', 'Both': '👐'}
        tk.Label(top_row,
                 text=f"  {hand_icons.get(summary['dominant_hand'],'👋')}  "
                      f"{summary['dominant_hand']} Hand",
                 font=FONT_SMALL, bg=BG_CARD,
                 fg=TEXT_SECONDARY, cursor='hand2').pack(side='left', padx=10)

        # Stats row
        stats_row = tk.Frame(click_area, bg=BG_CARD)
        stats_row.pack(fill='x', pady=(6, 0))

        try:
            dt = datetime.fromisoformat(summary['last_login'])
            login_str = ("Today" if dt.date() == date.today()
                         else dt.strftime("%b %d, %Y"))
        except:
            login_str = "Never"

        tk.Label(stats_row,
                 text=(f"Age: {summary['age_group']}   |   "
                       f"Sessions: {summary['total_sessions']}   |   "
                       f"Messages: {summary['total_messages']}   |   "
                       f"Custom Gestures: {summary['custom_gestures_count']}   |   "
                       f"Last login: {login_str}"),
                 font=FONT_SMALL, bg=BG_CARD,
                 fg=TEXT_MUTED, cursor='hand2').pack(side='left')

        # Right — delete button
        right_area = tk.Frame(card, bg=BG_CARD)
        right_area.pack(side='right', padx=20, pady=14)

        del_btn = tk.Button(right_area, text="🗑  DELETE",
                            command=lambda u=username, n=summary['name']:
                                self.delete_account(u, n),
                            font=FONT_SMALL, bg=RED, fg=TEXT_WHITE,
                            activebackground=RED_HOVER,
                            width=12, cursor='hand2', relief='flat')
        del_btn.pack()

        # Hover effect on card (not delete button)
        hover_widgets = ([card, click_area, top_row, stats_row, name_lbl] +
                         list(top_row.winfo_children()) +
                         list(stats_row.winfo_children()))

        def on_enter(e):
            for w in hover_widgets:
                try: w.config(bg=BG_HOVER)
                except: pass
            name_lbl.config(fg=BLUE_HOVER)

        def on_leave(e):
            for w in hover_widgets:
                try: w.config(bg=BG_CARD)
                except: pass
            name_lbl.config(fg=TEXT_WHITE)

        click_target = [click_area] + list(click_area.winfo_children())
        for w in click_target:
            w.bind('<Button-1>',
                   lambda e, u=username, n=summary['name']:
                       self.select_account(u, n))
            w.bind('<Enter>', on_enter)
            w.bind('<Leave>', on_leave)

    # ── Actions ───────────────────────────────────────────

    def select_account(self, username, display_name):
        user_data = self.app_controller.user_manager.load_user(username)
        if user_data:
            self.app_controller.build_user_model_on_login(username)
            messagebox.showinfo("Account Loaded",
                                f"Welcome back, {display_name}!")
            self.app_controller.show_user_dashboard()
        else:
            messagebox.showerror("Error", "Failed to load account.")

    def delete_account(self, username, display_name):
        if not messagebox.askyesno(
                "Delete Account",
                f"Delete '{display_name}'?\n\n"
                "This permanently deletes all gestures, "
                "history and settings.",
                icon='warning'):
            return
        if not messagebox.askyesno(
                "Final Confirmation",
                f"Absolutely sure? This cannot be undone.",
                icon='warning'):
            return
        try:
            import shutil
            for path in [
                os.path.join(self.app_controller.user_manager.users_dir,
                             f"{username}.json"),
                f'models/gesture_models/{username}_hand_adaptive_model.pkl',
            ]:
                if os.path.exists(path):
                    os.remove(path)
            pic_dir = f'data/images/user_pictures/{username}'
            if os.path.exists(pic_dir):
                shutil.rmtree(pic_dir)
            messagebox.showinfo("Deleted",
                                f"Account '{display_name}' deleted.")
            self.load_accounts()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def create_new_account(self):
        self.app_controller.show_account_creation_step1()

    def back_to_main(self):
        self.app_controller.show_welcome()
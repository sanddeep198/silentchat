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
# ui/base_screen.py
import tkinter as tk
from ui.theme import (BG_MAIN, BG_PANEL, TEXT_WHITE, TEXT_SECONDARY,
                      BLUE, BLUE_HOVER, RED, FONT_BTN)

class BaseScreen(tk.Frame):
    def __init__(self, parent, app_controller):
        super().__init__(parent, bg=BG_MAIN)
        self.app_controller = app_controller
        self.parent = parent
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def show(self):
        self.pack(fill='both', expand=True)

    def hide(self):
        self.pack_forget()

    def cleanup(self):
        pass

    def create_title(self, parent, text, row=0):
        title = tk.Label(parent, text=text,
                         font=('Arial', 24, 'bold'),
                         bg=BG_PANEL, fg=TEXT_WHITE, pady=20)
        title.grid(row=row, column=0, sticky='ew')
        return title

    def create_button(self, parent, text, command, **kwargs):
        defaults = {
            'font': FONT_BTN,
            'width': 30, 'height': 2,
            'bg': BLUE, 'fg': TEXT_WHITE,
            'activebackground': BLUE_HOVER,
            'activeforeground': TEXT_WHITE,
            'cursor': 'hand2', 'relief': 'flat', 'bd': 0
        }
        opts = {**defaults, **kwargs}
        return tk.Button(parent, text=text, command=command, **opts)

    def create_emergency_button(self, parent):
        return tk.Button(
            parent, text="⚠ EMERGENCY ⚠",
            command=self.app_controller.show_emergency,
            font=('Arial', 14, 'bold'),
            bg=RED, fg=TEXT_WHITE,
            activebackground='#b91c1c',
            width=40, height=2, cursor='hand2', relief='flat'
        )
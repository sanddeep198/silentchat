# # ui/emergency_screen.py

# import tkinter as tk
# from tkinter import ttk
# from utils.emergency_manager import EmergencyManager

# class EmergencyScreen(tk.Frame):
#     def __init__(self, parent, app_controller):
#         super().__init__(parent)
#         self.app_controller = app_controller
#         self.manager = EmergencyManager()

#         self.flash_state = False
#         self.cancel_hold_time = 0
#         self.hold_active = False

#         self.configure(bg="red")

#         # ===== MAIN CONTAINER =====
#         self.container = tk.Frame(self, bg="red")
#         self.container.pack(expand=True)

#         # ===== MAIN ALERT TEXT =====
#         self.label = tk.Label(
#             self.container,
#             text="🚨 EMERGENCY 🚨",
#             font=("Arial", 42, "bold"),
#             fg="white",
#             bg="red"
#         )
#         self.label.pack(pady=(40, 10))

#         self.sub_label = tk.Label(
#             self.container,
#             text="ASSISTANCE REQUIRED IMMEDIATELY",
#             font=("Arial", 26, "bold"),
#             fg="white",
#             bg="red"
#         )
#         self.sub_label.pack(pady=(0, 30))

#         # ===== TIMER =====
#         self.timer_label = tk.Label(
#             self.container,
#             text="00:00",
#             font=("Arial", 28, "bold"),
#             fg="white",
#             bg="red"
#         )
#         self.timer_label.pack(pady=20)

#         # ===== HOLD INFO =====
#         self.hold_label = tk.Label(
#             self.container,
#             text="HOLD BUTTON FOR 3 SECONDS TO CANCEL",
#             font=("Arial", 18, "bold"),
#             fg="yellow",
#             bg="red"
#         )
#         self.hold_label.pack(pady=(30, 10))

#         # ===== CANCEL BUTTON =====
#         self.cancel_btn = tk.Button(
#             self.container,
#             text="HOLD TO CANCEL",
#             font=("Arial", 24, "bold"),
#             bg="black",
#             fg="white",
#             activebackground="gray20",
#             width=20,
#             height=2
#         )
#         self.cancel_btn.pack(pady=10)

#         self.cancel_btn.bind("<ButtonPress-1>", self.start_cancel_hold)
#         self.cancel_btn.bind("<ButtonRelease-1>", self.stop_cancel_hold)

#         # ===== PROGRESS BAR =====
#         self.progress = ttk.Progressbar(
#             self.container,
#             length=400,
#             mode="determinate",
#             maximum=3000
#         )
#         self.progress.pack(pady=15)

#     # ===== REQUIRED BY SCREEN MANAGER =====
#     def show(self):
#         self.pack(fill="both", expand=True)

#     def hide(self):
#         self.pack_forget()

#     def cleanup(self):
#         if hasattr(self, '_flash_id'):
#             self.after_cancel(self._flash_id)
#         self.manager.stop()

#     # ===== EMERGENCY FLOW =====
#     def on_show(self):
#         self.manager.start()
#         self.flash()
#         self.update_timer()
#         self.progress["value"] = 0


    
#     def flash(self):
#         if not self.manager.active:
#             return
        
#         self.flash_state = not self.flash_state
#         color = "red" if self.flash_state else "white"
#         text_color = "white" if color == "red" else "black"
        
#         self.configure(bg=color)
#         self.container.configure(bg=color)
        
#         for widget in [self.label, self.sub_label, 
#                     self.timer_label, self.hold_label]:
#             widget.configure(bg=color, fg=text_color)
        
#         self._flash_id = self.after(500, self.flash)

#     def update_timer(self):
#         if not self.manager.active:
#             return
#         self.timer_label.config(text=self.manager.get_duration())
#         self.after(1000, self.update_timer)

#     # ===== HOLD TO CANCEL LOGIC =====
#     def start_cancel_hold(self, event):
#         self.cancel_hold_time = 0
#         self.hold_active = True
#         self.progress["value"] = 0
#         self.check_cancel_hold()

#     def check_cancel_hold(self):
#         if not self.hold_active:
#             return

#         self.cancel_hold_time += 100
#         self.progress["value"] = self.cancel_hold_time

#         if self.cancel_hold_time >= 3000:
#             self.cancel_emergency()
#             return

#         self.after(100, self.check_cancel_hold)

#     def stop_cancel_hold(self, event):
#         self.hold_active = False
#         self.progress["value"] = 0

#     def cancel_emergency(self):
#         self.manager.stop()
#         self.app_controller.return_from_emergency()



# ui/emergency_screen.py
import tkinter as tk
from tkinter import ttk
from utils.emergency_manager import EmergencyManager

class EmergencyScreen(tk.Frame):
    def __init__(self, parent, app_controller):
        super().__init__(parent)
        self.app_controller = app_controller
        self.manager = EmergencyManager()
        self.flash_state = False
        self.cancel_hold_time = 0
        self.hold_active = False
        self._flash_id = None
        self.configure(bg='#da3633')

        self.container = tk.Frame(self, bg='#da3633')
        self.container.pack(expand=True)

        self.label = tk.Label(self.container, text="🚨  EMERGENCY  🚨",
                              font=("Arial", 42, "bold"),
                              fg="white", bg='#da3633')
        self.label.pack(pady=(40, 10))

        self.sub_label = tk.Label(self.container,
                                  text="ASSISTANCE REQUIRED IMMEDIATELY",
                                  font=("Arial", 26, "bold"),
                                  fg="white", bg='#da3633')
        self.sub_label.pack(pady=(0, 30))

        self.timer_label = tk.Label(self.container, text="00:00",
                                    font=("Arial", 28, "bold"),
                                    fg="white", bg='#da3633')
        self.timer_label.pack(pady=20)

        self.hold_label = tk.Label(self.container,
                                   text="HOLD BUTTON FOR 3 SECONDS TO CANCEL",
                                   font=("Arial", 18, "bold"),
                                   fg="yellow", bg='#da3633')
        self.hold_label.pack(pady=(30, 10))

        self.cancel_btn = tk.Button(self.container, text="HOLD TO CANCEL",
                                    font=("Arial", 24, "bold"),
                                    bg="black", fg="white",
                                    activebackground="gray20",
                                    width=20, height=2)
        self.cancel_btn.pack(pady=10)
        self.cancel_btn.bind("<ButtonPress-1>",   self.start_cancel_hold)
        self.cancel_btn.bind("<ButtonRelease-1>", self.stop_cancel_hold)

        self.progress = ttk.Progressbar(self.container, length=400,
                                        mode="determinate", maximum=3000)
        self.progress.pack(pady=15)

    def show(self):
        self.pack(fill="both", expand=True)

    def hide(self):
        self.pack_forget()

    def cleanup(self):
        if self._flash_id:
            self.after_cancel(self._flash_id)
        self.manager.stop()

    def on_show(self):
        self.manager.start()
        self.flash()
        self.update_timer()
        self.progress["value"] = 0

    def flash(self):
        if not self.manager.active:
            return
        self.flash_state = not self.flash_state
        color = '#da3633' if self.flash_state else 'white'
        text_color = 'white' if color == '#da3633' else 'black'
        self.configure(bg=color)
        self.container.configure(bg=color)
        for w in [self.label, self.sub_label, self.timer_label, self.hold_label]:
            w.configure(bg=color, fg=text_color)
        self._flash_id = self.after(500, self.flash)

    def update_timer(self):
        if not self.manager.active:
            return
        self.timer_label.config(text=self.manager.get_duration())
        self.after(1000, self.update_timer)

    def start_cancel_hold(self, event):
        self.cancel_hold_time = 0
        self.hold_active = True
        self.progress["value"] = 0
        self.check_cancel_hold()

    def check_cancel_hold(self):
        if not self.hold_active:
            return
        self.cancel_hold_time += 100
        self.progress["value"] = self.cancel_hold_time
        if self.cancel_hold_time >= 3000:
            self.cancel_emergency()
            return
        self.after(100, self.check_cancel_hold)

    def stop_cancel_hold(self, event):
        self.hold_active = False
        self.progress["value"] = 0

    def cancel_emergency(self):
        self.manager.stop()
        self.app_controller.return_from_emergency()
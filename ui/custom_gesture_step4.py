# # ui/custom_gesture_step4.py
# # ============================================================
# # CUSTOM GESTURE TRAINING - STEP 4: SAVE & PICTURE GENERATION
# # ============================================================
# # FIXED: Bottom bar fully visible, all buttons accessible
# # ============================================================

# import tkinter as tk
# from tkinter import messagebox
# from datetime import datetime
# import os
# from ui.base_screen import BaseScreen

# class CustomGestureStep4(BaseScreen):
#     """Step 4: Save gesture, generate picture, update account."""
    
#     def __init__(self, parent, app_controller):
#         super().__init__(parent, app_controller)
#         self.picture_path = None
#         self.create_widgets()
    
#     def create_widgets(self):
#         """Create confirmation interface with proper layout."""
#         # Title bar
#         title_frame = tk.Frame(self, bg='#27ae60', height=70)
#         title_frame.pack(fill='x', side='top')
#         title_frame.pack_propagate(False)
#         tk.Label(
#             title_frame,
#             text="✓ CUSTOM GESTURE SAVED!",
#             font=('Arial', 20, 'bold'),
#             bg='#27ae60',
#             fg='white'
#         ).pack(pady=18)
        
#         # Main content (with proper spacing for bottom bar)
#         main_container = tk.Frame(self, bg='#ecf0f1')
#         main_container.pack(fill='both', expand=True, padx=40, 
#                            pady=(30, 10))  # FIXED: Less bottom padding
        
#         # Scrollable content frame
#         from tkinter import ttk
        
#         canvas = tk.Canvas(main_container, bg='#ecf0f1',
#                           highlightthickness=0)
#         scrollbar = ttk.Scrollbar(main_container, orient='vertical',
#                                  command=canvas.yview)
#         scrollable_frame = tk.Frame(canvas, bg='#ecf0f1')
        
#         scrollable_frame.bind(
#             "<Configure>",
#             lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
#         )
        
#         canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
#         canvas.configure(yscrollcommand=scrollbar.set)
#         canvas.pack(side='left', fill='both', expand=True)
#         scrollbar.pack(side='right', fill='y')
        
#         # Mousewheel support
#         def _on_mousewheel(event):
#             canvas.yview_scroll(int(-1*(event.delta/120)), "units")
#         canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
#         # Success icon
#         tk.Label(
#             scrollable_frame,
#             text="✓",
#             font=('Arial', 60),
#             bg='#ecf0f1',
#             fg='#27ae60'
#         ).pack(pady=(0, 15))
        
#         # Gesture name
#         self.gesture_name_label = tk.Label(
#             scrollable_frame,
#             text="GESTURE_NAME",
#             font=('Arial', 22, 'bold'),
#             bg='#ecf0f1',
#             fg='#2c3e50'
#         )
#         self.gesture_name_label.pack(pady=(0, 8))
        
#         tk.Label(
#             scrollable_frame,
#             text="Your custom gesture has been saved successfully!",
#             font=('Arial', 12),
#             bg='#ecf0f1',
#             fg='#34495e'
#         ).pack(pady=(0, 20))
        
#         # Summary panel
#         summary_frame = tk.Frame(scrollable_frame, bg='white', 
#                                 relief='solid', bd=2)
#         summary_frame.pack(pady=(0, 25), fill='x', padx=20)
        
#         self.summary_info_frame = tk.Frame(summary_frame, bg='white')
#         self.summary_info_frame.pack(padx=20, pady=15, fill='x')
        
#         # Action buttons frame
#         button_frame = tk.Frame(scrollable_frame, bg='#ecf0f1')
#         button_frame.pack(fill='x', padx=20, pady=(0, 20))
        
#         tk.Button(
#             button_frame,
#             text=" TEST IN COMMUNICATION",
#             command=self.test_in_communication,
#             font=('Arial', 11, 'bold'),
#             bg='#27ae60',
#             fg='white',
#             activebackground='#229954',
#             width=30,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(pady=5, fill='x')
        
#         tk.Button(
#             button_frame,
#             text=" VIEW IN PICTURE GALLERY",
#             command=self.view_in_gallery,
#             font=('Arial', 11, 'bold'),
#             bg='#9b59b6',
#             fg='white',
#             activebackground='#8e44ad',
#             width=30,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(pady=5, fill='x')
        
#         tk.Button(
#             button_frame,
#             text=" TRAIN ANOTHER GESTURE",
#             command=self.train_another,
#             font=('Arial', 11, 'bold'),
#             bg='#3498db',
#             fg='white',
#             activebackground='#2980b9',
#             width=30,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(pady=5, fill='x')
        
#         tk.Button(
#             button_frame,
#             text="⬅ BACK TO DASHBOARD",
#             command=self.back_to_dashboard,
#             font=('Arial', 11, 'bold'),
#             bg='#95a5a6',
#             fg='white',
#             activebackground='#7f8c8d',
#             width=30,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(pady=5, fill='x')
        
#         # FIXED BOTTOM BAR - Always fully visible
#         bottom_frame = tk.Frame(self, bg='#34495e', height=90)
#         bottom_frame.pack(fill='x', side='bottom')
#         bottom_frame.pack_propagate(False)
        
#         button_container = tk.Frame(bottom_frame, bg='#34495e')
#         button_container.place(relx=0.5, rely=0.5, anchor='center')
        
#         tk.Button(
#             button_container,
#             text="⚠ EMERGENCY ⚠",
#             command=self.app_controller.show_emergency,
#             font=('Arial', 12, 'bold'),
#             bg='#e74c3c',
#             fg='white',
#             activebackground='#c0392b',
#             width=20,
#             height=2,
#             cursor='hand2',
#             relief='flat'
#         ).pack(pady=10)
    
        
#     def show(self):
#         """Save gesture when showing."""
#         super().show()
#         # Only save if not already saved
#         data = self.app_controller.custom_gesture_data
#         if data and not data.get('already_saved', False):
#             self.save_custom_gesture()
#             self.app_controller.custom_gesture_data['already_saved'] = True
#         self.update_display()
    
#     def save_custom_gesture(self):
#         """Save gesture with automatic picture generation."""
#         data = self.app_controller.custom_gesture_data
#         user_data = self.app_controller.user_manager.current_user_data
#         username = self.app_controller.user_manager.current_user
        
#         if not data or not user_data or not username:
#             print("[CustomGesture] ERROR: Missing data")
#             return
        
#         print("\n[CustomGesture] SAVING CUSTOM GESTURE")
#         print("="*70)
        
#         # Create gesture object
#         gesture = {
#             'name': data.get('name'),
#             'message': data.get('message'),
#             'samples': data.get('samples', []),
#             'sample_count': len(data.get('samples', [])),
#             'test_results': data.get('test_results', []),
#             'average_accuracy': data.get('average_accuracy', 0),
#             'trained_for_hand': data.get('trained_for_hand', 'Right'),
#             'created_at': datetime.now().isoformat(),
#             'picture_generated': False,
#             'picture_path': None,
#         }
        
#         # # Generate picture AUTOMATICALLY
#         # print(f"[CustomGesture] Generating picture for {gesture['name']}...")
#         # try:
#         #     from utils.gesture_picture_generator import     GesturePictureGenerator
#         #     generator = GesturePictureGenerator()
#         #     picture_path = generator.generate_gesture_picture(
#         #         gesture_name=gesture['name'],
#         #         message=gesture['message'],
#         #         size=(330, 430),
#         #         username=username
#         #     )
#         #     if picture_path:
#         #         gesture['picture_generated'] = True
#         #         gesture['picture_path'] = picture_path
#         #         self.picture_path = picture_path
#         #         print(f"[CustomGesture] ✓ Picture generated")
#         # except Exception as e:
#         #     print(f"[CustomGesture] ERROR generating picture: {e}")

        
#         # Use already-captured real photo, only generate if missing
#         existing_path = data.get('picture_path')
#         if existing_path and os.path.exists(existing_path):
#             gesture['picture_generated'] = True
#             gesture['picture_path'] = existing_path
#             self.picture_path = existing_path
#             print(f"[CustomGesture] ✓ Using real hand photo")
#         else:
#             # Fallback to generated picture only if no real photo
#             try:
#                 from utils.gesture_picture_generator import GesturePictureGenerator
#                 generator = GesturePictureGenerator()
#                 picture_path = generator.generate_gesture_picture(
#                     gesture_name=gesture['name'],
#                     message=gesture['message'],
#                     size=(330, 430),
#                     username=username
#                 )
#                 if picture_path:
#                     gesture['picture_generated'] = True
#                     gesture['picture_path'] = picture_path
#                     self.picture_path = picture_path
#                     print(f"[CustomGesture] ✓ Generated fallback picture")
#             except Exception as e:
#                 print(f"[CustomGesture] ERROR generating picture: {e}")
        
#         # Add to user profile
#         custom_gestures = user_data.get('custom_gestures', [])
#         custom_gestures.append(gesture)
        
#         # Update user
#         success = self.app_controller.user_manager.update_current_user({
#             'custom_gestures': custom_gestures
#         })
        
#         if success:
#             print(f"[CustomGesture] ✓ Gesture saved")
#             # Rebuild user model so new gesture is immediately usable
#             username = self.app_controller.user_manager.current_user
#             self.app_controller.build_user_model_on_login(username)
#             print("="*70 + "\n")
#         else:
#             messagebox.showerror("Error", "Could not save gesture")
        
#     def update_display(self):
#         """Update summary display with gesture information."""
#         data = self.app_controller.custom_gesture_data
#         user_data = self.app_controller.user_manager.current_user_data
        
#         if not data or not user_data:
#             return
        
#         # Update gesture name
#         name = data.get('name', 'GESTURE')
#         self.gesture_name_label.config(text=name)
        
#         # Clear previous summary
#         for widget in self.summary_info_frame.winfo_children():
#             widget.destroy()
        
#         # Build summary info
#         summary_items = [
#             ("Gesture Name:", name, '#2c3e50'),
#             ("Message:", data.get('message', ''), '#2c3e50'),
#             ("Samples Recorded:", str(len(data.get('samples', []))),
# '#3498db'),
#             ("Average Accuracy:", f"{data.get('average_accuracy', 0):.1f}%",
# '#27ae60'),
#             ("Trained for Hand:", data.get('trained_for_hand', 'Right'),
# '#e67e22'),
#             ("Picture Generated:", "✓ Yes" if self.picture_path else "✗ No",
# '#27ae60' if self.picture_path else '#e74c3c'),
#             ("Status:", "✓ Ready to use", '#27ae60'),
#         ]
        
#         for label, value, color in summary_items:
#             item_frame = tk.Frame(self.summary_info_frame, bg='white')
#             item_frame.pack(fill='x', pady=3)
            
#             tk.Label(
#                 item_frame,
#                 text=label,
#                 font=('Arial', 10, 'bold'),
#                 bg='white',
#                 fg='#2c3e50',
#                 width=18,
#                 anchor='w'
#             ).pack(side='left')
            
#             tk.Label(
#                 item_frame,
#                 text=value,
#                 font=('Arial', 10),
#                 bg='white',
#                 fg=color,
#                 anchor='w'
#             ).pack(side='left', fill='x', expand=True)
        
#         # Show total gestures
#         custom_count = len(user_data.get('custom_gestures', []))
#         total_text = f"\nYou now have 9 basic + {custom_count} custom gestures!"
        
#         tk.Label(
#             self.summary_info_frame,
#             text=total_text,
#             font=('Arial', 11, 'bold'),
#             bg='white',
#             fg='#27ae60'
#         ).pack(pady=(15, 0))
    
#     def test_in_communication(self):
#         """Test gesture in communication mode."""
#         print("[CustomGesture] Testing in communication...")
#         gesture_name = self.app_controller.custom_gesture_data.get('name')
#         messagebox.showinfo(
#             "Custom Gesture Ready",
#             f"Your custom gesture '{gesture_name}' is saved!\n\n"
#             f"It's now available in User Communication Mode.\n\n"
#             f"You can use it alongside your other gestures."
#         )
#         self.app_controller.show_user_dashboard()
    
#     def view_in_gallery(self):
#         """View gesture in picture gallery."""
#         print("[CustomGesture] Opening picture gallery...")
#         self.app_controller.show_picture_gallery()
    
#     def train_another(self):
#         """Train another custom gesture."""
#         print("[CustomGesture] Starting new gesture training...")
#         self.app_controller.custom_gesture_data = {}
#         self.app_controller.show_custom_gesture_step1()
    
#     def back_to_dashboard(self):
#         """Return to dashboard."""
#         print("[CustomGesture] Returning to dashboard...")
#         self.app_controller.show_user_dashboard()
    
#     def hide(self):
#         """Unbind mousewheel when hiding."""
#         try:
#             self.unbind_all("<MouseWheel>")
#         except:
#             pass
#         super().hide()


# ui/custom_gesture_step4.py
import tkinter as tk
from tkinter import messagebox
import os
from ui.base_screen import BaseScreen
from ui.theme import *

class CustomGestureStep4(BaseScreen):
    def __init__(self, parent, app_controller):
        super().__init__(parent, app_controller)
        self.picture_path = None
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self, bg=GREEN, height=70)
        title_frame.pack(fill='x', side='top')
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="✓  GESTURE SAVED SUCCESSFULLY!",
                 font=FONT_TITLE, bg=GREEN, fg=TEXT_WHITE).pack(pady=18)

        main = tk.Frame(self, bg=BG_MAIN)
        main.pack(fill='both', expand=True, padx=40, pady=30)

        center = tk.Frame(main, bg=BG_MAIN)
        center.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(center, text="🎉", font=('Arial', 70), bg=BG_MAIN).pack(pady=(0, 15))

        self.gesture_saved_label = tk.Label(center, text="Gesture Saved!",
                                            font=('Arial', 22, 'bold'),
                                            bg=BG_MAIN, fg=TEXT_WHITE)
        self.gesture_saved_label.pack(pady=(0, 8))

        self.message_label = tk.Label(center, text="",
                                      font=('Arial', 13),
                                      bg=BG_MAIN, fg=TEXT_SECONDARY)
        self.message_label.pack(pady=(0, 25))

        self.summary_frame = tk.Frame(center, bg=BG_CARD)
        self.summary_frame.pack(pady=(0, 25))

        # Bottom
        bottom = tk.Frame(self, bg=BOTTOM_BG, height=80)
        bottom.pack(fill='x', side='bottom')
        bottom.pack_propagate(False)
        btn_c = tk.Frame(bottom, bg=BOTTOM_BG)
        btn_c.place(relx=0.5, rely=0.5, anchor='center')

        for text, cmd, bg, hv in [
            ("➕  TRAIN ANOTHER", self.train_another,     GREEN,    GREEN_HOVER),
            ("🤚  COMMUNICATE",   self.start_communicating, BLUE,   BLUE_HOVER),
            ("⬅  DASHBOARD",     self.back_to_dashboard,  BG_HOVER, BORDER),
        ]:
            b = tk.Button(btn_c, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=TEXT_WHITE,
                          activebackground=hv, width=18, height=2,
                          cursor='hand2', relief='flat')
            b.pack(side='left', padx=8)
            b.bind('<Enter>', lambda e, btn=b, h=hv: btn.config(bg=h))
            b.bind('<Leave>', lambda e, btn=b, c=bg: btn.config(bg=c))

    def show(self):
        super().show()
        data = self.app_controller.custom_gesture_data
        if data and not data.get('already_saved', False):
            self.save_custom_gesture()

    def hide(self):
        try:
            self.unbind_all("<MouseWheel>")
        except:
            pass
        super().hide()

    def save_custom_gesture(self):
        data = self.app_controller.custom_gesture_data
        if not data:
            return
        username = self.app_controller.user_manager.current_user
        gesture = {
            'name':             data.get('name', 'UNKNOWN'),
            'message':          data.get('message', ''),
            'samples':          data.get('samples', []),
            'sample_count':     len(data.get('samples', [])),
            'trained_for_hand': data.get('trained_for_hand', 'Right'),
        }

        # Use real photo if captured, else generate
        existing_path = data.get('picture_path')
        if existing_path and os.path.exists(existing_path):
            gesture['picture_generated'] = True
            gesture['picture_path'] = existing_path
            self.picture_path = existing_path
        else:
            try:
                from utils.gesture_picture_generator import GesturePictureGenerator
                gen = GesturePictureGenerator()
                path = gen.generate_gesture_picture(
                    gesture_name=gesture['name'],
                    message=gesture['message'],
                    size=(330, 430), username=username)
                if path:
                    gesture['picture_generated'] = True
                    gesture['picture_path'] = path
                    self.picture_path = path
            except Exception as e:
                print(f"[CustomGesture] Picture generation error: {e}")

        success = self.app_controller.user_manager.add_custom_gesture(gesture)

        if success:
            data['already_saved'] = True
            self.app_controller.build_user_model_on_login(username)
            self.gesture_saved_label.config(text=f"'{gesture['name']}' is ready!")
            self.message_label.config(text=f"Speaks: \"{gesture['message']}\"")
            for w in self.summary_frame.winfo_children():
                w.destroy()
            for label, value in [
                ("Samples",  str(gesture['sample_count'])),
                ("Hand",     gesture['trained_for_hand']),
                ("Photo",    "✓ Captured" if existing_path else "✓ Generated"),
                ("Status",   "✓ Ready to use"),
            ]:
                row = tk.Frame(self.summary_frame, bg=BG_CARD)
                row.pack(fill='x', padx=20, pady=4)
                tk.Label(row, text=f"{label}:", font=('Arial', 10, 'bold'),
                         bg=BG_CARD, fg=TEXT_SECONDARY,
                         width=12, anchor='w').pack(side='left')
                tk.Label(row, text=value, font=('Arial', 10),
                         bg=BG_CARD, fg=TEXT_GREEN).pack(side='left')
        else:
            messagebox.showerror("Error", "Failed to save gesture.")

    def train_another(self):
        self.app_controller.custom_gesture_data = {}
        self.app_controller.show_custom_gesture_step1()

    def start_communicating(self):
        self.app_controller.show_user_communication()

    def back_to_dashboard(self):
        self.app_controller.show_user_dashboard()
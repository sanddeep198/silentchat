# main.py
# ============================================================
# SILENTCHAT - MAIN APPLICATION
# ============================================================
# Main application controller
# Manages all screens and core systems
# ============================================================
# main.py
# ============================================================
# SILENTCHAT - MAIN APPLICATION
# ============================================================

import sys
import os

# Fix paths for both .py and .exe modes
if getattr(sys, 'frozen', False):
    # Running as .exe — PyInstaller 6.x uses _internal folder
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(BASE_DIR)

# ── Now all other imports ──
import tkinter as tk
from tkinter import messagebox
import joblib
# ... rest of your existing imports stay exactly as they are

import tkinter as tk
from tkinter import messagebox
import joblib
import sys

from utils.camera import CameraHandler
from utils.hand_detector import HandDetector
from utils.audio import AudioManager

from ui.welcome_screen import WelcomeScreen
from ui.how_to_use_screen import HowToUseScreen

from ui.guest_communication import GuestCommunicationScreen
from ui.picture_gallery import PictureGalleryScreen
from utils.picture_manager import PictureManager

from utils.user_manager import UserManager
from ui.account_creation_step1 import AccountCreationStep1
from ui.account_creation_step2 import AccountCreationStep2
from ui.account_creation_step3 import AccountCreationStep3
from ui.account_creation_step4 import AccountCreationStep4
from ui.account_selection import AccountSelectionScreen
from ui.user_dashboard import UserDashboardScreen

from ui.custom_gesture_step1 import CustomGestureStep1
from ui.custom_gesture_step2 import CustomGestureStep2
from ui.custom_gesture_step3 import CustomGestureStep3
from ui.custom_gesture_step4 import CustomGestureStep4

from ui.custom_gesture_sample_count import CustomGestureSampleCount

from ui.user_communication import UserCommunicationScreen

from utils.hand_adaptive_model_builder import HandAdaptiveModelBuilder

from ui.emergency_screen import EmergencyScreen
from ui.text_to_speech_screen import TextToSpeechScreen



class MainApplication:
    """
    Main application controller.
    Manages navigation between screens and core systems.
    """
    
    def __init__(self, root):
        """Initialize application."""
        self.root = root
        self.root.title("SilentChat - Hand Gesture Communication")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # Make window resizable
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.custom_gesture_data = {}  # Store data across custom gesture training steps
        
        print("=" * 70)
        print("SILENTCHAT APPLICATION STARTING")
        print("=" * 70)
        
        # Initialize core systems
        self.initialize_systems()
        
        # Create container for screens
        self.container = tk.Frame(self.root)
        self.container.grid(row=0, column=0, sticky='nsew')
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        # Initialize screens
        self.screens = {}
        self.current_screen = None
        self.current_screen_name = None
        self.account_creation_data = {}  # Store data across account creation steps
        self.previous_screen_name = None
        self.user_model_data = None
        self.create_screens()
        
        # Show welcome screen
        self.show_welcome()
        
        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        print("✓ Application initialized")
        print("=" * 70)

    
    
    def initialize_systems(self):
        """Initialize camera, detector, model, audio."""
        print("\n[1/6] Initializing camera...")
        self.camera = CameraHandler(flip_horizontal=True)
        self.camera_available = self.camera.start_camera()
        
        if self.camera_available:
            print("  ✓ Camera ready")
        else:
            print("  ✗ Camera not available")
            self.show_error("Camera not found. Check connections.")
        
        print("\n[2/5] Initializing hand detector...")
        self.detector = HandDetector(
        min_detection_confidence=0.7,
        max_num_hands=2
        )
        print("  ✓ Hand detector ready")
        
        print("\n[3/6] Loading trained model...")
        try:
            model_data = joblib.load('models/gesture_models/basic_model.pkl')
            self.model = model_data['model']
            self.gestures = model_data['gestures']
            self.model_accuracy = model_data['accuracy']
            print(f"  ✓ Model loaded (Accuracy: {self.model_accuracy * 100:.1f}%)")
        except Exception as e:
            print(f"  ✗ Model loading failed: {e}")
            self.show_error("Model not found. Please train model first.")
            self.model = None
            self.gestures = []
        
        print("\n[4/6] Initializing audio system...")
        self.audio = AudioManager()
        print("  ✓ Audio ready")

        print("\n[5/6] Initializing picture manager...")
        self.picture_manager = PictureManager()
        self.picture_manager.preload_all()
        print("  ✓ Picture manager ready")

        print("\n[6/6] Initializing user manager...")
        self.user_manager = UserManager()
        print("  ✓ User manager ready")
    
    
    def create_screens(self):
        """Create all application screens."""
        print("\nCreating screens...")
        
        # Welcome screen
        self.screens['welcome'] = WelcomeScreen(self.container, self)
        print("  ✓ Welcome screen")
        
        # Settings screen
        self.screens['how_to_use'] = HowToUseScreen(self.container, self)
        print("  ✓ How To Use screen")
        
        # Guest communication screen
        self.screens['guest_communication'] = GuestCommunicationScreen(self.container, self)
        print("  ✓ Guest communication screen")

        # Picture gallery screen
        self.screens['picture_gallery'] = PictureGalleryScreen(self.container, self)
        print("  ✓ Picture gallery screen")
        
        # More screens will be added in Days 11-15

        # Account creation - All 4 steps
        self.screens['account_step1'] = AccountCreationStep1(self.container, self)
        print("  ✓ Account creation step 1 screen")

        # Custom gesture training - Sample count selection
        self.screens['custom_gesture_sample_count'] = CustomGestureSampleCount(self.container, self)
        print(" ✓ Custom gesture sample count screen")
        
        self.screens['account_step2'] = AccountCreationStep2(self.container, self)
        print("  ✓ Account creation step 2 screen")
        
        self.screens['account_step3'] = AccountCreationStep3(self.container, self)
        print("  ✓ Account creation step 3 screen")
        
        self.screens['account_step4'] = AccountCreationStep4(self.container, self)
        print("  ✓ Account creation step 4 screen")

        # Account selection screen
        self.screens['account_selection'] = AccountSelectionScreen(self.container, self)
        print("  ✓ Account selection screen")

        # User dashboard
        self.screens['user_dashboard'] = UserDashboardScreen(self.container, self)
        print("  ✓ User dashboard screen")

        # Custom gesture training - All 4 steps
        self.screens['custom_gesture_step1'] = CustomGestureStep1(self.container, self)
        print("  ✓ Custom gesture step 1 screen")
        
        self.screens['custom_gesture_step2'] = CustomGestureStep2(self.container, self)
        print("  ✓ Custom gesture step 2 screen")
        
        self.screens['custom_gesture_step3'] = CustomGestureStep3(self.container, self)
        print("  ✓ Custom gesture step 3 screen")
        
        self.screens['custom_gesture_step4'] = CustomGestureStep4(self.container, self)
        print("  ✓ Custom gesture step 4 screen")

       # User communication screen
        self.screens['user_communication'] = UserCommunicationScreen(self.container, self)
        print(" ✓ User communication screen")

        self.emergency_screen = EmergencyScreen(self.container, self)
        self.screens["emergency"] = self.emergency_screen
        print(" ✓ Emergency screen")

        self.screens['text_to_speech'] = TextToSpeechScreen(self.container, self)
        print(" ✓ Text-to-Speech screen")



    def show_screen(self, screen_name):
        """
        Show a specific screen.
        
        Parameters:
        -----------
        screen_name : str
            Name of screen to show
        """
        # Hide current screen
        if self.current_screen:
            self.current_screen.hide()
            self.current_screen.cleanup()
        
        # Show new screen
        if screen_name in self.screens:
            self.current_screen = self.screens[screen_name]
            self.current_screen_name = screen_name
            self.current_screen.show()
            print(f"[Navigation] Showing: {screen_name}")
        else:
            print(f"[Navigation] ERROR: Screen '{screen_name}' not found")
    
    
    def show_welcome(self):
        """Show welcome screen."""
        self.show_screen('welcome')
    
    
    
    def show_settings(self):
        """Show how to use screen."""
        self.show_screen('how_to_use')
    
    
    def show_guest_communication(self):
        if not self.camera_available:
            self.show_error("Camera required for gesture recognition")
            return
        if not self.model:
            self.show_error("Model not loaded. Please train model first.")
            return

        # Logout any logged-in user — guest mode is anonymous
        if self.user_manager.current_user:
            print(f"[MainApp] Logging out {self.user_manager.current_user} for guest mode")
            self.user_manager.logout()
            self.user_model_data = None

        self.show_screen('guest_communication')
    

    def show_picture_gallery(self):
        """Show picture gallery screen."""
        self.show_screen('picture_gallery')
    def show_account_creation_step1(self):
        """Show account creation step 1."""
        # Clear any leftover gesture data from previous sessions
        self.custom_gesture_data = {}
        self.show_screen('account_step1')

    def show_custom_gesture_step1(self):
        """Show custom gesture training step 1."""
        if not self.user_manager.current_user:
            print("[MainApp] No user logged in")
            messagebox.showerror("Error", "Please login first")
            self.show_account_selection()
            return

        # Wipe previous gesture data so already_saved doesn't bleed between users
        self.custom_gesture_data = {}
        print(f"[MainApp] Starting fresh gesture training for {self.user_manager.current_user}")
        self.show_screen('custom_gesture_step1')
    
    def show_custom_gesture_sample_count(self):
        """Show custom gesture sample count selection."""
        self.show_screen('custom_gesture_sample_count')

    def show_account_creation_step2(self):
        """Show account creation step 2."""
        self.show_screen('account_step2')
    
    def show_account_creation_step3(self):
        """Show account creation step 3."""
        self.show_screen('account_step3')
    
    def show_account_creation_step4(self):
        """Show account creation step 4."""
        self.show_screen('account_step4')

    
    def show_account_selection(self):
        """Show account selection screen."""
        # Clear leftover state from previous user session
        self.custom_gesture_data = {}
        self.user_model_data = None
        self.show_screen('account_selection')

    def show_user_dashboard(self):
        """Show user dashboard."""
        # Verify user is logged in
        if not self.user_manager.current_user:
            print("[MainApp] No user logged in, redirecting to account selection")
            self.show_account_selection()
            return
        
        self.show_screen('user_dashboard')


    
    def show_custom_gesture_step2(self):
        """Show custom gesture training step 2."""
        self.show_screen('custom_gesture_step2')
    
    def show_custom_gesture_step3(self):
        """Show custom gesture training step 3."""
        self.show_screen('custom_gesture_step3')
    
    def show_custom_gesture_step4(self):
        """Show custom gesture training step 4."""
        self.show_screen('custom_gesture_step4')
    
    def show_user_communication(self):
        """Show user communication with custom gestures."""
        
        # Verify user is logged in
        if not self.user_manager.current_user:
            print("[MainApp] No user logged in")
            messagebox.showerror("Error", "Please login first")
            self.show_account_selection()
            return

        self.show_screen('user_communication')

    def show_emergency(self):
        self.previous_screen_name = self.current_screen_name
        self.show_screen("emergency")
        self.emergency_screen.on_show()
    
    def show_text_to_speech(self):
        self.show_screen('text_to_speech')



    def return_from_emergency(self):
        if self.previous_screen_name:
            self.show_screen(self.previous_screen_name)


    def build_user_model_on_login(self, username):
        print(f"\n[MainApp] Building hand-adaptive model for {username}...")
        user_data = self.user_manager.current_user_data
        if not user_data:
            print("[MainApp] ERROR: No user data available")
            return
        try:
            from utils.hand_adaptive_model_builder import HandAdaptiveModelBuilder
            builder = HandAdaptiveModelBuilder()
            model_data = builder.build_hand_adaptive_model(user_data, self.user_manager)

            # Store user model SEPARATELY — do NOT overwrite self.model
            # self.model stays as the basic model for guest/practice use
            self.user_model_data = model_data

            print(f"[MainApp] ✓ User model built: {model_data['gestures']}")
        except Exception as e:
            print(f"[MainApp] ERROR building model: {e}")
    

    
    
    def show_error(self, message):
        """Show error message."""
        messagebox.showerror("Error", message)
    
    
    def on_closing(self):
        """Handle application closing."""
        print("\n[Closing] Shutting down application...")
        
        # Cleanup current screen
        if self.current_screen:
            self.current_screen.cleanup()
        
        # Stop camera
        if self.camera:
            self.camera.stop_camera()
        
        # Close detector
        if self.detector:
            self.detector.close()
        
        # Cleanup audio
        if self.audio:
            self.audio.cleanup()
        
        print("✓ Cleanup complete")
        
        self.root.destroy()
    
    
    def run(self):
        """Start the application."""
        self.root.mainloop()


# ============================================================
# APPLICATION ENTRY POINT
# ============================================================
if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("STARTING SILENTCHAT")
    print("=" * 70 + "\n")
    
    # Create root window
    root = tk.Tk()
    
    # Create application
    app = MainApplication(root)
    
    # Run application
    app.run()
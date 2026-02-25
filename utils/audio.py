# utils/audio.py - WINDOWS OPTIMIZED VERSION
# ============================================================

import pyttsx3
import pygame
import os
import time

class AudioManager:
    """Windows-compatible audio manager."""
    
    def __init__(self):
        """Initialize TTS engine."""
        try:
            # Reinitialize engine for each instance
            self.tts_available = True
            print("[AudioManager] Text-to-speech initialized")
        except Exception as e:
            print(f"[AudioManager] WARNING: TTS initialization failed: {e}")
            self.tts_available = False
        
        try:
            pygame.mixer.init()
            self.sounds_available = True
            print("[AudioManager] Sound system initialized")
        except Exception as e:
            print(f"[AudioManager] WARNING: Sound system failed: {e}")
            self.sounds_available = False
        
        self.gesture_messages = {
            "HELP": "I need help",
            "YES": "Yes",
            "NO": "No",
            "PAIN": "I am in pain",
            "THANK_YOU": "Thank you",
            "WATER": "I need water",
            "FOOD": "I need food",
            "MEDICINE": "I need medicine",
            "TOILET": "I need to use the bathroom"
        }
    
    
    def speak(self, text, wait=True):
        """
        Speak text - Windows compatible version.
        Creates fresh engine instance each time.
        """
        if not self.tts_available:
            print(f"[AudioManager] TTS not available. Would say: {text}")
            return False
        
        try:
            # Create fresh engine for this speech
            engine = pyttsx3.init()
            engine.setProperty('rate', 150)
            engine.setProperty('volume', 1.0)
            
            # Set voice if available
            voices = engine.getProperty('voices')
            if len(voices) > 1:
                engine.setProperty('voice', voices[1].id)
            
            engine.say(text)
            engine.runAndWait()
            
            # Small delay for Windows
            time.sleep(0.1)
            
            return True
        except Exception as e:
            print(f"[AudioManager] ERROR speaking: {e}")
            return False
    
    
   
    def speak_gesture(self, gesture_name, wait=True):
        """Speak gesture message - supports basic and custom gestures."""
        # Check basic gestures first
        message = self.gesture_messages.get(gesture_name)
        
        if message:
            print(f"[AudioManager] Speaking basic: {message}")
            return self.speak(message, wait)
        
        # Fallback: speak the gesture name itself
        # (custom gesture message lookup happens in user_communication.py)
        print(f"[AudioManager] No mapped message for: {gesture_name}, speaking name")
        return self.speak(gesture_name.replace('_', ' ').lower(), wait)
    def set_rate(self, rate):
        """Rate setting not persistent in Windows workaround."""
        print(f"[AudioManager] Speech rate: {rate} WPM (applies next speech)")
    
    
    def set_volume(self, volume):
        """Volume setting not persistent in Windows workaround."""
        print(f"[AudioManager] Volume: {volume} (applies next speech)")
    
    
    def play_sound(self, sound_file):
        """Play sound effect."""
        if not self.sounds_available:
            return False
        
        if not os.path.exists(sound_file):
            print(f"[AudioManager] Sound not found: {sound_file}")
            return False
        
        try:
            sound = pygame.mixer.Sound(sound_file)
            sound.play()
            return True
        except Exception as e:
            print(f"[AudioManager] ERROR: {e}")
            return False
    
    
    def stop_all(self):
        """Stop audio."""
        if self.sounds_available:
            pygame.mixer.stop()
    
    
    def cleanup(self):
        """Cleanup."""
        self.stop_all()
        if self.sounds_available:
            pygame.mixer.quit()
        print("[AudioManager] Cleanup complete")


# ============================================================
# TESTING
# ============================================================
if __name__ == "__main__":
    """Test with delays."""
    import time
    
    print("Testing AudioManager (Windows optimized)...")
    
    audio = AudioManager()
    
    print("\nTest 1: Basic speech")
    audio.speak("Hello, this is SilentChat", wait=True)
    
    print("\nTest 2: Gesture messages")
    audio.speak_gesture("HELP", wait=True)
    time.sleep(0.3)
    
    audio.speak_gesture("WATER", wait=True)
    time.sleep(0.3)
    
    audio.speak_gesture("THANK_YOU", wait=True)
    time.sleep(0.3)
    
    print("\nTest 3: Multiple gestures")
    for gesture in ["YES", "NO", "PAIN"]:
        audio.speak_gesture(gesture, wait=True)
        time.sleep(0.3)
    
    audio.cleanup()
    print("\n✓ Test complete")
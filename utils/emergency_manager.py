# utils/emergency_manager.py

import pygame
import time

class EmergencyManager:
    def __init__(self):
        self.active = False
        self.start_time = None
        self.alarm_sound = None

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            self.alarm_sound = pygame.mixer.Sound("data/sounds/emergency_alarm.wav")
        except Exception as e:
            print(f"[EmergencyManager] WARNING: Could not load alarm sound: {e}")
   

    def start(self):
        if self.active:
            return
        self.active = True
        self.start_time = time.time()
        if self.alarm_sound:
            self.alarm_sound.play(loops=-1)
        else:
            print("[EmergencyManager] WARNING: No alarm sound available")


    def stop(self):
        if not self.active:
            return
        self.active = False
        self.alarm_sound.stop()

    def get_duration(self):
        if not self.active or not self.start_time:
            return "00:00"
        elapsed = int(time.time() - self.start_time)
        minutes = elapsed // 60
        seconds = elapsed % 60
        return f"{minutes:02d}:{seconds:02d}"

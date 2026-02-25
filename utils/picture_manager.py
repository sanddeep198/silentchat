# utils/picture_manager.py
# ============================================================
# PICTURE MANAGER - Image Asset Handling
# ============================================================

import os
from PIL import Image, ImageTk
import tkinter as tk

class PictureManager:
    """
    Manages picture assets for picture communication.
    Handles images of size 330x430 and resizes for display.
    """
    
    def __init__(self, images_dir="data/images/basic_gestures"):
        """Initialize picture manager."""
        self.images_dir = images_dir
        self.pictures_cache = {}  # Stores loaded PIL images
        self.photo_cache = {}     # Stores Tkinter PhotoImages
        
        # Picture-to-message mapping (matches audio messages)
        self.picture_messages = {
            "help": "I need help",
            "yes": "Yes",
            "no": "No",
            "pain": "I am in pain",
            "thank_you": "Thank you",
            "water": "I need water",
            "food": "I need food",
            "medicine": "I need medicine",
            "toilet": "I need to use the bathroom"
        }
        
        # Display names (for buttons)
        self.picture_labels = {
            "help": "HELP",
            "yes": "YES",
            "no": "NO",
            "pain": "PAIN",
            "thank_you": "THANK YOU",
            "water": "WATER",
            "food": "FOOD",
            "medicine": "MEDICINE",
            "toilet": "TOILET"
        }
        
        print(f"[PictureManager] Initialized with images dir: {images_dir}")
    
    def load_picture(self, picture_name):
        """
        Load a picture from disk (with caching).
        Supports your 330x430 images.
        """
        # Check cache first
        if picture_name in self.pictures_cache:
            return self.pictures_cache[picture_name]
        
        # Build filename
        filename = f"{picture_name}.png"
        filepath = os.path.join(self.images_dir, filename)
        
        # Load image
        if not os.path.exists(filepath):
            print(f"[PictureManager] WARNING: Image not found: {filepath}")
            return None
        
        try:
            img = Image.open(filepath)
            self.pictures_cache[picture_name] = img
            print(f"[PictureManager] Loaded: {filename} (size: {img.size})")
            return img
        except Exception as e:
            print(f"[PictureManager] ERROR loading {filename}: {e}")
            return None
    
    def get_picture_for_display(self, picture_name, size=(180, 234)):
        """
        Get a Tkinter-compatible PhotoImage for display.
        Default size maintains aspect ratio of 330x430 (scaled down).
        
        Parameters:
        -----------
        picture_name : str
            Name of picture
        size : tuple
            (width, height) for resizing
        """
        # Create cache key
        cache_key = f"{picture_name}_{size[0]}x{size[1]}"
        
        # Check cache
        if cache_key in self.photo_cache:
            return self.photo_cache[cache_key]
        
        # Load original image
        img = self.load_picture(picture_name)
        if img is None:
            return None
        
        # Resize maintaining aspect ratio
        img_resized = img.resize(size, Image.Resampling.LANCZOS)
        
        # Convert to PhotoImage
        photo = ImageTk.PhotoImage(img_resized)
        
        # Cache it
        self.photo_cache[cache_key] = photo
        
        return photo
    
    def get_message(self, picture_name):
        """Get the message text for a picture."""
        return self.picture_messages.get(picture_name)
    
    def get_label(self, picture_name):
        """Get display label for a picture."""
        return self.picture_labels.get(picture_name, picture_name.upper())
    
    def get_all_pictures(self):
        """Get list of all available picture names."""
        return list(self.picture_messages.keys())
    
    def get_quick_pictures(self):
        """Get list of most common pictures for quick access bar."""
        return ["help", "water", "food", "pain", "toilet"]
    
    def preload_all(self):
        """Preload all pictures into cache."""
        print("[PictureManager] Preloading all pictures...")
        success_count = 0
        for picture_name in self.get_all_pictures():
            if self.load_picture(picture_name):
                success_count += 1
        print(f"[PictureManager] Preloaded {success_count}/{len(self.get_all_pictures())} pictures")
        return success_count
    
    def clear_cache(self):
        """Clear all cached images."""
        self.pictures_cache.clear()
        self.photo_cache.clear()
        print("[PictureManager] Cache cleared")


# ============================================================
# TESTING
# ============================================================

if __name__ == "__main__":
    """Test picture manager with your actual images."""
    
    print("=" * 70)
    print("TESTING PICTURE MANAGER WITH YOUR IMAGES")
    print("=" * 70)
    
    # Create manager
    pm = PictureManager()
    
    # Test 1: Preload all
    print("\n[Test 1] Preloading all pictures...")
    pm.preload_all()
    
    # Test 2: Test display generation
    print("\n[Test 2] Testing PhotoImage generation...")
    try:
        root = tk.Tk()
        root.withdraw()
        
        for pic_name in ["help", "water", "food"]:
            photo = pm.get_picture_for_display(pic_name, size=(180, 234))
            if photo:
                print(f"  ✓ {pic_name}: PhotoImage created successfully")
            else:
                print(f"  ✗ {pic_name}: Failed to create PhotoImage")
        
        root.destroy()
    except Exception as e:
        print(f"  ✗ Display test failed: {e}")
    
    print("\n" + "=" * 70)
    print("✓ PICTURE MANAGER TEST COMPLETE")
    print("=" * 70)
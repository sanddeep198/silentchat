# utils/gesture_picture_generator.py
# ============================================================
# GESTURE PICTURE GENERATOR - AUTO-GENERATES CUSTOM PICTURES
# ============================================================
from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime

class GesturePictureGenerator:
    """Generate pictures for custom gestures."""
    
    # Color palette for different gestures
    COLORS = [
        '#E74C3C', '#3498DB', '#9B59B6', '#E67E22',
        '#1ABC9C', '#F39C12', '#E91E63', '#2ECC71',
        '#34495E', '#16A085', '#C0392B', '#8E44AD'
    ]
    
    # Emoji suggestions for custom gestures
    EMOJI_MAP = {
        'DOCTOR': '👨‍⚕️', 'NURSE': '👩‍⚕️', 'TIRED': '😴', 'HOT': '🔥',
        'COLD': '❄️', 'PAIN': '😖', 'HAPPY': '😊', 'SAD': '😢',
        'SCARED': '😨', 'ANGRY': '😠', 'MOM': '👩', 'DAD': '👨',
        'SISTER': '👧', 'BROTHER': '👦', 'PHONE': '📱', 'TV': '📺',
        'BLANKET': '🛏️', 'PILLOW': '🛌', 'WATER': '💧', 'FOOD': '🍽️',
        'MEDICINE': '💊', 'HELP': '🆘', 'BATHROOM': '🚽', 'YES': '✅',
        'NO': '❌', 'THANK_YOU': '🙏',
    }
    
    def __init__(self, user_pictures_dir="data/images/user_pictures"):
        """Initialize picture generator."""
        self.user_pictures_dir = user_pictures_dir
        os.makedirs(user_pictures_dir, exist_ok=True)
        print(f"[PictureGenerator] Initialized: {user_pictures_dir}")
    
    def _get_color_for_gesture(self, gesture_name):
        """Get consistent color for gesture."""
        hash_value = hash(gesture_name.upper())
        color_index = abs(hash_value) % len(self.COLORS)
        return self.COLORS[color_index]
    
    def _get_emoji_for_gesture(self, gesture_name):
        """Get emoji for gesture name."""
        upper_name = gesture_name.upper().replace(' ', '_')
        return self.EMOJI_MAP.get(upper_name, '👍')
    
    def _try_load_font(self, size):
        """Try to load system fonts."""
        font_names = [
            "arial.ttf", "Arial.ttf",
            "/System/Library/Fonts/Arial.ttf",  # macOS
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",  # Linux
            "C:\\Windows\\Fonts\\arial.ttf",  # Windows
        ]
        for font_name in font_names:
            try:
                return ImageFont.truetype(font_name, size)
            except:
                continue
        return ImageFont.load_default()
    
    def generate_gesture_picture(self, gesture_name, message=None,
                                size=(330, 430), username=None):
        """Generate picture for custom gesture."""
        print(f"[PictureGenerator] Generating: {gesture_name}")
        
        # Create user-specific folder
        if username:
            output_dir = os.path.join(self.user_pictures_dir, username)
            os.makedirs(output_dir, exist_ok=True)
        else:
            output_dir = self.user_pictures_dir
        
        # Get color and emoji
        color = self._get_color_for_gesture(gesture_name)
        emoji = self._get_emoji_for_gesture(gesture_name)
        
        # Convert hex to RGB
        color_rgb = tuple(
            int(color.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)
        )
        
        # Create image
        img = Image.new('RGB', size, color_rgb)
        draw = ImageDraw.Draw(img)
        
        # Load fonts
        title_font = self._try_load_font(52)
        emoji_font = self._try_load_font(80)
        message_font = self._try_load_font(18)
        label_font = self._try_load_font(24)
        
        # Draw "CUSTOM" label
        text = "CUSTOM"
        bbox = draw.textbbox((0, 0), text, font=label_font)
        text_width = bbox[2] - bbox[0]
        text_x = (size[0] - text_width) // 2
        draw.text((text_x, 20), text, fill='white', font=label_font)
        
        # Draw emoji (upper center)
        bbox = draw.textbbox((0, 0), emoji, font=emoji_font)
        text_width = bbox[2] - bbox[0]
        emoji_x = (size[0] - text_width) // 2
        draw.text((emoji_x, 60), emoji, fill='white', font=emoji_font)
        
        # Draw gesture name (center)
        bbox = draw.textbbox((0, 0), gesture_name, font=title_font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        name_x = (size[0] - text_width) // 2
        name_y = (size[1] - text_height) // 2 + 10
        draw.text((name_x, name_y), gesture_name, fill='white',
                 font=title_font)
        
        # Draw message if provided
        if message:
            if len(message) > 35:
                message = message[:32] + "..."
            bbox = draw.textbbox((0, 0), message, font=message_font)
            text_width = bbox[2] - bbox[0]
            msg_x = (size[0] - text_width) // 2
            msg_y = size[1] - 60
            draw.text((msg_x, msg_y), message, fill='white',
                     font=message_font)
        
        # Save image
        filename = f"{gesture_name.lower()}.png"
        filepath = os.path.join(output_dir, filename)
        
        try:
            img.save(filepath)
            print(f"[PictureGenerator] ✓ Saved: {filepath}")
            return filepath
        except Exception as e:
            print(f"[PictureGenerator] ERROR: {e}")
            return None
    
    def get_user_custom_pictures(self, username):
        """Get all custom pictures for a user."""
        user_dir = os.path.join(self.user_pictures_dir, username)
        if not os.path.exists(user_dir):
            return []
        
        pictures = []
        for filename in os.listdir(user_dir):
            if filename.endswith('.png'):
                gesture_name = filename[:-4].upper()
                filepath = os.path.join(user_dir, filename)
                pictures.append({
                    'name': gesture_name,
                    'path': filepath,
                    'filename': filename
                })
        return sorted(pictures, key=lambda x: x['name'])
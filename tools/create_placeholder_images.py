# tools/create_placeholder_images.py
# ============================================================
# CREATE PLACEHOLDER PICTURE ASSETS
# ============================================================
# Creates simple colored rectangles with text labels
# Replace these with actual icons later for better UX
# ============================================================

from PIL import Image, ImageDraw, ImageFont
import os

# Configuration
OUTPUT_DIR = "data/images/basic_gestures"
IMAGE_SIZE = (256, 256)

# 9 Basic gestures with colors
GESTURES = {
    "HELP": {"color": "#E74C3C", "emoji": "🆘"},      # Red
    "YES": {"color": "#27AE60", "emoji": "👍"},       # Green
    "NO": {"color": "#E67E22", "emoji": "👎"},        # Orange
    "PAIN": {"color": "#9B59B6", "emoji": "😖"},      # Purple
    "THANK_YOU": {"color": "#3498DB", "emoji": "🙏"}, # Blue
    "WATER": {"color": "#1ABC9C", "emoji": "💧"},     # Teal
    "FOOD": {"color": "#F39C12", "emoji": "🍽️"},     # Yellow
    "MEDICINE": {"color": "#E91E63", "emoji": "💊"},  # Pink
    "TOILET": {"color": "#34495E", "emoji": "🚻"}     # Dark Gray
}

def create_placeholder_image(gesture_name, color, emoji):
    """Create a simple placeholder image with color and emoji."""
    
    # Create image with solid color background
    img = Image.new('RGB', IMAGE_SIZE, color)
    draw = ImageDraw.Draw(img)
    
    # Try to load a font (fallback to default if not found)
    try:
        # Try to use a common font
        title_font = ImageFont.truetype("arial.ttf", 36)
        emoji_font = ImageFont.truetype("arial.ttf", 80)
    except:
        # Fallback to default font
        title_font = ImageFont.load_default()
        emoji_font = ImageFont.load_default()
    
    # Draw emoji (centered, top half)
    emoji_text = emoji
    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), emoji_text, font=emoji_font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    emoji_x = (IMAGE_SIZE[0] - text_width) // 2
    emoji_y = (IMAGE_SIZE[1] // 2 - text_height) // 2
    
    draw.text((emoji_x, emoji_y), emoji_text, fill='white', font=emoji_font)
    
    # Draw gesture name (centered, bottom half)
    bbox = draw.textbbox((0, 0), gesture_name, font=title_font)
    text_width = bbox[2] - bbox[0]
    
    name_x = (IMAGE_SIZE[0] - text_width) // 2
    name_y = IMAGE_SIZE[1] - 60
    
    draw.text((name_x, name_y), gesture_name, fill='white', font=title_font)
    
    return img

def main():
    """Generate all placeholder images."""
    
    print("=" * 70)
    print("CREATING PLACEHOLDER PICTURE ASSETS")
    print("=" * 70)
    
    # Create output directory if doesn't exist
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"\nOutput directory: {OUTPUT_DIR}")
    
    # Generate each image
    print("\nGenerating images...")
    for gesture_name, config in GESTURES.items():
        filename = f"{gesture_name.lower()}.png"
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        # Create image
        img = create_placeholder_image(
            gesture_name, 
            config["color"], 
            config["emoji"]
        )
        
        # Save image
        img.save(filepath)
        print(f"  ✓ {filename} created ({IMAGE_SIZE[0]}x{IMAGE_SIZE[1]})")
    
    print("\n" + "=" * 70)
    print("✓ ALL PLACEHOLDER IMAGES CREATED")
    print("=" * 70)
    print(f"\nLocation: {OUTPUT_DIR}")
    print(f"Total files: {len(GESTURES)}")
    print("\nThese are simple placeholders - replace with actual icons later")
    print("for better visual appeal.")
    
if __name__ == "__main__":
    main()
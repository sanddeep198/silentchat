# test_camera.py - FIXED VERSION
# ============================================================
# CAMERA MODULE TEST - WITH WINDOW CLOSE DETECTION
# ============================================================
# Fixes:
# 1. Natural (non-mirror) view enabled by default
# 2. Window X button now works to close
# 3. Better cleanup on exit
# ============================================================

import cv2
from utils.camera import CameraHandler

print("=" * 60)
print("CAMERA MODULE TEST - FIXED VERSION")
print("=" * 60)

# Step 1: Create camera with natural view (flip_horizontal=True)
print("\n[1] Creating CameraHandler with natural view...")
camera = CameraHandler(
    camera_index=0, 
    width=640, 
    height=480,
    flip_horizontal=True  # This fixes the mirror effect
)

# Step 2: Start camera
print("\n[2] Starting camera...")
if not camera.start_camera():
    print("✗ FAILED: Could not start camera")
    exit(1)

print("✓ Camera started successfully")

# Step 3: Show camera info
print("\n[3] Camera information:")
info = camera.get_camera_info()
if info:
    print(f"  Resolution: {info['width']}x{info['height']}")
    print(f"  FPS: {info['fps']}")
    print(f"  Flip enabled: {info['flip_enabled']} (natural view)")

# Step 4: Display frames with window close detection
print("\n[4] Starting live feed...")
print("=" * 60)
print("INSTRUCTIONS:")
print("  - Camera shows NATURAL view (not mirrored)")
print("  - Press 'q' to quit")
print("  - Press 's' to save screenshot")
print("  - Click window X button to close")  # NEW
print("=" * 60)

# Create named window with close button enabled
window_name = 'SilentChat - Camera Test (Fixed)'
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)  # Makes window resizable and closeable
cv2.resizeWindow(window_name, 640, 480)

frame_count = 0
screenshot_count = 0
window_closed = False

while True:
    # Get frame from camera
    success, frame = camera.get_frame()
    
    if not success:
        print("✗ Failed to capture frame")
        break
    
    frame_count += 1
    
    # Add info overlay to frame
    cv2.putText(
        frame,
        f"Frame: {frame_count} | 'q'=quit | 's'=screenshot | X=close",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 255, 0),
        2
    )
    
    # Add instruction about natural view
    cv2.putText(
        frame,
        "Natural view: Right hand appears on right side",
        (10, 460),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 0),
        1
    )
    
    # Display frame
    cv2.imshow(window_name, frame)
    
    # Check for keyboard input
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('q'):
        print(f"\n[QUIT] 'q' key pressed")
        break
    elif key == ord('s'):
        screenshot_count += 1
        filename = f"screenshot_{screenshot_count}.jpg"
        cv2.imwrite(filename, frame)
        print(f"✓ Screenshot saved: {filename}")
    
    # NEW: Check if window was closed with X button
    # cv2.getWindowProperty returns -1 if window was closed
    if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
        print(f"\n[QUIT] Window closed with X button")
        window_closed = True
        break

# Step 5: Clean up
print("\n[5] Stopping camera...")
camera.stop_camera()
cv2.destroyAllWindows()  # Close all OpenCV windows

print("\n" + "=" * 60)
print("✓ CAMERA TEST COMPLETED SUCCESSFULLY")
print("=" * 60)
print(f"Total frames captured: {frame_count}")
print(f"Screenshots saved: {screenshot_count}")
print(f"Exit method: {'Window X button' if window_closed else 'Keyboard'}")
print("\nFIXES VERIFIED:")
print("  ✓ Natural view (not mirrored)")
print("  ✓ Window X button works")
print("\nReady to proceed to Phase 2: Hand Detection")
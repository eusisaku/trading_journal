import os
from datetime import datetime
from PIL import ImageGrab

def take_screenshot(save_dir="screenshots"):
    """
    Takes a screenshot of the primary screen and saves it.
    Returns the file path.
    """
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
        
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{timestamp}.png"
    filepath = os.path.join(save_dir, filename)
    
    try:
        # Capture full screen
        screenshot = ImageGrab.grab()
        screenshot.save(filepath)
        return filepath
    except Exception as e:
        print(f"Error taking screenshot: {e}")
        return None

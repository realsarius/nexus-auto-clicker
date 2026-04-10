import os
import pyautogui
import time

print(os.getcwd())

pyautogui.FAILSAFE = False

# Image file paths
launcher_download_path = "download_launcher.PNG"
website_download_path = "download_website.PNG"
threshold = 0.9

while True:
    try:
        print("Checking for Launcher Download Button")
        launcher_location = pyautogui.locateOnScreen(launcher_download_path, confidence=threshold)

        if launcher_location is not None:
            # Click on the launcher download button if found
            pyautogui.click(launcher_location.left + 5, launcher_location.top + 5)

        # Introduce a delay before taking the screenshot
        time.sleep(3)
    
    except pyautogui.ImageNotFoundException:
        # Handle the exception (e.g., print a message)
        print("Image not found. Waiting for the element to appear.")
        time.sleep(5)  # Add a delay before retrying


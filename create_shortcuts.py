#!/usr/bin/env python3
import os
import sys
import platform
import winshell
from win32com.client import Dispatch

def create_desktop_shortcut():
    """Create a desktop shortcut for the application"""
    desktop = winshell.desktop()
    path = os.path.join(desktop, "Face Recognition System.lnk")
    
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run_app.py")
    python_path = sys.executable
    
    # Get the icon path
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "new_face_recognition.ico")
    if not os.path.exists(icon_path):
        icon_path = ""
    
    # Create the shortcut
    shell = Dispatch('WScript.Shell')
    shortcut = shell.CreateShortCut(path)
    shortcut.Targetpath = python_path
    shortcut.Arguments = target
    shortcut.WorkingDirectory = os.path.dirname(os.path.abspath(__file__))
    if icon_path:
        shortcut.IconLocation = icon_path
    shortcut.save()
    
    print(f"Desktop shortcut created: {path}")

def create_start_menu_shortcut():
    """Create a start menu shortcut for the application"""
    start_menu = winshell.start_menu()
    programs_folder = os.path.join(start_menu, "Programs", "Face Recognition System")
    
    # Create the program folder if it doesn't exist
    if not os.path.exists(programs_folder):
        os.makedirs(programs_folder)
    
    path = os.path.join(programs_folder, "Face Recognition System.lnk")
    
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run_app.py")
    python_path = sys.executable
    
    # Get the icon path
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "new_face_recognition.ico")
    if not os.path.exists(icon_path):
        icon_path = ""
    
    # Create the shortcut
    shell = Dispatch('WScript.Shell')
    shortcut = shell.CreateShortCut(path)
    shortcut.Targetpath = python_path
    shortcut.Arguments = target
    shortcut.WorkingDirectory = os.path.dirname(os.path.abspath(__file__))
    if icon_path:
        shortcut.IconLocation = icon_path
    shortcut.save()
    
    print(f"Start menu shortcut created: {path}")

def main():
    # Check if running on Windows
    if platform.system() != "Windows":
        print("This script is only for Windows operating systems.")
        sys.exit(1)
    
    try:
        # Try to import required modules
        import winshell
        import win32com.client
    except ImportError:
        print("Required modules not found. Installing...")
        try:
            import subprocess
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pywin32", "winshell"])
            print("Modules installed. Restarting script...")
            # Restart the script
            os.execv(sys.executable, [sys.executable] + sys.argv)
        except Exception as e:
            print(f"Failed to install required modules: {e}")
            sys.exit(1)
    
    print("Creating shortcuts for Face Recognition System...")
    create_desktop_shortcut()
    create_start_menu_shortcut()
    print("Shortcuts created successfully!")

if __name__ == "__main__":
    main() 
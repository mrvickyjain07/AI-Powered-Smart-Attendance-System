#!/usr/bin/env python3
import os
import sys
import platform
import subprocess
import tkinter as tk
from tkinter import messagebox

def check_environment():
    """Check if running from the correct environment"""
    # If virtual environment exists, make sure we're using it
    venv_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".venv")
    
    if os.path.exists(venv_dir):
        # Check if we're already in the virtual environment
        if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
            return True  # Already in virtual environment
        
        # Start the app with the virtual environment
        if platform.system() == "Windows":
            python_path = os.path.join(venv_dir, "Scripts", "python.exe")
        else:
            python_path = os.path.join(venv_dir, "bin", "python")
        
        if os.path.exists(python_path):
            # Re-run the main.py using the virtual environment's python
            subprocess.Popen([python_path, "main.py"])
            return False  # Don't continue with this process
    
    return True  # Continue with this process

def check_requirements():
    """Check if all required components are available"""
    try:
        # Required modules
        modules = ["mysql.connector", "cv2", "PIL", "numpy", "dlib", "face_recognition", "imutils", "tqdm"]
        
        missing = []
        for module in modules:
            try:
                __import__(module)
            except ImportError:
                missing.append(module)
        
        if missing:
            return False, f"Missing required modules: {', '.join(missing)}"
        
        # Check for database config
        if not os.path.exists("config.py"):
            return False, "Database configuration file (config.py) not found"
        
        # Check for model file
        if not os.path.exists("classifier.xml"):
            return False, "Classifier model file not found. You may need to train the system first."
        
        return True, "All requirements met"
    
    except Exception as e:
        return False, f"Error checking requirements: {str(e)}"

def run_application():
    """Run the main application"""
    try:
        # Import and run main module
        import main
        main.main()
    except Exception as e:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Error", f"Failed to start application: {str(e)}")
        root.destroy()

if __name__ == "__main__":
    # Check if we need to restart using the virtual environment
    if not check_environment():
        sys.exit(0)  # Exit this process as we've started a new one
    
    # Check requirements
    req_met, message = check_requirements()
    if not req_met:
        root = tk.Tk()
        root.withdraw()
        result = messagebox.askquestion("Missing Requirements", 
                                      f"{message}\n\nDo you want to run the installer to fix these issues?")
        root.destroy()
        
        if result == 'yes':
            # Run the installer
            subprocess.Popen([sys.executable, "installer.py"])
            sys.exit(0)
        else:
            sys.exit(1)
    
    # Run the application
    run_application() 
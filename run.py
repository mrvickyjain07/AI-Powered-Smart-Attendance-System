"""
Face Recognition System - Launcher
This script provides an easy way to start the application
"""

import os
import sys
import time
import mysql.connector
import tkinter as tk
from tkinter import messagebox
from login import FacultyLoginSystem


def check_database_connection():
    """Test database connection"""
    try:
        conn = mysql.connector.connect(
            host="localhost",
            username="wit_user",
            password="your_password"
        )
        
        # Check if database exists
        cursor = conn.cursor()
        cursor.execute("SHOW DATABASES LIKE 'wit_faculty_db'")
        result = cursor.fetchone()
        
        # Create database if it doesn't exist
        if not result:
            cursor.execute("CREATE DATABASE wit_faculty_db")
            print("Database 'wit_faculty_db' created successfully.")
        
        conn.close()
        return True
    except Exception as e:
        print(f"Database connection error: {e}")
        return False

def check_requirements():
    """Check if all required directories exist"""
    # Check dataset directory
    if not os.path.exists("dataset"):
        os.makedirs("dataset")
        print("Created dataset directory")
    
    # Check and create images directory
    if not os.path.exists("images"):
        os.makedirs("images")
        print("Created images directory")
        messagebox.showinfo("Images Directory Created", 
                         "The 'images' directory has been created, but your UI may have placeholder elements. "+
                         "You can add your images to this directory for better visuals.")
    
    return True

def start_application():
    """Start the login application"""
    root = tk.Tk()
    root.wm_iconbitmap("new_face_recognition.ico")
    app = FacultyLoginSystem(root)
    root.mainloop()

def display_splash_screen():
    """Display a splash screen while performing checks"""
    splash = tk.Tk()
    splash.overrideredirect(True)
    
    # Get screen width and height
    screen_width = splash.winfo_screenwidth()
    screen_height = splash.winfo_screenheight()
    
    # Calculate position
    width = 500
    height = 300
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    
    splash.geometry(f"{width}x{height}+{x}+{y}")
    
    # Add background
    bg_frame = tk.Frame(splash, bg="#1a1a1a", width=width, height=height)
    bg_frame.pack_propagate(False)
    bg_frame.pack(fill=tk.BOTH, expand=True)
    
    # Add title
    title = tk.Label(bg_frame, text="Face Recognition System", 
                    font=("Arial", 24, "bold"), bg="#1a1a1a", fg="white")
    title.pack(pady=(40, 20))
    
    # Add status message
    status_var = tk.StringVar()
    status_var.set("Initializing...")
    status = tk.Label(bg_frame, textvariable=status_var, font=("Arial", 12), 
                     bg="#1a1a1a", fg="#aaaaaa")
    status.pack(pady=10)
    
    # Add progress bar
    progress_frame = tk.Frame(bg_frame, bg="#1a1a1a", height=20, width=400)
    progress_frame.pack(pady=20)
    
    progress_bg = tk.Frame(progress_frame, bg="#333333", height=10, width=400)
    progress_bg.place(x=0, y=0)
    
    progress_indicator = tk.Frame(progress_frame, bg="#4CAF50", height=10, width=0)
    progress_indicator.place(x=0, y=0)
    
    # Add loading animation function
    def update_progress(current, total, message):
        width = int(400 * (current / total))
        progress_indicator.config(width=width)
        status_var.set(message)
        splash.update_idletasks()
        splash.update()
        time.sleep(0.1)  # Add a small delay for visibility
    
    # Show splash screen
    splash.update()
    
    # Perform checks
    update_progress(1, 5, "Checking database connection...")
    db_ok = check_database_connection()
    
    if not db_ok:
        splash.destroy()
        messagebox.showerror("Error", "Could not connect to the database. Please check your MySQL installation and credentials.")
        return False
    
    update_progress(3, 5, "Checking requirements...")
    req_ok = check_requirements()
    
    update_progress(5, 5, "Starting application...")
    time.sleep(1)  # Let users see the completed progress
    
    # Close splash and start main app
    splash.destroy()
    return True

if __name__ == "__main__":
    if display_splash_screen():
        start_application() 
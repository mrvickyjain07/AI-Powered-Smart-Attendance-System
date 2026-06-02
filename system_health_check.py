import os
import sys
import subprocess
import mysql.connector
import importlib.util
import tkinter as tk
from tkinter import messagebox

def run_health_check():
    """Run a complete health check of the face recognition system."""
    results = {
        "database": False,
        "python_deps": False,
        "dataset": False,
        "classifier": False,
        "camera": False
    }
    
    report = []
    
    # Check 1: Check if MySQL server is running and database exists
    report.append("====== Database Check ======")
    try:
        conn = mysql.connector.connect(
            host="localhost",
            username="root",
            password="Sachita@3112",
            database="face_recognizer"
        )
        
        if conn.is_connected():
            report.append("√ Database connection successful")
            cursor = conn.cursor()
            
            # Check student table
            cursor.execute("SHOW TABLES LIKE 'student'")
            if cursor.fetchone():
                report.append("√ Student table exists")
                
                # Check records
                cursor.execute("SELECT COUNT(*) FROM student")
                count = cursor.fetchone()[0]
                report.append(f"√ Student table has {count} records")
                
                results["database"] = True
            else:
                report.append("× Student table does not exist")
            
            cursor.close()
            conn.close()
    except Exception as e:
        report.append(f"× Database error: {str(e)}")
    
    # Check 2: Check required Python dependencies
    report.append("\n====== Python Dependencies ======")
    required_packages = ["opencv-python", "pillow", "mysql-connector-python", "numpy"]
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == "opencv-python":
                import cv2
                report.append(f"√ {package} is installed")
            elif package == "pillow":
                from PIL import Image
                report.append(f"√ {package} is installed")
            elif package == "mysql-connector-python":
                report.append(f"√ {package} is installed")
            elif package == "numpy":
                import numpy
                report.append(f"√ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            report.append(f"× {package} is missing")
    
    if not missing_packages:
        results["python_deps"] = True
    
    # Check 3: Check dataset directory and images
    report.append("\n====== Dataset Check ======")
    if os.path.exists("dataset"):
        report.append("√ Dataset directory exists")
        
        # Check image files
        image_files = [f for f in os.listdir("dataset") if f.endswith(".jpg")]
        report.append(f"√ Found {len(image_files)} images in dataset")
        
        if len(image_files) > 0:
            results["dataset"] = True
    else:
        report.append("× Dataset directory not found")
    
    # Check 4: Check classifier file
    report.append("\n====== Classifier Check ======")
    if os.path.exists("classifier.xml"):
        report.append("√ Classifier file exists")
        results["classifier"] = True
    else:
        report.append("× Classifier file not found")
    
    # Check 5: Check camera
    report.append("\n====== Camera Check ======")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                report.append("√ Camera is working")
                results["camera"] = True
            else:
                report.append("× Camera cannot capture frames")
            cap.release()
        else:
            report.append("× Cannot open camera")
    except Exception as e:
        report.append(f"× Camera error: {str(e)}")
    
    # Overall result
    report.append("\n====== Overall Result ======")
    success_count = sum(1 for result in results.values() if result)
    report.append(f"Passed {success_count} out of {len(results)} checks")
    
    if success_count == len(results):
        report.append("✓ System is healthy and ready to use!")
    else:
        report.append("⚠ Some issues need to be fixed before the system is fully operational.")
    
    return "\n".join(report)

def show_report_in_gui():
    """Display the health check report in a GUI window."""
    report = run_health_check()
    
    root = tk.Tk()
    root.title("Face Recognition System - Health Check")
    root.geometry("600x600")
    
    label = tk.Label(root, text="System Health Check Report", font=("Arial", 16, "bold"))
    label.pack(pady=10)
    
    text_area = tk.Text(root, wrap=tk.WORD, font=("Courier", 10))
    text_area.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    text_area.insert(tk.END, report)
    
    close_button = tk.Button(root, text="Close", command=root.destroy, font=("Arial", 12))
    close_button.pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--console":
        print(run_health_check())
    else:
        show_report_in_gui() 
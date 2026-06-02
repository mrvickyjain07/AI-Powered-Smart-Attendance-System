import os
import sys
import mysql.connector
import cv2
import tkinter as tk
from tkinter import messagebox

def verify_database():
    """Verify database structure and check if the field order is correct."""
    print("Verifying database structure...")
    
    try:
        # Connect to database
        conn = mysql.connector.connect(
            host="localhost",
            username="root",
            password="Sachita@3112",
            database="face_recognizer"
        )
        
        cursor = conn.cursor()
        
        # Check table structure
        cursor.execute("DESCRIBE student")
        columns = cursor.fetchall()
        field_names = [column[0] for column in columns]
        print(f"Database fields order: {field_names}")
        
        # Expected field order
        expected_fields = [
            'Dep', 'course', 'year', 'semester', 'Student_Id', 'Student_Name',
            'class_div', 'Roll_No', 'gender', 'dob', 'email', 'phone', 'address',
            'teacher', 'photoSample'
        ]
        
        # Check field order
        is_order_correct = True
        for i, (actual, expected) in enumerate(zip(field_names, expected_fields)):
            if actual != expected:
                print(f"Field mismatch at position {i}: Expected '{expected}', found '{actual}'")
                is_order_correct = False
        
        if is_order_correct:
            print("✓ Database field order is correct")
        else:
            print("× Database field order is incorrect")
        
        # Check if data exists
        cursor.execute("SELECT COUNT(*) FROM student")
        count = cursor.fetchone()[0]
        print(f"Found {count} records in the database")
        
        # Show one record if available
        if count > 0:
            cursor.execute("SELECT * FROM student LIMIT 1")
            row = cursor.fetchone()
            
            print("\nSample record:")
            for i, field in enumerate(field_names):
                print(f"{field}: {row[i]}")
        
        cursor.close()
        conn.close()
        return is_order_correct
        
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
        return False

def verify_model():
    """Verify if face recognition model files exist and are valid."""
    print("\nVerifying face recognition model...")
    
    # Check haarcascade file
    haarcascade_path = "haarcascade_frontalface_default.xml"
    if os.path.exists(haarcascade_path):
        print(f"✓ Found {haarcascade_path}")
        
        # Validate haarcascade file
        try:
            face_cascade = cv2.CascadeClassifier(haarcascade_path)
            if face_cascade.empty():
                print(f"× {haarcascade_path} is invalid or corrupted")
                return False
            else:
                print(f"✓ {haarcascade_path} is valid")
        except Exception as e:
            print(f"× Error validating {haarcascade_path}: {str(e)}")
            return False
    else:
        print(f"× {haarcascade_path} not found")
        return False
    
    # Check classifier model
    classifier_path = "classifier.xml"
    if os.path.exists(classifier_path):
        print(f"✓ Found {classifier_path}")
        
        # Validate classifier file
        try:
            recognizer = cv2.face.LBPHFaceRecognizer_create()
            recognizer.read(classifier_path)
            print(f"✓ {classifier_path} loaded successfully")
        except Exception as e:
            print(f"× Error loading {classifier_path}: {str(e)}")
            return False
    else:
        print(f"× {classifier_path} not found")
        return False
    
    # Check dataset directory
    dataset_path = "dataset"
    if os.path.exists(dataset_path) and os.path.isdir(dataset_path):
        image_files = [f for f in os.listdir(dataset_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        print(f"✓ Found dataset directory with {len(image_files)} images")
    else:
        print(f"× Dataset directory not found or empty")
        return len(image_files) > 0
    
    return True

def test_camera():
    """Test if camera is working properly."""
    print("\nTesting camera...")
    
    try:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("× Failed to open camera")
            return False
        
        # Read a frame
        ret, frame = cap.read()
        if not ret or frame is None:
            print("× Failed to capture frame from camera")
            cap.release()
            return False
        
        print(f"✓ Camera is working (frame size: {frame.shape[1]}x{frame.shape[0]})")
        
        # Test face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        print(f"Detected {len(faces)} faces in test frame")
        
        # Show the frame with faces highlighted
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Display test frame for 3 seconds
        cv2.imshow("Camera Test", frame)
        cv2.waitKey(3000)
        
        cap.release()
        cv2.destroyAllWindows()
        return True
        
    except Exception as e:
        print(f"× Camera test error: {str(e)}")
        return False

def show_results_gui(database_ok, model_ok, camera_ok):
    """Display test results in a GUI window."""
    root = tk.Tk()
    root.title("System Verification Results")
    root.geometry("500x350")
    
    # Header
    tk.Label(root, text="Face Recognition System Verification", font=("Arial", 16, "bold")).pack(pady=20)
    
    # Results frame
    results_frame = tk.Frame(root)
    results_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
    # Database result
    db_color = "green" if database_ok else "red"
    db_text = "✓ Database structure is correct" if database_ok else "× Database structure has issues"
    tk.Label(results_frame, text=db_text, fg=db_color, font=("Arial", 12)).pack(anchor="w", pady=5)
    
    # Model result
    model_color = "green" if model_ok else "red"
    model_text = "✓ Face recognition model is valid" if model_ok else "× Face recognition model has issues"
    tk.Label(results_frame, text=model_text, fg=model_color, font=("Arial", 12)).pack(anchor="w", pady=5)
    
    # Camera result
    camera_color = "green" if camera_ok else "red"
    camera_text = "✓ Camera is working properly" if camera_ok else "× Camera has issues"
    tk.Label(results_frame, text=camera_text, fg=camera_color, font=("Arial", 12)).pack(anchor="w", pady=5)
    
    # Overall result
    overall_ok = database_ok and model_ok and camera_ok
    overall_color = "green" if overall_ok else "red"
    overall_text = "System is ready!" if overall_ok else "System has issues that need to be fixed"
    tk.Label(results_frame, text=overall_text, fg=overall_color, font=("Arial", 14, "bold")).pack(pady=20)
    
    # Instructions
    if not overall_ok:
        issues = []
        if not database_ok:
            issues.append("- Fix database structure: Run fix_database.py")
        if not model_ok:
            issues.append("- Fix model: Train the model again")
        if not camera_ok:
            issues.append("- Check camera connection and drivers")
        
        tk.Label(results_frame, text="Suggested fixes:", font=("Arial", 12)).pack(anchor="w")
        for issue in issues:
            tk.Label(results_frame, text=issue, font=("Arial", 10)).pack(anchor="w")
    
    # Close button
    tk.Button(root, text="Close", command=root.destroy, width=10).pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    print("Running system verification...")
    
    # Redirect output to console if running with --console flag
    use_gui = "--console" not in sys.argv
    
    database_ok = verify_database()
    model_ok = verify_model()
    camera_ok = test_camera()
    
    overall_ok = database_ok and model_ok and camera_ok
    
    print("\nVerification Summary:")
    print(f"Database: {'✓' if database_ok else '×'}")
    print(f"Model: {'✓' if model_ok else '×'}")
    print(f"Camera: {'✓' if camera_ok else '×'}")
    print(f"Overall: {'✓ System is ready!' if overall_ok else '× System has issues'}")
    
    if use_gui:
        show_results_gui(database_ok, model_ok, camera_ok) 
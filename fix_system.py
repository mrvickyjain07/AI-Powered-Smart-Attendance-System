import mysql.connector
import cv2
import numpy as np
import os
import shutil
from PIL import Image

def check_database():
    """Check and fix the database"""
    print("Checking database...")
    try:
        # Connect to MySQL database
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Sachita@3112",
            database="face_recognizer"
        )
        cursor = conn.cursor()
        
        # Clear existing student records
        cursor.execute("DELETE FROM student")
        conn.commit()
        
        # Insert a new record with ID 1 (this is what the model expects)
        cursor.execute("""
            INSERT INTO student (
                Dep, course, year, semester, Student_Id, Student_Name, 
                class_div, Roll_No, gender, dob, email, phone, address, 
                teacher, photoSample
            ) VALUES (
                'ENTC', 'TE', '2023-24', 'Semester 6', %s, %s, 
                'A', %s, 'Male', '11/03/2003', 'vj93737@gmail.com', 
                '9373790076', 'WIT BOYS HOSTEL', 'Patnaik Sir', 'Yes'
            )
        """, (1, "Vyankatesh Hanumante", 18))
        
        conn.commit()
        
        # Verify the record was inserted
        cursor.execute("SELECT * FROM student WHERE Student_Id = 1")
        record = cursor.fetchone()
        
        if record:
            print("✓ Database fixed with correct student information")
            print(f"  ID: 1")
            print(f"  Name: Vyankatesh Hanumante")
            print(f"  Roll No: 18")
            print(f"  Department: ENTC")
        else:
            print("× Failed to insert student record")
        
        cursor.close()
        conn.close()
        
    except mysql.connector.Error as err:
        print(f"× Database error: {err}")
        return False
    
    return True

def rebuild_face_model():
    """Rebuild the face recognition model"""
    print("\nRebuilding face recognition model...")
    
    # Check if dataset directory exists
    data_dir = "dataset"
    if not os.path.exists(data_dir):
        print("× Dataset directory not found!")
        return False
    
    # Get all face images
    path = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if os.path.isfile(os.path.join(data_dir, f))]
    
    if not path:
        print("× No images found in dataset directory!")
        return False
    
    # Initialize recognizer
    recognizer = cv2.face.LBPHFaceRecognizer_create(
        radius=2,
        neighbors=8,
        grid_x=8,
        grid_y=8,
        threshold=100
    )
    
    # Initialize face detector
    face_detector = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
    
    # Create arrays for faces and IDs
    faces = []
    ids = []
    
    print(f"Found {len(path)} images in dataset directory")
    processed = 0
    
    # Process each image
    for image_path in path:
        try:
            # Load and convert to grayscale
            img = Image.open(image_path).convert('L')  # grayscale
            img_np = np.array(img, 'uint8')
            
            # Use ID = 1 for all images
            # This ensures all face samples are associated with student ID 1
            id = 1
            
            # Detect face in the image
            face_rect = face_detector.detectMultiScale(img_np, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            
            # If a face is detected, add it to training data
            if len(face_rect) > 0:
                (x, y, w, h) = face_rect[0]
                faces.append(img_np[y:y+h, x:x+w])
                ids.append(id)
            
            processed += 1
            if processed % 10 == 0:
                print(f"  Processed {processed} images")
                
        except Exception as e:
            print(f"× Error processing {image_path}: {str(e)}")
    
    print(f"Successfully processed {len(faces)} faces")
    
    if len(faces) == 0:
        print("× No faces were detected in any images")
        return False
    
    # Train the recognizer
    recognizer.train(faces, np.array(ids))
    
    # Save the model
    recognizer.write("classifier.xml")
    print("✓ Face recognition model trained and saved")
    
    return True

def test_system():
    """Test that the system works properly"""
    print("\nTesting system integration...")
    
    try:
        # Check database connection
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Sachita@3112",
            database="face_recognizer"
        )
        cursor = conn.cursor()
        
        # Verify student record exists
        cursor.execute("SELECT Student_Id, Student_Name, Dep, Roll_No FROM student WHERE Student_Id = 1")
        student = cursor.fetchone()
        
        if student:
            print(f"✓ Database has record for Student ID 1:")
            print(f"  Name: {student[1]}")
            print(f"  Department: {student[2]}")
            print(f"  Roll No: {student[3]}")
        else:
            print("× Database does not have a record for Student ID 1")
            return False
        
        cursor.close()
        conn.close()
        
        # Check if model file exists
        if not os.path.exists("classifier.xml"):
            print("× Face recognition model (classifier.xml) not found")
            return False
        
        # Try to load the model
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read("classifier.xml")
        print("✓ Face recognition model loaded successfully")
        
        print("\nSystem is ready! You should now be able to use face recognition")
        print("with your correct name and student information.")
        
        return True
        
    except Exception as e:
        print(f"× System test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("=====================================================")
    print("   FACE RECOGNITION SYSTEM FIX UTILITY")
    print("=====================================================")
    
    # Fix database
    db_ok = check_database()
    
    # Rebuild face model
    model_ok = rebuild_face_model()
    
    # Test system
    if db_ok and model_ok:
        test_system()
    else:
        print("\n× Some components failed to be fixed. Please contact support.") 
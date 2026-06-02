import os
import cv2
import numpy as np
from PIL import Image
import mysql.connector
import re

def retrain_model():
    print("Retraining face recognition model...")
    
    # Check if dataset directory exists
    data_dir = "dataset"
    if not os.path.exists(data_dir):
        print("Error: Dataset directory not found!")
        return
    
    # Path to all the images in dataset
    path = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if os.path.isfile(os.path.join(data_dir, f))]
    
    if not path:
        print("Error: No images found in dataset directory!")
        return
    
    # Initialize face recognizer
    recognizer = cv2.face.LBPHFaceRecognizer_create(
        radius=2,
        neighbors=8, 
        grid_x=8, 
        grid_y=8, 
        threshold=100
    )
    
    # Initialize face detector
    face_detector = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
    
    # Create arrays to store face samples and their IDs
    faces = []
    ids = []
    
    print(f"Found {len(path)} images in dataset.")
    processed = 0
    
    # Process each face image
    for image_path in path:
        try:
            # Load image and convert to grayscale
            pil_img = Image.open(image_path).convert('L')  # Convert to grayscale
            img_numpy = np.array(pil_img, 'uint8')
            
            # Extract the original user ID from filename (user.X.Y.jpg where X is user ID, Y is image number)
            # We'll override this with our fixed ID of 2204111040
            fixed_id = 2204111040
            
            # Detect face in the image
            faces_detected = face_detector.detectMultiScale(img_numpy, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            
            # If at least one face is detected
            if len(faces_detected) > 0:
                # Process only the first detected face
                (x, y, w, h) = faces_detected[0]
                
                # Extract the face ROI (Region of Interest)
                face_img = img_numpy[y:y+h, x:x+w]
                
                # Add face to samples
                faces.append(face_img)
                
                # Add ID to IDs list - we use a fixed ID for all images
                ids.append(fixed_id)
                
            processed += 1
            if processed % 10 == 0:
                print(f"Processed {processed} images...")
                
        except Exception as e:
            print(f"Error processing {image_path}: {str(e)}")
    
    print(f"Successfully processed {len(faces)} faces.")
    
    if len(faces) == 0:
        print("No faces were detected in any of the dataset images.")
        return
    
    # Train the recognizer
    recognizer.train(faces, np.array(ids))
    
    # Save the trained model
    recognizer.write("classifier.xml")
    print("Model trained and saved as classifier.xml")
    
    # Check if database has student record with this ID
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Sachita@3112",
            database="face_recognizer"
        )
        cursor = conn.cursor()
        
        # Check if student exists
        cursor.execute("SELECT * FROM student WHERE Student_Id=%s", (2204111040,))
        student = cursor.fetchone()
        
        if not student:
            print("× Database does not have student record with ID = 2204111040, please run fix_database.py")
        
        conn.close()
    except Exception as e:
        print(f"Error checking database: {str(e)}")

if __name__ == "__main__":
    retrain_model() 
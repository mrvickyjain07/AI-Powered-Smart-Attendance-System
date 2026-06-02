import cv2
import os
import mysql.connector
import time

def test_face_recognition():
    """Test face recognition functionality without the full UI."""
    print("Testing face recognition...")
    
    # Check if haarcascade file exists
    if not os.path.exists("haarcascade_frontalface_default.xml"):
        print("Error: haarcascade_frontalface_default.xml not found")
        return

    # Check if classifier model exists
    if not os.path.exists("classifier.xml"):
        print("Error: Model file classifier.xml not found")
        return
    
    # Load the face cascade classifier
    face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
    
    # Load the face recognizer
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    try:
        recognizer.read("classifier.xml")
        print("Successfully loaded classifier")
    except Exception as e:
        print(f"Failed to load classifier model: {str(e)}")
        return
    
    # Open camera
    video_cap = cv2.VideoCapture(0)
    video_cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    video_cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    if not video_cap.isOpened():
        print("Failed to open camera")
        return
    
    # Run for a limited time (30 seconds)
    start_time = time.time()
    max_duration = 30
    
    print("Starting face recognition test. Press 'ESC' to exit.")
    
    while (time.time() - start_time) < max_duration:
        ret, img = video_cap.read()
        if not ret:
            continue
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5, minSize=(30, 30))
        
        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            # Preprocess face
            face = cv2.equalizeHist(gray[y:y+h, x:x+w])
            face = cv2.resize(face, (130, 130))
            
            # Recognize face
            id, confidence = recognizer.predict(face)
            confidence_percentage = int(100 * (1 - confidence/300))
            
            # Get student info from database
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="Sachita@3112",
                    database="face_recognizer"
                )
                cursor = conn.cursor()
                
                cursor.execute("SELECT Student_Id, Student_Name, Dep, Roll_No FROM student WHERE Student_Id=%s", (id,))
                result = cursor.fetchone()
                
                if result:
                    db_id, name, dep, roll_no = result
                    print(f"Found in DB: ID={db_id}, Name={name}, Dep={dep}, Roll={roll_no}")
                    print(f"Detected ID: {id}, Confidence: {confidence_percentage}%")
                    
                    # Display info on image
                    if confidence_percentage > 40:
                        font = cv2.FONT_HERSHEY_SIMPLEX
                        cv2.putText(img, f"Roll: {roll_no}", (x, y-75), font, 0.8, (255, 255, 255), 2)
                        cv2.putText(img, f"Dept: {dep}", (x, y-50), font, 0.8, (255, 255, 255), 2)
                        cv2.putText(img, f"Name: {name}", (x, y-25), font, 0.8, (255, 255, 255), 2)
                        cv2.putText(img, f"Confidence: {confidence_percentage}%", (x, y+h+25), font, 0.8, (255, 255, 255), 2)
                    else:
                        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 2)
                        cv2.putText(img, "Unknown Face", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                else:
                    print(f"No student found with ID: {id}")
                    cv2.putText(img, "Unknown ID", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                
                cursor.close()
                conn.close()
                
            except mysql.connector.Error as err:
                print(f"Database Error: {err}")
                cv2.putText(img, "Database Error", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        
        # Display the resulting frame
        cv2.imshow('Face Recognition Test', img)
        
        # Break loop on ESC key
        key = cv2.waitKey(1)
        if key == 27:  # ESC key
            break
    
    # Release resources
    video_cap.release()
    cv2.destroyAllWindows()
    print("Face recognition test completed.")

if __name__ == "__main__":
    test_face_recognition() 
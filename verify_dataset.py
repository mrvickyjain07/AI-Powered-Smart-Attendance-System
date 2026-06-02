import os
import cv2
import numpy as np
from PIL import Image

def verify_dataset():
    # Check if dataset directory exists
    if not os.path.exists("dataset"):
        print("Dataset directory not found. Create it and capture face images first.")
        return False
    
    # Check if there are images in the dataset directory
    image_paths = [os.path.join("dataset", f) for f in os.listdir("dataset") if f.endswith('.jpg')]
    
    if len(image_paths) == 0:
        print("No images found in dataset directory.")
        return False
    
    print(f"Found {len(image_paths)} images in dataset directory.")
    
    # Group images by user ID
    users = {}
    for image_path in image_paths:
        try:
            # Extract user ID from filename (format: user.{id}.{seq}.jpg)
            filename = os.path.basename(image_path)
            parts = filename.split('.')
            if len(parts) >= 3:
                user_id = parts[1]
                if user_id not in users:
                    users[user_id] = []
                users[user_id].append(image_path)
        except Exception as e:
            print(f"Error parsing filename {image_path}: {e}")
    
    print(f"Found {len(users)} unique users in dataset.")
    
    # Check each user's images
    for user_id, images in users.items():
        print(f"User {user_id}: {len(images)} images")
        
        # Check if images can be loaded and have facial features
        face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        if not os.path.exists("haarcascade_frontalface_default.xml"):
            print("Warning: haarcascade_frontalface_default.xml not found. Face detection skipped.")
            continue
            
        # Check a few random images for this user
        import random
        sample_size = min(5, len(images))
        sample_images = random.sample(images, sample_size)
        
        for img_path in sample_images:
            try:
                # Try to load and process the image
                img = Image.open(img_path).convert('L')
                img_np = np.array(img, 'uint8')
                
                # Check for faces in the image
                faces = face_cascade.detectMultiScale(img_np, 1.3, 5)
                if len(faces) == 0:
                    print(f"Warning: No face detected in {img_path}")
            except Exception as e:
                print(f"Error processing {img_path}: {e}")
    
    # Check if classifier file exists
    if os.path.exists("classifier.xml"):
        print("Classifier file found.")
    else:
        print("Classifier file not found. Train the model first.")
    
    return True

if __name__ == "__main__":
    print("Verifying face recognition dataset...")
    verify_dataset() 
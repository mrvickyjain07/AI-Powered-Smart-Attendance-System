from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np
from datetime import datetime
from time import strftime


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.title("WIT Face Recognition System")
        self.root.geometry("1920x1080+0+0")
        self.root.wm_iconbitmap("new_face_recognition.ico")
        
        # Get screen dimensions
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        
        # Configure window to use full screen and be resizable
        self.root.geometry(f"{self.screen_width}x{self.screen_height}+0+0")
        self.root.resizable(True, True)
        
        # Set window icon
        try:
            self.root.wm_iconbitmap("face.ico")
        except Exception as e:
            print(f"Error setting icon: {e}")

        # Set background image
        try:
            img_bg = Image.open("images/bg1t.jpg")
            img_bg = img_bg.resize((self.screen_width, self.screen_height))
            self.photoimg_bg = ImageTk.PhotoImage(img_bg)
            
            bg_label = Label(self.root, image=self.photoimg_bg)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except FileNotFoundError:
            # Create a plain background if image is missing
            bg_label = Label(self.root, bg="white")  # or any other color you prefer
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Navigation
        img = Image.open("images/stunav.png")
        img = img.resize((self.screen_width, 166))
        self.photoimg = ImageTk.PhotoImage(img)
        self.bg_label = Label(self.root, image=self.photoimg)
        self.bg_label.place(x=0, y=0, relwidth=1)

        # Title
        title_label = Label(self.root, text="FACE RECOGNITION SYSTEM", font=("times new roman", 30, "bold"), bg="black", fg="white")
        title_label.place(x=0, y=166, relwidth=1)


        # Add a button for Face Detection
        face_detector_btn = Button(self.root, text="Face Detector", command=self.face_recognition, font=("times new roman", 15, "bold"), bg="blue", fg="white")
        face_detector_btn.place(x=0, y=500, width=1600, height=50)

    def face_recognition(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            coords = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x+w, y+h), color, 2)
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                confidence = int(100 * (1 - predict/300))

                conn = mysql.connector.connect(host="localhost", username="root", password="Sachita@3112", database="face_recognition")
                cursor = conn.cursor()

                cursor.execute("SELECT Sudent_Name,Roll_No, Department FROM students WHERE id="+str(id))
                result = cursor.fetchone()
                if result:
                    name, roll, dep = result
                    if confidence > 60:
                        cv2.putText(img, f"Name: {name}", (x, y-55), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
                        cv2.putText(img, f"Roll: {roll}", (x, y-30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
                        cv2.putText(img, f"Dep: {dep}", (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
                        self.mark_attendance(id, roll, name, dep)
                coords = [x, y, w, h]

            return coords

        def recognize(img, clf, faceCascade):
            coords = draw_boundary(img, faceCascade, 1.1, 5, (255, 0, 0), "Face", clf)
            return img

        faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome to Face Recognition", img)

            if cv2.waitKey(1) == 13:
                break

        video_cap.release()
        cv2.destroyAllWindows()



        


# Attendance System=====>
    def mark_attendance(self,i,r,n,d):
       with open("attendance_record.csv", "r+", newline="\n") as f:
           my_data_list = f.readlines()
           name_list = []
           for line in my_data_list:
               entry = line.split((","))
               name_list.append(entry[0])
           if ((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list)):
               now = datetime.now()
               d1=now.strftime("%d/%m/%Y")
               dtString = now.strftime("%H:%M:%S")
               f.writelines(f"\n{i},{r},{n},{d},{d1},{dtString},Present")


















if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()

from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np


class Train:
    def __init__(self, root):
        self.root = root
        self.root.title("WIT Face Recognition System")
        
        # Get screen dimensions
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        
        # Configure window to use full screen and be resizable
        self.root.geometry(f"{self.screen_width}x{self.screen_height}+0+0")
        self.root.resizable(True, True)
        
        # Set window icon
        try:
            self.root.wm_iconbitmap("E:/Project/icon.ico")
        except:
            pass

        # Set window icon
        self.root.wm_iconbitmap("new_face_recognition.ico")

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
        title_label = Label(self.root, text="TRAIN DATA SET", font=("times new roman", 30, "bold"), bg="black", fg="white")
        title_label.place(x=0, y=166, relwidth=1)

        # Train Buttons Container Frame
        # Create a canvas for rounded corners
        canvas = Canvas(self.root, bg='black', highlightthickness=0)
        canvas.place(x=50, y=300, width=self.screen_width-100, height=400)

        # Create rounded rectangle
        radius = 20
        canvas.create_rectangle(radius, 0, 
                              self.screen_width-100-radius, 400,
                              fill='black', outline='black')
        canvas.create_rectangle(0, radius,
                              self.screen_width-100, 400-radius, 
                              fill='black', outline='black')
        
        # Create rounded corners
        canvas.create_arc(0, 0, radius*2, radius*2,
                         start=90, extent=90, fill='black', outline='black')
        canvas.create_arc(self.screen_width-100-radius*2, 0, 
                         self.screen_width-100, radius*2,
                         start=0, extent=90, fill='black', outline='black')
        canvas.create_arc(0, 400-radius*2, radius*2, 400,
                         start=180, extent=90, fill='black', outline='black')
        canvas.create_arc(self.screen_width-100-radius*2, 400-radius*2,
                         self.screen_width-100, 400,
                         start=270, extent=90, fill='black', outline='black')

        # Create frame inside canvas
        buttons_frame = Frame(canvas, bg='black')
        buttons_frame.place(relx=0.5, rely=0.5, anchor='center', relwidth=0.95, relheight=0.95)

        # Start Button
        img1 = Image.open("images/Start.png")
        img1 = img1.convert("RGBA")
        datas1 = img1.getdata()
        
        newData1 = []
        for item in datas1:
            if item[0] == 255 and item[1] == 255 and item[2] == 255:  # white background
                newData1.append((255, 255, 255, 0))  # transparent
            else:
                newData1.append(item)
                
        img1.putdata(newData1)
        
        img2 = Image.open("images/Stop.png")
        img2 = img2.convert("RGBA") 
        datas2 = img2.getdata()
        
        newData2 = []
        for item in datas2:
            if item[0] == 255 and item[1] == 255 and item[2] == 255:  # white background
                newData2.append((255, 255, 255, 0))  # transparent
            else:
                newData2.append(item)
                
        img2.putdata(newData2)

        # Start Button
        img1 = Image.open("images/Start.png")
        img1 = img1.resize((400, 400))
        self.photoimg1 = ImageTk.PhotoImage(img1)
        self.start_button = Label(buttons_frame, image=self.photoimg1, cursor="hand2",bg="black")
        self.start_button.place(relx=0.3, rely=0, anchor="n")
        self.start_button.bind('<Button-1>', lambda e: self.train_classifier())

        # Stop Button  
        img2 = Image.open("images/Stop.png")
        img2 = img2.resize((520, 390))
        self.photoimg2 = ImageTk.PhotoImage(img2)
        self.stop_button = Label(buttons_frame, image=self.photoimg2, cursor="hand2",bg="black")
        self.stop_button.place(relx=0.7, rely=0, anchor="n")
        self.stop_button.bind('<Button-1>', lambda e: self.stop_training())

        # Training status flag
        self.is_training = False
        self.stop_button_enabled = False

    def train_classifier(self):
        if not self.is_training:
            self.is_training = True
            self.stop_button_enabled = True
            
            try:
                data_dir = "dataset"
                if not os.path.exists(data_dir):
                    messagebox.showerror("Error", "Dataset directory not found!")
                    return
                    
                path = [os.path.join(data_dir, f) for f in os.listdir(data_dir)]
                if not path:
                    messagebox.showerror("Error", "No images found in dataset directory!")
                    return
                    
                faces = []
                ids = []

                for image in path:
                    if not self.is_training:
                        messagebox.showinfo("Stopped", "Training process stopped!")
                        break
                        
                    try:
                        img = Image.open(image).convert('L')  # Convert to grayscale
                        img = img.resize((640, 640))  # Increased resolution
                        img_numpy = np.array(img, 'uint8')
                        
                        # Extract ID from filename
                        id = int(os.path.split(image)[1].split('.')[1])
                        
                        # Detect face in the image
                        face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                        faces_detected = face_cascade.detectMultiScale(
                            img_numpy, 
                            scaleFactor=1.3,
                            minNeighbors=5,
                            minSize=(30, 30)
                        )
                        
                        if len(faces_detected) > 0:
                            for (x,y,w,h) in faces_detected:
                                face = img_numpy[y:y+h, x:x+w]
                                faces.append(face)
                                ids.append(id)
                                cv2.imshow("Training", face)
                                cv2.waitKey(1)
                        else:
                            print(f"No face detected in {image}")
                            
                    except Exception as e:
                        print(f"Error processing image {image}: {str(e)}")
                        continue

                    # Update the GUI
                    self.root.update()

                if self.is_training and faces:
                    ids = np.array(ids)
                    
                    # Create and train the LBPH face recognizer with parameters
                    clf = cv2.face.LBPHFaceRecognizer_create(
                        radius=2,
                        neighbors=8,
                        grid_x=8,
                        grid_y=8,
                        threshold=100
                    )
                    clf.train(faces, ids)
                    clf.write("classifier.xml")
                    
                    cv2.destroyAllWindows()
                    messagebox.showinfo("Success", f"Training completed successfully!\nTotal faces trained: {len(faces)}")
                else:
                    messagebox.showwarning("Warning", "No faces were detected in the dataset!")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error during training: {str(e)}")
            
            finally:
                cv2.destroyAllWindows()
                self.is_training = False
                self.stop_button_enabled = False

    def stop_training(self):
        if self.stop_button_enabled:
            self.is_training = False
            self.stop_button_enabled = False


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
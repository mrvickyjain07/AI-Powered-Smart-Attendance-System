from tkinter import *
from tkinter import ttk
from tkinter.messagebox import askyesno
from PIL import Image, ImageTk
from student import Student
from train import Train
from face_recognition import Face_Recognition
import os
from attendance import Attendance
from devloper import Developer
from helpdesk import HelpDesk
from login import FacultyLoginSystem

class face_recognization_system:
    def __init__(self, root):
        self.root = root
        self.root.title("WIT Face Recognition System")
        self.root.geometry("1920x1080+0+0")

        try:
            self.root.wm_iconbitmap("new_face_recognition.ico")
        except Exception as e:
            print(f"Error setting icon: {e}")

        #Navigation
        img=Image.open("images/nav.png")
        img=img.resize((1920,166))
        self.photoimg=ImageTk.PhotoImage(img)
        self.bg_label=Label(self.root,image=self.photoimg).place(x=0,y=0,relwidth=1)

        
      
        #baground image
        img=Image.open("images/ima.jpg")
        img3=img.resize((1920,906))
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        bg_img=self.bg_label=Label(self.root,image=self.photoimg3).place(x=0,y=167,width=1920,height=720)

        #button1
                
        img4=Image.open("images/img7.jpg")
        img4=img4.resize((220,220))
        self.photoimg4=ImageTk.PhotoImage(img4)
        
        b1=Button(bg_img, image=self.photoimg4, text="Student Details",command=self.student_details, cursor="hand2", compound="top", font=("times new roman",15,"bold"),fg="white",bg='black')
        b1.place(x=200,y=250,width=220,height=250)

       
        #button3
                
        img6=Image.open("images/img1.jpg")
        img6=img6.resize((220,220))
        self.photoimg6=ImageTk.PhotoImage(img6)
        
        b3=Button(bg_img, image=self.photoimg6, text="Attendance", command=self.attendance, cursor="hand2", compound="top", font=("times new roman",15,"bold"),fg="white",bg='black')
        b3.place(x=500,y=250,width=220,height=250)
        
        #button4
                
        img7=Image.open("images/img4.jpg")
        img7=img7.resize((220,220))
        self.photoimg7=ImageTk.PhotoImage(img7)
        
        b4=Button(bg_img, image=self.photoimg7, text="Help Desk", cursor="hand2",command=self.help_desk, compound="top", font=("times new roman",15,"bold",),fg="white",bg='black')
        b4.place(x=800,y=250,width=220,height=250)
        
        #button5
                
        img8=Image.open("images/train.jpg")
        img8=img8.resize((220,220))
        self.photoimg8=ImageTk.PhotoImage(img8)
        
        b5=Button(bg_img, image=self.photoimg8, text="Train Data", command=self.train_data, cursor="hand2", compound="top", font=("times new roman",15,"bold"),fg="white",bg='black')
        b5.place(x=1100,y=250,width=220,height=250)
         #button2
        
        img12=Image.open("images/detect.jpg")
        img12=img12.resize((220,220))
        self.photoimg12=ImageTk.PhotoImage(img12)
        
        b9=Button(bg_img, image=self.photoimg12, text="Face Detector", command=self.face_data, cursor="hand2", compound="top", font=("times new roman",15,"bold"),fg="white",bg='black')
        b9.place(x=500,y=550,width=220,height=250)
        
        #button6
                
        img9=Image.open("images/dataset.png")
        img9=img9.resize((220,220))
        self.photoimg9=ImageTk.PhotoImage(img9)
        
        b6=Button(bg_img, image=self.photoimg9, text="DataSet", cursor="hand2",command=self.open_img, compound="top", font=("times new roman",15,"bold"),fg="white",bg='black')
        b6.place(x=200,y=550,width=220,height=250)
        
        #button7
                
        img10=Image.open("images/dev.jpg")
        img10=img10.resize((220,220))
        self.photoimg10=ImageTk.PhotoImage(img10)
        
        b7=Button(bg_img, image=self.photoimg10, text="Devloper", cursor="hand2", command=self.devloper, compound="top", font=("times new roman",15,"bold"),fg="white",bg='black')
        b7.place(x=800,y=550,width=220,height=250)

        #button8
        img11=Image.open("images/images.png")
        img11=img11.resize((220,220))
        self.photoimg11=ImageTk.PhotoImage(img11)
        
        b8=Button(bg_img, image=self.photoimg11, text="Exit", cursor="hand2", command=self.exit, compound="top", font=("times new roman",15,"bold"),fg="white",bg='black')
        b8.place(x=1100,y=550,width=220,height=250)
        
        # Add hover bindings to all buttons
        self.add_hover_effects(b1)
        self.add_hover_effects(b3)
        self.add_hover_effects(b4)
        self.add_hover_effects(b5)
        self.add_hover_effects(b6)
        self.add_hover_effects(b7)
        self.add_hover_effects(b8)
        self.add_hover_effects(b9)

    def add_hover_effects(self, button):
        """Add smooth hover animation to buttons"""
        button.bind("<Enter>", lambda e: self.on_hover_enter(button))
        button.bind("<Leave>", lambda e: self.on_hover_leave(button))

    def on_hover_enter(self, button):
        """Smooth transition to hover color"""
        self.animate_color(button, 'black', '#2C3E50', steps=10)

    def on_hover_leave(self, button):
        """Smooth transition back to original color"""
        self.animate_color(button, '#2C3E50', 'black', steps=10)

    def animate_color(self, button, start_color, end_color, steps=10):
        """Animate color transition"""
        from colour import Color
        
        # Create color gradient
        start = Color(start_color)
        end = Color(end_color)
        colors = list(start.range_to(end, steps))
        
        def update_color(index):
            if index < len(colors):
                button.configure(bg=colors[index].hex)
                self.root.after(20, lambda: update_color(index + 1))
        
        update_color(0)

    def student_details(self):
        """Open student details with fade effect"""
        self.new_window = Toplevel(self.root)
        self.new_window.geometry(self.root.geometry())  # Match main window size
        
        # Start fully transparent
        self.new_window.attributes('-alpha', 0.0)
        
        # Create student window content
        self.app = Student(self.new_window)
        
        # Animate fade in
        self.fade_in_window(self.new_window)

    def fade_in_window(self, window, alpha=0.0):
        """Fade in animation for new windows"""
        if alpha < 1.0:
            alpha += 0.1
            window.attributes('-alpha', alpha)
            self.root.after(50, lambda: self.fade_in_window(window, alpha))
    
    def open_img(self):
        os.startfile("dataset")


# Function Button=======>
    def student_details(self):
        """Open student details window"""
        self.new_window = Toplevel(self.root)
        self.new_window.geometry(self.root.geometry())  # Match main window size
        self.app = Student(self.new_window)

    def train_data(self):
        """Open train data window"""
        self.new_window = Toplevel(self.root)
        self.new_window.geometry(self.root.geometry())  # Match main window size
        self.app = Train(self.new_window)
        

    def face_data(self):
        """Open face recognition window"""
        self.new_window = Toplevel(self.root)
        self.new_window.geometry(self.root.geometry())  # Match main window size
        self.app = Face_Recognition(self.new_window)


    def attendance(self):
        """Open attendance window"""
        self.new_window = Toplevel(self.root)
        self.new_window.geometry(self.root.geometry())  # Match main window size
        self.app = Attendance(self.new_window)

    def devloper(self):
        """Open developer window"""
        self.new_window = Toplevel(self.root)
        self.new_window.geometry(self.root.geometry())  # Match main window size
        self.app = Developer(self.new_window)

    def help_desk(self):
        """Open help desk window"""
        self.new_window = Toplevel(self.root)
        self.new_window.geometry(self.root.geometry())  # Match main window size
        self.app = HelpDesk(self.new_window)
    def exit(self):
        """Exit application"""
        self.exi=askyesno("Exit", "Are you sure you want to exit?",parent=self.root)
        if self.exi > 0:
            self.root.destroy()

if __name__ == "__main__":
    root = Tk()
    obj = face_recognization_system(root)
    root.mainloop()
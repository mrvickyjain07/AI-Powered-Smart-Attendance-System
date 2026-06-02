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
import csv
from tkinter import filedialog



mydata=[]

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.title("WIT Face Recognition System")
        self.root.geometry("1920x1080+0+0")
        
        # Get screen dimensions
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        
        # Configure window to use full screen and be resizable
        self.root.resizable(True, True)
        
        # Set window icon
        try:
            self.root.wm_iconbitmap("face.ico")
        except Exception as e:
            print(f"Error setting icon: {e}")
        
        # Set window icon
        self.root.wm_iconbitmap("new_face_recognition.ico")
        
        # Navigation
        img = Image.open("images/stunav.png")
        img = img.resize((self.screen_width, 166))
        self.photoimg = ImageTk.PhotoImage(img)
        self.bg_label = Label(self.root, image=self.photoimg)
        self.bg_label.place(x=0, y=0, relwidth=1)

        # Textvariable
        self.var_attendanceid = StringVar()
        self.var_name = StringVar()
        self.var_date = StringVar()
        self.var_time = StringVar()
        self.var_rollno = StringVar()
        self.var_department = StringVar()
        self.var_attendance_status = StringVar()

        # Title
        title_label = Label(self.root, text="ATTENDANCE SYSTEM", font=("times new roman", 30, "bold"), bg="black", fg="white")
        title_label.place(x=0, y=166, relwidth=1)

        # Main Frame  nav_height = 166
        nav_height = 166
        main_frame_height = self.screen_height - nav_height - 20
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=10, y=nav_height + 10, width=self.screen_width - 20, height=main_frame_height)

    # Left Frame - using fixed width/height instead of relative positioning
        left_width = int(self.screen_width * 0.48)
        Left_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="Student Attendance Record", font=("times new roman", 12, "bold"), bg="white")
        Left_frame.place(x=5, y=5, width=left_width - 10, height=main_frame_height - 10)

        # Left frame image
        img_left = Image.open("images/course.jpg")
        img_left = img_left.resize((left_width - 20, 100))
        self.photoimg_left = ImageTk.PhotoImage(img_left)
        left_img_label = Label(Left_frame, image=self.photoimg_left)
        left_img_label.place(x=0, y=0, relwidth=1, height=100)


        
        left_frame = Frame(Left_frame, bd=2, relief=RIDGE, bg="white")
        left_frame.place(x=1, y=135, width=720, height=380)

        # Label and Entry
        # attendance ID
        label_0 = Label(left_frame, text="AttendanceId", font=("times new roman", 13, "bold"), bg="white")
        label_0.grid(row=0, column=0, padx=10, pady=10)

        label_1 = ttk.Entry(left_frame,width=17, textvariable=self.var_attendanceid, font=("times new roman", 13, "bold"))
        label_1.grid(row=0, column=1, padx=10, pady=10)

        # name
        label_2 = Label(left_frame, text="Name", font=("times new roman", 13, "bold"), bg="white")
        label_2.grid(row=1, column = 0, padx=10, pady=10)

        label_3 = ttk.Entry(left_frame,width=17, textvariable=self.var_name, font=("times new roman", 13, "bold"))
        label_3.grid(row=1, column=1, padx=10, pady=10)

        # date
        label_4 = Label(left_frame, text="Date", font=("times new roman", 13, "bold"), bg="white")
        label_4.grid(row=2, column=0, padx=10, pady=10)

        label_5 = ttk.Entry(left_frame,width=17, textvariable=self.var_date, font=("times new roman", 13, "bold"))
        label_5.grid(row=2, column=1, padx=10, pady=10)
        # time
        label_6 = Label(left_frame, text="Time", font=("times new roman", 13, "bold"), bg="white")
        label_6.grid(row=3, column=0, padx=10, pady=10)

        label_7 = ttk.Entry(left_frame,width=17, textvariable=self.var_time, font=("times new roman", 13, "bold"))
        label_7.grid(row=3, column=1, padx=10, pady=10)

        # rollno
        label_8 = Label(left_frame, text="RollNo", font=("times new roman", 13, "bold"), bg="white")
        label_8.grid(row=0, column=2, padx=10, pady=10)

        label_9 = ttk.Entry(left_frame,width=17, textvariable=self.var_rollno, font=("times new roman", 13, "bold"))
        label_9.grid(row=0, column=3, padx=10, pady=10)

        # Department
        label_10 = Label(left_frame, text="Department", font=("times new roman", 13, "bold"), bg="white")
        label_10.grid(row=1, column=2, padx=10, pady=10)

        label_11 = ttk.Entry(left_frame,width=17, textvariable=self.var_department, font=("times new roman", 13, "bold"))
        label_11.grid(row=1, column=3, padx=10, pady=10)

        # Attendance Status
        label_12 = Label(left_frame, text="Attendance Status", font=("times new roman", 13, "bold"), bg="white")
        label_12.grid(row=2, column=2, padx=10, pady=10)

        label_13 = ttk.Combobox(left_frame,width=17, textvariable=self.var_attendance_status,font=("times new roman", 13, "bold"),state="readonly")
        label_13["values"] = ("Select Status", "Present", "Absent")
        label_13.current(0)
        label_13.grid(row=2, column=3, padx=10, pady=10)


        # Add Button
        save_button = Button(left_frame, text="Import csv",command=self.import_csv, font=("times new roman", 13, "bold"), bg="green", fg="white", width=14)
        save_button.grid(row=7, column=0, padx=10, pady=25)  

        # Clear Button
        clear_button = Button(left_frame, text="Export csv", command=self.export_csv, font=("times new roman", 13, "bold"), bg="blue", fg="white", width=14)
        clear_button.grid(row=7, column=1, padx=10, pady=25)

        # Update Button
        update_button = Button(left_frame, text="Update",command=self.update_data, font=("times new roman", 13, "bold"), bg="black", fg="white", width=14)
        update_button.grid(row=7, column=2, padx=10, pady=25)

        # Delete Button
        delete_button = Button(left_frame, text="Reset",command=self.reset_data, font=("times new roman", 13, "bold"), bg="black", fg="white", width=14)
        delete_button.grid(row=7, column=3, padx=10, pady=25)

        # Right Frame - using fixed positioning
        right_width = int(self.screen_width * 0.48)
        right_x = left_width + 5
        Right_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="Attendance Details", font=("times new roman", 12, "bold"), bg="white")
        Right_frame.place(x=right_x, y=5, width=right_width - 10, height=main_frame_height - 10)


    # Right frame image
        img_right = Image.open("images/right.png")
        img_right = img_right.resize((right_width - 20, 100))
        self.photoimg_right = ImageTk.PhotoImage(img_right)
        right_img_label = Label(Right_frame, image=self.photoimg_right)
        right_img_label.place(x=0, y=0, relwidth=1, height=100)


# ====Scrollbar====
        scroll_y = Scrollbar(Right_frame, orient=VERTICAL)
        scroll_x = Scrollbar(Right_frame, orient=HORIZONTAL)
        self.tree = ttk.Treeview(Right_frame, columns=("AttendanceId", "Name", "Date", "Time", "RollNo", "Department", "Attendance Status"), show="headings", yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)

        # Set scrollbar to Right Frame
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)        
        
        # Set scrollbar to Treeview
        self.tree.heading("AttendanceId", text="AttendanceId")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Time", text="Time")
        self.tree.heading("RollNo", text="RollNo")
        self.tree.heading("Department", text="Department")
        self.tree.heading("Attendance Status", text="Attendance Status")

        self.tree["show"] = "headings"
        # self.tree.column("AttendanceId", width=100)
        # self.tree.column("Name", width=100)
        # self.tree.column("Date", width=100)
        # self.tree.column("Time", width=100)
        # self.tree.column("RollNo", width=100)
        # self.tree.column("Department", width=100)
        # self.tree.column("Attendance Status", width=100)

        self.tree.pack(fill=BOTH, expand=1)
        self.tree.bind("<ButtonRelease-1>", self.get_cursor)

# ====Attendance Details====
    def fetch_data(self,rows):
        self.tree.delete(*self.tree.get_children())
        for i in rows:
            self.tree.insert("", END, values=i)

    def import_csv(self):
        global mydata
        mydata.clear()
        filename = filedialog.askopenfilename(initialdir=os.getcwd(), title="Select CSV File", filetypes=(("CSV files", "*.csv"), ("All files", "*.*")))
        if not filename:  # Check if filename is empty
            messagebox.showerror("Error", "No file selected", parent=self.root)
            return
        try:
            with open(filename) as file:
                reader = csv.reader(file, delimiter=",")
                for i in reader:
                    mydata.writerow(i)
                self.fetch_data(mydata)
        except Exception as e:
            messagebox.showerror("Error", f"Error reading file: {str(e)}", parent=self.root)

    def export_csv(self):
       try:
           if len(mydata) < 0:
               messagebox.showerror("Error", "No data to export",parent=self.root)
               return False
           else:
               filename = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV File", filetypes=(("CSV files", "*.csv"), ("All files", "*.*")))
               with open(filename, mode="w", newline="") as file:
                   writer = csv.writer(file, delimiter=",")
                   for i in mydata:
                       writer.writerow(i)
               messagebox.showinfo("Success", "CSV file exported successfully",parent=self.root)
       except Exception as e:
           messagebox.showerror("Error", f"Error exporting CSV: {e}",parent=self.root)


# ====Update====
    def get_cursor(self):
        cursor = self.tree.focus()
        content = self.tree.item(cursor)
        values = content["values"]
        self.var_attendanceid.set(values[0])
        self.var_name.set(values[1])
        self.var_date.set(values[2])
        self.var_time.set(values[3])
        self.var_rollno.set(values[4])
        self.var_department.set(values[5])
        self.var_attendance_status.set(values[6])
        

# reset data====>
    def reset_data(self):
        self.var_attendanceid.set("")
        self.var_name.set("")
        self.var_date.set("")
        self.var_time.set("")
        self.var_rollno.set("")
        self.var_department.set("")
        self.var_attendance_status.set("")

        

# ====Update====
    def update_data(self):
        if self.var_attendanceid.get() == "" or self.var_name.get() == "" or self.var_date.get() == "" or self.var_time.get() == "" or self.var_rollno.get() == "" or self.var_department.get() == "" or self.var_attendance_status.get() == "":
            messagebox.showerror("Error", "All fields are required",parent=self.root)
            return False
        else:
            messagebox.showinfo("Success", "Data updated successfully",parent=self.root)



if __name__ == "__main__":
    root = Tk()
    app = Attendance(root)
    root.mainloop()

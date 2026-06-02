from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os


class Student:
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
            self.root.wm_iconbitmap("new_face_recognition.ico")
        except Exception as e:
            print(f"Error setting icon: {e}")

        # ======== Variables =================================
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_sem = StringVar()
        self.var_id = StringVar()
        self.var_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_contact = StringVar()
        self.var_address = StringVar()
        self.var_email = StringVar()
        self.var_teacher = StringVar()
        self.var_radio1 = StringVar()
        self.var_search_by = StringVar()
        self.var_search_text = StringVar()

    # Navigation
        img = Image.open("images/nav.png")
        img = img.resize((self.screen_width, 166))
        self.photoimg = ImageTk.PhotoImage(img)
        self.bg_label = Label(self.root, image=self.photoimg)
        self.bg_label.place(x=0, y=0, relwidth=1)

        # Create a main frame with proper padding and fixed height
        nav_height = 166
        main_frame_height = self.screen_height - nav_height - 20
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=10, y=nav_height + 10, width=self.screen_width - 20, height=main_frame_height)

    # Left Frame - using fixed width/height instead of relative positioning
        left_width = int(self.screen_width * 0.48)
        Left_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="Student Details", font=("times new roman", 12, "bold"), bg="white")
        Left_frame.place(x=5, y=5, width=left_width - 10, height=main_frame_height - 10)

        # Left frame image
        img_left = Image.open("images/course.jpg")
        img_left = img_left.resize((left_width - 20, 100))
        self.photoimg_left = ImageTk.PhotoImage(img_left)
        left_img_label = Label(Left_frame, image=self.photoimg_left)
        left_img_label.place(x=0, y=0, relwidth=1, height=100)

    # Course Information
        current_course = LabelFrame(Left_frame, bd=2, relief=RIDGE, text="Current Course", font=("times new roman", 12, "bold"), bg="white")
        current_course.place(x=10, y=110, width=left_width - 30, height=120)

    # Department Information
        dep_label = Label(current_course, text="Department", font=("times new roman", 12, "bold"), bg="white")
        dep_label.grid(row=0, column=0, padx=5, pady=10, sticky=W)
        dep_combo = ttk.Combobox(current_course, textvariable=self.var_dep, font=("times new roman", 12, "bold"), width=20, state="readonly")
        dep_combo["values"] = ("Select Department", "CSE", "IT", "ENTC", "ECE", "Civil", "Mech")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=2, pady=10, sticky=W)

    # Course Information
        course_label = Label(current_course, text="Course", font=("times new roman", 12, "bold"), bg="white")
        course_label.grid(row=0, column=2, padx=5, pady=10, sticky=W)
        course_combo = ttk.Combobox(current_course, textvariable=self.var_course, font=("times new roman", 12, "bold"), width=20, state="readonly")
        course_combo["values"] = ("Select Course", "FE", "SE", "TE", "BE")
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=15, pady=10, sticky=W)

    # Year Information
        year_label = Label(current_course, text="Year", font=("times new roman", 12, "bold"), bg="white")
        year_label.grid(row=1, column=0, padx=2, pady=10, sticky=W)
        year_combo = ttk.Combobox(current_course, textvariable=self.var_year, font=("times new roman", 12, "bold"), width=17, state="readonly")
        year_combo["values"] = ("Select Year", "2021-22", "2022-23", "2023-24", "2024-25", "2025-26")
        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=2, pady=10, sticky=W)

    # Semester Information
        semester_label = Label(current_course, text="Semester", font=("times new roman", 12, "bold"), bg="white")
        semester_label.grid(row=1, column=2, padx=5, pady=10, sticky=W)
        semester_combo = ttk.Combobox(current_course, textvariable=self.var_sem, font=("times new roman", 12, "bold"), width=17, state="readonly")
        semester_combo["values"] = ("Select Semester", "Semester 1", "Semester 2", "Semester 3", "Semester 4", "Semester 5", "Semester 6", "Semester 7", "Semester 8")
        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=15, pady=10, sticky=W)

    # Student Information - adjust placement to be below course information
        student_info_y = 240  # Fixed position below course section
        student_info_height = main_frame_height - 260
        student_information = LabelFrame(Left_frame, bd=2, relief=RIDGE, text="Student Information", font=("times new roman", 12, "bold"), bg="white")
        student_information.place(x=10, y=student_info_y, width=left_width - 30, height=student_info_height)

        # Add padding for form fields to ensure visibility
        form_padding_x = 10
        form_padding_y = 10

    # Student ID
        student_id = Label(student_information, bd=2, text="Student ID:", font=("times new roman", 12, "bold"), bg="white")
        student_id.grid(row=0, column=0, padx=form_padding_x, pady=form_padding_y, sticky=W)
        student_id_entry = ttk.Entry(student_information, textvariable=self.var_id, font=("times new roman", 12, "bold"), width=18)
        student_id_entry.grid(row=0, column=1, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Student Name
        student_name = Label(student_information, bd=2, text="Student Name:", font=("times new roman", 12, "bold"), bg="white")
        student_name.grid(row=1, column=0, padx=form_padding_x, pady=form_padding_y, sticky=W)
        student_name_entry = ttk.Entry(student_information, textvariable=self.var_name, font=("times new roman", 12, "bold"), width=18)
        student_name_entry.grid(row=1, column=1, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Class Division
        class_division = Label(student_information, bd=2, text="Class Division:", font=("times new roman", 12, "bold"), bg="white")
        class_division.grid(row=2, column=0, padx=form_padding_x, pady=form_padding_y, sticky=W)
        class_division_entry = ttk.Combobox(student_information, textvariable=self.var_div, font=("times new roman", 12, "bold"), width=16, state="readonly")
        class_division_entry["values"] = ("Select Division", "A", "B")
        class_division_entry.current(0)
        class_division_entry.grid(row=2, column=1, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Roll Number
        roll_number = Label(student_information, bd=2, text="Roll Number:", font=("times new roman", 12, "bold"), bg="white")
        roll_number.grid(row=3, column=0, padx=form_padding_x, pady=form_padding_y, sticky=W)
        roll_number_entry = ttk.Entry(student_information, textvariable=self.var_roll, font=("times new roman", 12, "bold"), width=18)
        roll_number_entry.grid(row=3, column=1, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Gender - placed in right column
        gender = Label(student_information, bd=2, text="Gender:", font=("times new roman", 12, "bold"), bg="white")
        gender.grid(row=1, column=2, padx=form_padding_x, pady=form_padding_y, sticky=W)
        gender_combo = ttk.Combobox(student_information, textvariable=self.var_gender, font=("times new roman", 12, "bold"), width=16, state="readonly")
        gender_combo["values"] = ("Select Gender", "Male", "Female", "Other")
        gender_combo.current(0)
        gender_combo.grid(row=1, column=3, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # DOB - placed in right column
        dob = Label(student_information, bd=2, text="DOB:", font=("times new roman", 12, "bold"), bg="white")
        dob.grid(row=0, column=2, padx=form_padding_x, pady=form_padding_y, sticky=W)
        dob_entry = ttk.Entry(student_information, textvariable=self.var_dob, font=("times new roman", 12, "bold"), width=18)
        dob_entry.grid(row=0, column=3, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Email - placed in right column
        email = Label(student_information, bd=2, text="Email:", font=("times new roman", 12, "bold"), bg="white")
        email.grid(row=2, column=2, padx=form_padding_x, pady=form_padding_y, sticky=W)
        email_entry = ttk.Entry(student_information, textvariable=self.var_email, font=("times new roman", 12, "bold"), width=18)
        email_entry.grid(row=2, column=3, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Contact Number - placed in right column
        contact_number = Label(student_information, bd=2, text="Contact Number:", font=("times new roman", 12, "bold"), bg="white")
        contact_number.grid(row=3, column=2, padx=form_padding_x, pady=form_padding_y, sticky=W)
        contact_number_entry = ttk.Entry(student_information, textvariable=self.var_contact, font=("times new roman", 12, "bold"), width=18)
        contact_number_entry.grid(row=3, column=3, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Address
        address = Label(student_information, bd=2, text="Address:", font=("times new roman", 12, "bold"), bg="white")
        address.grid(row=4, column=0, padx=form_padding_x, pady=form_padding_y, sticky=W)
        address_entry = ttk.Entry(student_information, textvariable=self.var_address, font=("times new roman", 12, "bold"), width=18)
        address_entry.grid(row=4, column=1, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Teacher Name
        teacher_name = Label(student_information, bd=2, text="Teacher Name:", font=("times new roman", 12, "bold"), bg="white")
        teacher_name.grid(row=4, column=2, padx=form_padding_x, pady=form_padding_y, sticky=W)
        teacher_name_entry = ttk.Entry(student_information, textvariable=self.var_teacher, font=("times new roman", 12, "bold"), width=18)
        teacher_name_entry.grid(row=4, column=3, padx=form_padding_x, pady=form_padding_y, sticky=W)

    # Button frame - using fixed positioning
        btn_frame_y = int(student_info_height * 0.5)  # Changed from 0.6 to 0.5 to move up
        btn_frame = Frame(student_information, bd=2, bg="white")
        btn_frame.place(x=20, y=btn_frame_y, width=left_width - 70, height=40)
        
        # Use fixed width for buttons to ensure they're visible, keeping existing settings
        save_button = Button(btn_frame, text="Save", command=self.add_data, font=("times new roman", 12, "bold"), bg="blue", fg="white", width=16)
        save_button.grid(row=0, column=0, padx=5, pady=5, sticky=W)
        update_button = Button(btn_frame, text="Update", command=self.update_data, font=("times new roman", 12, "bold"), bg="blue", fg="white", width=16)
        update_button.grid(row=0, column=1, padx=5, pady=5, sticky=W)
        delete_button = Button(btn_frame, text="Delete", command=self.delete_data, font=("times new roman", 12, "bold"), bg="red", fg="white", width=16)
        delete_button.grid(row=0, column=2, padx=5, pady=5, sticky=W)
        reset_button = Button(btn_frame, text="Reset", command=self.reset_data, font=("times new roman", 12, "bold"), bg="red", fg="white", width=16)
        reset_button.grid(row=0, column=3, padx=5, pady=5, sticky=W)

    # Radio Buttons - using fixed positioning below the buttons
        radio_frame = Frame(student_information, bg="white")
        radio_frame.place(x=20, y=btn_frame_y + 45, width=left_width - 70, height=40)  # Changed from +50 to +45
        
        # Set default value to empty or None so nothing is selected by default
        self.var_radio1.set('')

        # Create radio buttons
        radiobtn1 = ttk.Radiobutton(radio_frame, variable=self.var_radio1, text="Take Photo Sample", value="Yes")
        radiobtn1.grid(row=0, column=0, padx=10, pady=5)

        radiobtn2 = ttk.Radiobutton(radio_frame, variable=self.var_radio1, text="No Photo Sample", value="No")
        radiobtn2.grid(row=0, column=1, padx=10, pady=5)

        update_dataset_button = Button(radio_frame, text="Update Dataset", command=self.generate_dataset, font=("times new roman", 12, "bold"), bg="green", fg="white", width=17)
        update_dataset_button.grid(row=0, column=2, padx=10, pady=5, sticky=W)

    # Right Frame - using fixed positioning
        right_width = int(self.screen_width * 0.48)
        right_x = left_width + 5
        Right_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="Student Details", font=("times new roman", 12, "bold"), bg="white")
        Right_frame.place(x=right_x, y=5, width=right_width - 10, height=main_frame_height - 10)

    # Right frame image
        img_right = Image.open("images/right.png")
        img_right = img_right.resize((right_width - 20, 100))
        self.photoimg_right = ImageTk.PhotoImage(img_right)
        right_img_label = Label(Right_frame, image=self.photoimg_right)
        right_img_label.place(x=0, y=0, relwidth=1, height=100)

    # Search Frame - using fixed positioning
        search_frame = LabelFrame(Right_frame, bd=2, relief=RIDGE, text="Search System", font=("times new roman", 12, "bold"), bg="white")
        search_frame.place(x=10, y=110, width=right_width - 30, height=70)
        
        search_label = Label(search_frame, text="Search By:", font=("times new roman", 12, "bold"))
        search_label.grid(row=0, column=0, padx=8, pady=10, sticky=W)
        
        search_combo = ttk.Combobox(search_frame, textvariable=self.var_search_by, font=("times new roman", 12, "bold"), width=15, state="readonly")
        search_combo["values"] = ("Select", "Roll_No", "Contact_No", "Student_Id", "Student_Name")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=5, pady=10, sticky=W)
        
        search_entry = ttk.Entry(search_frame, textvariable=self.var_search_text, font=("times new roman", 12, "bold"))
        search_entry.grid(row=0, column=2, padx=5, pady=10, sticky=W)
        
        search_button = Button(search_frame, text="Search", command=self.search_data, font=("times new roman", 12, "bold"), bg="blue", fg="white", width=10)
        search_button.grid(row=0, column=3, padx=8, pady=5, sticky=W)
        
        show_all_button = Button(search_frame, text="Show All", command=self.fetch_student, font=("times new roman", 12, "bold"), bg="blue", fg="white", width=10)
        show_all_button.grid(row=0, column=4, padx=8, pady=5, sticky=W)

    # Table Frame - using fixed positioning
        table_height = main_frame_height - 215
        table_frame = Frame(Right_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=10, y=185, width=right_width - 30, height=table_height)

        # Create scrollbars
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        # Create Treeview with scrollbars
        self.student_table = ttk.Treeview(
            table_frame,
            columns=("dep", "course", "year", "sem", "id", "name", "division", "roll", "gender", "dob", "email", "phone", "address", "teacher", "photo"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        # First pack the table
        self.student_table.pack(side=LEFT, fill=BOTH, expand=1)

        # Then pack the scrollbars
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)

        # Configure scrollbar commands
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        # Show headings
        self.student_table["show"] = "headings"

        # Configure column headings
        self.student_table.heading("dep", text="Department")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="Semester")
        self.student_table.heading("id", text="Student ID")
        self.student_table.heading("name", text="Student Name")
        self.student_table.heading("division", text="Division")
        self.student_table.heading("roll", text="Roll Number")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("dob", text="DOB")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("phone", text="Contact Number")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("teacher", text="Teacher")
        self.student_table.heading("photo", text="Photo Sample Status")

        # Configure column widths
        self.student_table.column("dep", width=100)
        self.student_table.column("course", width=100)
        self.student_table.column("year", width=100)
        self.student_table.column("sem", width=100)
        self.student_table.column("id", width=100)
        self.student_table.column("name", width=200)
        self.student_table.column("division", width=100)
        self.student_table.column("roll", width=100)
        self.student_table.column("gender", width=100)
        self.student_table.column("dob", width=100)
        self.student_table.column("email", width=150)
        self.student_table.column("phone", width=100)
        self.student_table.column("address", width=150)
        self.student_table.column("teacher", width=100)
        self.student_table.column("photo", width=150)

        # Bind table events
        self.student_table.bind("<ButtonRelease-1>", self.update_student)
        
        # Fetch student data from database
        self.fetch_student()
        self.var_radio1.set("")

    # =====================Functions=========================
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_sem.set("Select Semester")
        self.var_id.set("")
        self.var_name.set("")
        self.var_div.set("")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_contact.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")

    def add_data(self):
        if (self.var_dep.get() == "Select Department" or self.var_course.get() == "Select Course" or
            self.var_year.get() == "Select Year" or self.var_sem.get() == "Select Semester" or
            self.var_id.get() == "" or self.var_name.get() == "" or self.var_div.get() == "Select Division" or
            self.var_roll.get() == "" or self.var_gender.get() == "Select Gender" or self.var_dob.get() == "" or
            self.var_email.get() == "" or self.var_contact.get() == "" or self.var_address.get() == "" or
            self.var_teacher.get() == ""):
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                # Validate Student ID
                try:
                    student_id = int(self.var_id.get())
                    if student_id <= 0:
                        raise ValueError("Student ID must be a positive number")
                except ValueError as e:
                    messagebox.showerror("Error", "Student ID must be a valid positive number", parent=self.root)
                    return

                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="Sachita@3112",
                    database="face_recognizer"
                )
                    
                cursor = conn.cursor()
                
                # Check if ID already exists
                cursor.execute("SELECT * FROM student WHERE Student_Id = %s", (student_id,))
                if cursor.fetchone():
                    messagebox.showerror("Error", "Student ID already exists", parent=self.root)
                    conn.close()
                    return

                cursor.execute("INSERT INTO student (Dep, course, year, semester, Student_Id, Student_Name, class_div, Roll_No, gender, dob, email, phone, address, teacher, photoSample) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_sem.get(),
                        self.var_id.get(),
                        self.var_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_contact.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get()
                    ))
                conn.commit()
                self.fetch_student()
                conn.close()
                messagebox.showinfo("Success", "Student details have been added successfully", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def update_student(self, event=""):
        student_focus = self.student_table.focus()
        content = self.student_table.item(student_focus)
        values = content["values"]
        
        if values:  # Check if values exist
            try:
                # Map values to form fields based on database column order
                self.var_dep.set(values[0])
                self.var_course.set(values[1])
                self.var_year.set(values[2])
                self.var_sem.set(values[3])
                self.var_id.set(values[4])
                self.var_name.set(values[5])
                self.var_div.set(values[6])
                self.var_roll.set(values[7])
                self.var_gender.set(values[8])
                self.var_dob.set(values[9])
                self.var_email.set(values[10])
                self.var_contact.set(values[11])
                self.var_address.set(values[12])
                self.var_teacher.set(values[13])
                self.var_radio1.set(values[14])
            except IndexError:
                messagebox.showerror("Error", "Failed to map student details. The data structure may be incorrect.", parent=self.root)
        else:
            messagebox.showerror("Error", "No student selected", parent=self.root)

    def update_data(self):
        if (self.var_dep.get() == "Select Department" or self.var_course.get() == "Select Course" or 
            self.var_year.get() == "Select Year" or self.var_sem.get() == "Select Semester" or 
            self.var_id.get() == "" or self.var_name.get() == "" or self.var_div.get() == "" or 
            self.var_roll.get() == "" or self.var_gender.get() == "" or self.var_dob.get() == "" or 
            self.var_contact.get() == "" or self.var_address.get() == "" or self.var_email.get() == "" or 
            self.var_teacher.get() == "" or self.var_radio1.get() == ""):
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                Update = messagebox.askyesno("Update", "Do you want to update this student details?", parent=self.root)
                if Update > 0:
                    conn = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="Sachita@3112",
                        database="face_recognizer"
                    )
                        
                    cursor = conn.cursor()
                    cursor.execute("""UPDATE student SET Dep=%s, course=%s, year=%s, semester=%s, Student_Id=%s, Student_Name=%s, class_div=%s, Roll_No=%s, gender=%s, dob=%s, email=%s, phone=%s, address=%s, teacher=%s, photoSample=%s 
                                      WHERE Student_Id=%s""",
                                   (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_sem.get(), 
                                    self.var_id.get(), self.var_name.get(), self.var_div.get(), self.var_roll.get(), 
                                    self.var_gender.get(), self.var_dob.get(), self.var_email.get(), self.var_contact.get(), 
                                    self.var_address.get(), self.var_teacher.get(), self.var_radio1.get(), self.var_id.get()))
                    conn.commit()
                    self.fetch_student()
                    conn.close()
                    messagebox.showinfo("Success", "Student details have been updated successfully", parent=self.root)
                else:
                    return
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def delete_data(self):
        if self.var_id.get() == "":
            messagebox.showerror("Error", "Student ID must be required", parent=self.root)  
        else:
            try:
                delete = messagebox.askyesno("Delete", "Do you want to delete this student details?", parent=self.root)
                if delete > 0:
                    conn = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="Sachita@3112",
                        database="face_recognizer"
                    )
                        
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM student WHERE Student_Id=%s", (self.var_id.get(),))
                    conn.commit()
                    self.fetch_student()
                    conn.close()
                    messagebox.showinfo("Success", "Student details have been deleted successfully", parent=self.root)
                else:
                    return
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def fetch_student(self):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Sachita@3112",
                database="face_recognizer"
            )
                
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM student")
            data = cursor.fetchall()

            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for i in data:
                    # Ensure all values are present or replaced with empty strings
                    values = []
                    for val in i:
                        values.append("" if val is None else val)
                    self.student_table.insert("", END, values=values)
                conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)


# ==========Gererate Dataset =============================

    def generate_dataset(self):
        if (self.var_dep.get() == "Select Department" or self.var_course.get() == "Select Course" or 
            self.var_year.get() == "Select Year" or self.var_sem.get() == "Select Semester" or 
            self.var_id.get() == "" or self.var_name.get() == ""):
            messagebox.showerror("Error", "All Fields are required", parent=self.root)

        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="Sachita@3112",
                    database="face_recognizer"
                )
                    
                cursor = conn.cursor()
                cursor.execute("select * from student")
                rows = cursor.fetchall()
                id = len(rows) + 1
                cursor.execute("""UPDATE student SET Dep=%s, course=%s, year=%s, semester=%s, Student_Id=%s, Student_Name=%s, class_div=%s, Roll_No=%s, gender=%s, dob=%s, email=%s, phone=%s, address=%s, teacher=%s, photoSample=%s 
                                  WHERE Student_Id=%s""",
                               (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_sem.get(), 
                                self.var_id.get(), self.var_name.get(), self.var_div.get(), self.var_roll.get(), 
                                self.var_gender.get(), self.var_dob.get(), self.var_email.get(), self.var_contact.get(), 
                                self.var_address.get(), self.var_teacher.get(), self.var_radio1.get(), self.var_id.get()))
                conn.commit()
                self.fetch_student()
                self.reset_data()
                conn.close()
            except Exception as e:
                messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)
            self.reset_data()
            conn.close()


#Load Predefined data on face frontal database++++++++++++++++
            face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

            def face_cropped(img):
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(
                    gray, 
                    scaleFactor=1.3,
                    minNeighbors=5, 
                    minSize=(30, 30)
                )
                for (x, y, w, h) in faces:
                    face_cropped = img[y:y+h, x:x+w]
                    return face_cropped
                    
            # Initialize camera
            cap = cv2.VideoCapture(0)
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            
            img_id = 0
            try:
                # Create dataset directory if it doesn't exist
                if not os.path.exists("dataset"):
                    os.makedirs("dataset")
                    
                while True:
                    ret, my_frame = cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id += 1
                        face = cv2.resize(face_cropped(my_frame), (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        file_name_path = f"dataset/user.{str(id)}.{str(img_id)}.jpg"
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)
                        cv2.imshow("Face Cropper", face)
                    if cv2.waitKey(1) == 13 or int(img_id) == 50:
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Success", "Face Dataset has been generated successfully", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)
            
   

    def search_data(self):
        if self.var_search_by.get() == "Select":
            messagebox.showerror("Error", "Please select a search criteria", parent=self.root)
        elif self.var_search_text.get() == "":
            messagebox.showerror("Error", "Please enter search text", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="Sachita@3112",
                    database="face_recognizer"
                )
                
                cursor = conn.cursor()
                
                # Build the SQL query based on search criteria
                query = f"SELECT Dep, course, year, semester, Student_Id, Student_Name, class_div, Roll_No, gender, dob, email, phone, address, teacher, photoSample FROM student WHERE {self.var_search_by.get()} LIKE '%{self.var_search_text.get()}%'"
                cursor.execute(query)
                rows = cursor.fetchall()
                
                if len(rows) != 0:
                    self.student_table.delete(*self.student_table.get_children())
                    for row in rows:
                        self.student_table.insert("", END, values=row)
                else:
                    messagebox.showinfo("Information", "No record found", parent=self.root)
                
                conn.commit()
                conn.close()
            except Exception as e:
                messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)




if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()
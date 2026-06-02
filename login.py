import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from PIL import Image, ImageTk
import os
import re
from ttkbootstrap import Style
import random
import string

class FacultyLoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("WIT Faculty Management System")
        
        # Set window icon
        try:
            self.root.wm_iconbitmap("new_face_recognition.ico")
        except Exception as e:
            print(f"Error setting icon: {e}")
        
        # Get screen dimensions
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        
        # Configure window to use full screen
        self.root.geometry(f"{self.screen_width}x{self.screen_height}+0+0")
        self.root.state('zoomed')  # This will maximize the window
        self.root.resizable(True, True)
        
        # Database connection
        try:
            self.conn = mysql.connector.connect(
                host="localhost", 
                username="wit_user",  # Changed from root to wit_user
                password="your_password"  # Changed to new user's password
            )
            self.cursor = self.conn.cursor()
            
            # Create database if it doesn't exist
            self.cursor.execute("CREATE DATABASE IF NOT EXISTS wit_faculty_db")
            self.cursor.execute("USE wit_faculty_db")
            
            # Create faculty table if it doesn't exist with the specified schema
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS faculty (
                    id INT NOT NULL AUTO_INCREMENT,
                    username VARCHAR(100) NULL,
                    fullname VARCHAR(100) NOT NULL,
                    email VARCHAR(100) NULL,
                    department ENUM('Computer Science', 'Information Technology', 'ENTC', 'ECM', 'Civil', 'Mech') NOT NULL,
                    password VARCHAR(100) NOT NULL,
                    secret_question ENUM('What was your childhood nickname?') NOT NULL,
                    secret_answer VARCHAR(200) NOT NULL,
                    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (id),
                    UNIQUE INDEX username_UNIQUE (username ASC),
                    UNIQUE INDEX email_UNIQUE (email ASC)
                )
            ''')
            self.conn.commit()
            
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error connecting to database: {err}")
            self.root.destroy()
            return
        
        # Variables for login
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        
        # Variables for registration
        self.reg_username_var = tk.StringVar()
        self.reg_password_var = tk.StringVar()
        self.reg_confirm_password_var = tk.StringVar()
        self.reg_fullname_var = tk.StringVar()
        self.reg_email_var = tk.StringVar()
        self.reg_department_var = tk.StringVar()
        self.reg_secret_question_var = tk.StringVar()
        self.reg_secret_answer_var = tk.StringVar()
        
        # Variables for forgot password
        self.forgot_username_var = tk.StringVar()
        self.forgot_secret_answer_var = tk.StringVar()
        self.new_password_var = tk.StringVar()
        self.confirm_new_password_var = tk.StringVar()
        
        # Load images with full screen dimensions
        self.bg_img = self.load_image("bag_image.jpg", (self.screen_width, self.screen_height))
        self.logo_img = self.load_image("logo.png", (150, 150))
        
        # Update the department choices to match the ENUM values
        self.departments = ["CSE", "IT", "ENTC", "ECM", "Civil", "Mech"]
        
        # Update the questions list to match the ENUM value
        self.questions = ["What was your childhood nickname?","What is your favorite color?","What is your favorite food?","What is your favorite sport?","What is your favorite movie?","What is your favorite song?","What is your favorite animal?","What is your favorite book?","What is your favorite TV show?","What is your favorite hobby?"]
        
        # Create UI elements
        self.create_login_screen()

    def load_image(self, filename, size):
        try:
            img = Image.open(filename)
            img = img.resize(size, Image.LANCZOS)
            return ImageTk.PhotoImage(img)
        except Exception as e:
            # Return None if image not found - will handle with default styling
            return None
    
    def create_login_screen(self):
        # Main frame using full screen
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Background image
        if self.bg_img:
            bg_label = tk.Label(self.main_frame, image=self.bg_img)
            bg_label.place(relx=0, rely=0, relwidth=1, relheight=1)
        
        # Calculate relative positions for panels
        panel_width = min(400, int(self.screen_width * 0.3))
        
        # Left panel with logo/branding
        self.left_panel = tk.Frame(self.main_frame, bg="#3498db")
        self.left_panel.place(relx=0.1, rely=0.2, width=panel_width, relheight=0.6,relwidth=0.4)
        
        # Title
        title_label = tk.Label(self.left_panel, text="WIT ATTENDANCE\nMANAGEMENT SYSTEM", 
                               font=("Arial", 30, "bold"), bg="#3498db", fg="white")
        title_label.place(relx=-0.1, rely=0.1, relwidth=0.9)
        
        # Logo
        if self.logo_img:
            logo_label = tk.Label(self.left_panel, image=self.logo_img, bg="#3498db",width=100)
            logo_label.place(relx=0.3, rely=0.3)
        
        # Information text
        info_text = "Welcome to the Walchand Institute of Technology\nFaculty Portal"
        info_label = tk.Label(self.left_panel, text=info_text, font=("Arial", 12, "bold"), 
                              bg="#3498db", fg="white")
        info_label.place(relx=-0.1, rely=0.7, relwidth=0.9)
        
        # Login frame
        self.login_frame = tk.Frame(self.main_frame, bg="white")
        self.login_frame.place(relx=0.6, rely=0.2, width=panel_width, relheight=0.6)
        
        # Login title
        login_title = tk.Label(self.login_frame, text="Faculty Login", 
                             font=("Arial", 25, "bold"), bg="white", fg="#3498db")
        login_title.place(relx=0, rely=0.08, relwidth=1)
        
        # Username
        username_label = tk.Label(self.login_frame, text="Username", 
                                font=("Arial", 12), bg="white", fg="#333333")
        username_label.place(relx=0.15, rely=0.2)
        
        username_entry = tk.Entry(self.login_frame, textvariable=self.username_var, 
                               font=("Arial", 12), bd=2, relief=tk.GROOVE)
        username_entry.place(relx=0.15, rely=0.25, relwidth=0.7, height=35)
        
        # Password
        password_label = tk.Label(self.login_frame, text="Password", 
                                font=("Arial", 12), bg="white", fg="#333333")
        password_label.place(relx=0.15, rely=0.35)
        
        password_entry = tk.Entry(self.login_frame, textvariable=self.password_var, 
                               font=("Arial", 12), bd=2, relief=tk.GROOVE, show="*")
        password_entry.place(relx=0.15, rely=0.4, relwidth=0.7, height=35)
        
        # Login button
        login_btn = tk.Button(self.login_frame, text="Login", command=self.login, 
                           font=("Arial", 12, "bold"), bg="#3498db", fg="white",
                           activebackground="#2980b9", activeforeground="white",
                           cursor="hand2", bd=0)
        login_btn.place(relx=0.15, rely=0.5, relwidth=0.7, height=40)
        
        # Create account link
        create_label = tk.Label(self.login_frame, text="Don't have an account?", 
                             font=("Arial", 10), bg="white", fg="#333333")
        create_label.place(relx=0.2, rely=0.6)
        
        create_btn = tk.Label(self.login_frame, text="Create Account", 
                           font=("Arial", 10, "underline"), bg="white", fg="#3498db",
                           cursor="hand2")
        create_btn.place(relx=0.55, rely=0.6)
        create_btn.bind("<Button-1>", lambda event: self.show_register_screen())
        
        # Forgot password link
        forgot_btn = tk.Label(self.login_frame, text="Forgot Password?", 
                           font=("Arial", 10, "underline"), bg="white", fg="#3498db",
                           cursor="hand2")
        forgot_btn.place(relx=0.375, rely=0.7)
        forgot_btn.bind("<Button-1>", lambda event: self.show_forgot_password_screen())

    def show_register_screen(self):
        # Hide login frame
        self.login_frame.place_forget()
        
        panel_width = min(450, int(self.screen_width * 0.3))
        
        # Register frame
        self.register_frame = tk.Frame(self.main_frame, bg="white")
        self.register_frame.place(relx=0.6, rely=0.13, width=panel_width, relheight=0.75)
        
        
        # Registration title
        reg_title = tk.Label(self.register_frame, text="Create Account", 
                          font=("Arial", 25, "bold"), bg="white", fg="#3498db")
        reg_title.pack(pady=20)
        
        # Create main content frame
        content_frame = tk.Frame(self.register_frame, bg="white")
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Username
        reg_username_label = tk.Label(content_frame, text="Username", 
                                   font=("Arial", 10), bg="white", fg="#333333")
        reg_username_label.pack(anchor="w")
        
        reg_username_entry = tk.Entry(content_frame, textvariable=self.reg_username_var, 
                                  font=("Arial", 10), bd=2, relief=tk.GROOVE)
        reg_username_entry.pack(fill="x", pady=(0, 10))
        
        # Full Name
        reg_fullname_label = tk.Label(content_frame, text="Full Name", 
                                   font=("Arial", 10), bg="white", fg="#333333")
        reg_fullname_label.pack(anchor="w")
        
        reg_fullname_entry = tk.Entry(content_frame, textvariable=self.reg_fullname_var, 
                                  font=("Arial", 10), bd=2, relief=tk.GROOVE)
        reg_fullname_entry.pack(fill="x", pady=(0, 10))
        
        # Email
        reg_email_label = tk.Label(content_frame, text="Email", 
                                font=("Arial", 10), bg="white", fg="#333333")
        reg_email_label.pack(anchor="w")
        
        reg_email_entry = tk.Entry(content_frame, textvariable=self.reg_email_var, 
                               font=("Arial", 10), bd=2, relief=tk.GROOVE)
        reg_email_entry.pack(fill="x", pady=(0, 10))
        
        # Department
        reg_department_label = tk.Label(content_frame, text="Department", 
                                     font=("Arial", 10), bg="white", fg="#333333")
        reg_department_label.pack(anchor="w")
        
        # Update departments list to match database ENUM
        departments = ["Computer Science", "Information Technology", "ENTC", "ECM", "Civil", "Mech"]
        reg_department_combo = ttk.Combobox(content_frame, textvariable=self.reg_department_var, 
                                         font=("Arial", 10), state="readonly")
        reg_department_combo['values'] = departments
        reg_department_combo.pack(fill="x", pady=(0, 10))
        
        # Password
        reg_password_label = tk.Label(content_frame, text="Password", 
                                   font=("Arial", 10), bg="white", fg="#333333")
        reg_password_label.pack(anchor="w")
        
        reg_password_entry = tk.Entry(content_frame, textvariable=self.reg_password_var, 
                                  font=("Arial", 10), bd=2, relief=tk.GROOVE, show="*")
        reg_password_entry.pack(fill="x", pady=(0, 10))
        
        # Confirm Password
        reg_confirm_password_label = tk.Label(content_frame, text="Confirm Password", 
                                          font=("Arial", 10), bg="white", fg="#333333")
        reg_confirm_password_label.pack(anchor="w")
        
        reg_confirm_password_entry = tk.Entry(content_frame, textvariable=self.reg_confirm_password_var, 
                                         font=("Arial", 10), bd=2, relief=tk.GROOVE, show="*")
        reg_confirm_password_entry.pack(fill="x", pady=(0, 10))
        
        # Secret Question
        reg_secret_question_label = tk.Label(content_frame, text="Security Question (for password recovery)", 
                                         font=("Arial", 10), bg="white", fg="#333333")
        reg_secret_question_label.pack(anchor="w")
        
        # Update questions list to match database ENUM
        questions = ["What was your childhood nickname?"]
        reg_secret_question_combo = ttk.Combobox(content_frame, textvariable=self.reg_secret_question_var, 
                                            font=("Arial", 10), state="readonly")
        reg_secret_question_combo['values'] = questions
        reg_secret_question_combo.pack(fill="x", pady=(0, 10))
        
        # Secret Answer
        reg_secret_answer_label = tk.Label(content_frame, text="Answer", 
                                       font=("Arial", 10), bg="white", fg="#333333")
        reg_secret_answer_label.pack(anchor="w")
        
        reg_secret_answer_entry = tk.Entry(content_frame, textvariable=self.reg_secret_answer_var, 
                                      font=("Arial", 10), bd=2, relief=tk.GROOVE)
        reg_secret_answer_entry.pack(fill="x", pady=(0, 10))
        
        # Register button
        register_btn = tk.Button(content_frame, text="Register", command=self.register, 
                             font=("Arial", 12, "bold"), bg="#3498db", fg="white",
                             activebackground="#2980b9", activeforeground="white",
                             cursor="hand2", bd=0)
        register_btn.pack(fill="x", pady=(10, 5))
        
        # Back button
        back_btn = tk.Button(content_frame, text="← Back to Login", command=self.back_to_login, 
                          font=("Arial", 10), bg="white", fg="#3498db",
                          activebackground="#f0f0f0", cursor="hand2", bd=0)
        back_btn.pack(pady=5)

    def show_forgot_password_screen(self):
        # Hide login frame
        self.login_frame.place_forget()
        
        panel_width = min(400, int(self.screen_width * 0.3))
        
        # Forgot password frame
        self.forgot_frame = tk.Frame(self.main_frame, bg="white")
        self.forgot_frame.place(relx=0.6, rely=0.2, width=panel_width, relheight=0.6)
        
        # Forgot password title
        forgot_title = tk.Label(self.forgot_frame, text="Reset Password", 
                              font=("Arial", 20, "bold"), bg="white", fg="#3498db")
        forgot_title.place(relx=0, rely=0.05, relwidth=1)
        
        # Username
        forgot_username_label = tk.Label(self.forgot_frame, text="Username", 
                                      font=("Arial", 12), bg="white", fg="#333333")
        forgot_username_label.place(relx=0.15, rely=0.2)
        
        forgot_username_entry = tk.Entry(self.forgot_frame, textvariable=self.forgot_username_var, 
                                     font=("Arial", 12), bd=2, relief=tk.GROOVE)
        forgot_username_entry.place(relx=0.15, rely=0.25, relwidth=0.7, height=35)
        
        # Get security question
        get_question_btn = tk.Button(self.forgot_frame, text="Get Security Question", 
                                  command=self.get_security_question, 
                                  font=("Arial", 10), bg="#3498db", fg="white",
                                  activebackground="#2980b9", activeforeground="white",
                                  cursor="hand2", bd=0)
        get_question_btn.place(relx=0.15, rely=0.35, relwidth=0.7, height=30)
        
        # Security question display (initially empty)
        self.security_question_label = tk.Label(self.forgot_frame, text="", 
                                            font=("Arial", 10), bg="white", fg="#333333",
                                            wraplength=280)
        self.security_question_label.place(relx=0.15, rely=0.45, relwidth=0.7, height=30)
        
        # Security answer
        forgot_answer_label = tk.Label(self.forgot_frame, text="Your Answer", 
                                    font=("Arial", 12), bg="white", fg="#333333")
        forgot_answer_label.place(relx=0.15, rely=0.55)
        
        forgot_answer_entry = tk.Entry(self.forgot_frame, textvariable=self.forgot_secret_answer_var, 
                                   font=("Arial", 12), bd=2, relief=tk.GROOVE)
        forgot_answer_entry.place(relx=0.15, rely=0.65, relwidth=0.7, height=35)
        
        # Verify button
        verify_btn = tk.Button(self.forgot_frame, text="Verify & Reset", command=self.verify_answer, 
                            font=("Arial", 12, "bold"), bg="#3498db", fg="white",
                            activebackground="#2980b9", activeforeground="white",
                            cursor="hand2", bd=0)
        verify_btn.place(relx=0.15, rely=0.75, relwidth=0.7, height=40)
        
        # Back button
        back_btn = tk.Button(self.forgot_frame, text="← Back to Login", command=self.back_to_login, 
                          font=("Arial", 10), bg="white", fg="#3498db",
                          activebackground="#f0f0f0", cursor="hand2", bd=0)
        back_btn.place(relx=0.15, rely=0.85, relwidth=0.7, height=30)

    def show_new_password_screen(self):
        # Hide forgot password frame
        self.forgot_frame.place_forget()
        
        panel_width = min(400, int(self.screen_width * 0.3))
        
        # New password frame
        self.new_password_frame = tk.Frame(self.main_frame, bg="white")
        self.new_password_frame.place(relx=0.6, rely=0.2, width=panel_width, relheight=0.6)
        
        # New password title
        new_pass_title = tk.Label(self.new_password_frame, text="Set New Password", 
                               font=("Arial", 20, "bold"), bg="white", fg="#3498db")
        new_pass_title.place(relx=0, rely=0.05, relwidth=1)
        
        # New Password
        new_password_label = tk.Label(self.new_password_frame, text="New Password", 
                                   font=("Arial", 12), bg="white", fg="#333333")
        new_password_label.place(relx=0.15, rely=0.2)
        
        new_password_entry = tk.Entry(self.new_password_frame, textvariable=self.new_password_var, 
                                  font=("Arial", 12), bd=2, relief=tk.GROOVE, show="*")
        new_password_entry.place(relx=0.15, rely=0.25, relwidth=0.7, height=35)
        
        # Confirm New Password
        confirm_new_password_label = tk.Label(self.new_password_frame, text="Confirm New Password", 
                                          font=("Arial", 12), bg="white", fg="#333333")
        confirm_new_password_label.place(relx=0.15, rely=0.35)
        
        confirm_new_password_entry = tk.Entry(self.new_password_frame, textvariable=self.confirm_new_password_var, 
                                         font=("Arial", 12), bd=2, relief=tk.GROOVE, show="*")
        confirm_new_password_entry.place(relx=0.15, rely=0.4, relwidth=0.7, height=35)
        
        # Reset button
        reset_btn = tk.Button(self.new_password_frame, text="Reset Password", command=self.reset_password, 
                           font=("Arial", 12, "bold"), bg="#3498db", fg="white",
                           activebackground="#2980b9", activeforeground="white",
                           cursor="hand2", bd=0)
        reset_btn.place(relx=0.15, rely=0.5, relwidth=0.7, height=40)
        
        # Back button
        back_btn = tk.Button(self.new_password_frame, text="← Back to Login", command=self.back_to_login, 
                          font=("Arial", 10), bg="white", fg="#3498db",
                          activebackground="#f0f0f0", cursor="hand2", bd=0)
        back_btn.place(relx=0.15, rely=0.6, relwidth=0.7, height=30)

    def login(self):
        username = self.username_var.get()
        password = self.password_var.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        try:
            query = "SELECT * FROM faculty WHERE username = %s AND password = %s"
            self.cursor.execute(query, (username, password))
            user = self.cursor.fetchone()
            
            if user:
                messagebox.showinfo("Success", f"Welcome, {user[3]}!\nLogin successful")
                # Import here to avoid circular import
                from main import face_recognization_system
                self.root.destroy()
                root = tk.Tk()
                app = face_recognization_system(root)
                root.mainloop()
            else:
                messagebox.showerror("Error", "Invalid username or password")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def register(self):
        username = self.reg_username_var.get()
        password = self.reg_password_var.get()
        confirm_password = self.reg_confirm_password_var.get()
        fullname = self.reg_fullname_var.get()
        email = self.reg_email_var.get()
        department = self.reg_department_var.get()
        secret_question = self.reg_secret_question_var.get()
        secret_answer = self.reg_secret_answer_var.get()
        
        # Validation
        if not all([username, password, confirm_password, fullname, email, department, secret_question, secret_answer]):
            messagebox.showerror("Error", "Please fill all fields")
            return
        
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match")
            return
        
        # Email validation
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messagebox.showerror("Error", "Invalid email format")
            return
        
        # Password validation (at least 8 characters, with numbers and special chars)
        if len(password) < 8:
            messagebox.showerror("Error", "Password must be at least 8 characters long")
            return
        
        if not re.search(r"(?=.*[0-9])", password):
            messagebox.showerror("Error", "Password must contain at least one number")
            return
        
        try:
            # Check if username or email already exists
            self.cursor.execute("SELECT * FROM faculty WHERE username = %s OR email = %s", 
                              (username, email))
            existing_user = self.cursor.fetchone()
            
            if existing_user:
                messagebox.showerror("Error", "Username or email already exists")
                return
            
            # Insert new faculty
            query = """
                INSERT INTO faculty (username, password, fullname, email, department, secret_question, secret_answer)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            self.cursor.execute(query, (username, password, fullname, email, department, 
                                     secret_question, secret_answer))
            self.conn.commit()
            
            messagebox.showinfo("Success", "Account created successfully! You can now login.")
            self.back_to_login()
            
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def get_security_question(self):
        username = self.forgot_username_var.get()
        
        if not username:
            messagebox.showerror("Error", "Please enter your username")
            return
        
        try:
            query = "SELECT secret_question FROM faculty WHERE username = %s"
            self.cursor.execute(query, (username,))
            result = self.cursor.fetchone()
            
            if result:
                self.security_question_label.config(text=f"Security Question: {result[0]}")
            else:
                messagebox.showerror("Error", "Username not found")
                self.security_question_label.config(text="")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def verify_answer(self):
        username = self.forgot_username_var.get()
        answer = self.forgot_secret_answer_var.get()
        
        if not username or not answer:
            messagebox.showerror("Error", "Please enter both username and answer")
            return
        
        try:
            query = "SELECT * FROM faculty WHERE username = %s AND secret_answer = %s"
            self.cursor.execute(query, (username, answer))
            user = self.cursor.fetchone()
            
            if user:
                self.show_new_password_screen()
            else:
                messagebox.showerror("Error", "Incorrect answer")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def reset_password(self):
        new_password = self.new_password_var.get()
        confirm_password = self.confirm_new_password_var.get()
        username = self.forgot_username_var.get()
        
        if not new_password or not confirm_password:
            messagebox.showerror("Error", "Please enter and confirm your new password")
            return
        
        if new_password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match")
            return
        
        # Password validation
        if len(new_password) < 8:
            messagebox.showerror("Error", "Password must be at least 8 characters long")
            return
        
        if not re.search(r"(?=.*[0-9])", new_password):
            messagebox.showerror("Error", "Password must contain at least one number")
            return
        
        try:
            query = "UPDATE faculty SET password = %s WHERE username = %s"
            self.cursor.execute(query, (new_password, username))
            self.conn.commit()
            
            messagebox.showinfo("Success", "Password reset successfully! You can now login with your new password.")
            self.back_to_login()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def back_to_login(self):
        # Clear all registration fields
        self.reg_username_var.set("")
        self.reg_password_var.set("")
        self.reg_confirm_password_var.set("")
        self.reg_fullname_var.set("")
        self.reg_email_var.set("")
        self.reg_department_var.set("")
        self.reg_secret_question_var.set("")
        self.reg_secret_answer_var.set("")
        
        # Clear all forgot password fields
        self.forgot_username_var.set("")
        self.forgot_secret_answer_var.set("")
        self.new_password_var.set("")
        self.confirm_new_password_var.set("")
        
        # Hide other frames
        if hasattr(self, 'register_frame'):
            self.register_frame.place_forget()
        if hasattr(self, 'forgot_frame'):
            self.forgot_frame.place_forget()
        if hasattr(self, 'new_password_frame'):
            self.new_password_frame.place_forget()
        
        # Show login frame with relative positioning
        panel_width = min(400, int(self.screen_width * 0.3))
        self.login_frame.place(relx=0.6, rely=0.2, width=panel_width, relheight=0.6)

if __name__ == "__main__":
    root = tk.Tk()
    style = Style(theme="flatly")  # Apply a modern theme
    app = FacultyLoginSystem(root)
    root.mainloop()

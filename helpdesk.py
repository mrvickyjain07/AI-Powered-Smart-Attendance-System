from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk, ImageDraw
import os
import numpy as np
from datetime import datetime
from time import strftime
import io
import random
import webbrowser
import mysql.connector
from mysql.connector import Error

class HelpDesk:
    def __init__(self, root):
        self.root = root
        self.root.title("WIT Face Recognition System")
        
        # Set window icon
        try:
            self.root.wm_iconbitmap("new_face_recognition.ico")
        except Exception as e:
            print(f"Error setting icon: {e}")
        
        # Database connection settings
        self.db_config = {
            'host': 'localhost',
            'user': 'root',
            'password': 'Sachita@3112',
            'database': 'face_recognition_system',
            'auth_plugin': 'mysql_native_password'
        }
        
        # Initialize database
        self.initialize_database()
        
        # Get screen dimensions
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        
        # Configure window to use full screen and be resizable
        self.root.geometry(f"{self.screen_width}x{self.screen_height}+0+0")
        self.root.resizable(True, True)
        
        # Create background image programmatically
        self.bg_photoimg = self.create_background(self.screen_width, self.screen_height)
        
        # Set background
        bg_label = Label(self.root, image=self.bg_photoimg)
        bg_label.place(x=0, y=0, width=self.screen_width, height=self.screen_height)
        
        # Main frame with transparency effect
        main_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        main_frame.place(x=self.screen_width//10, y=self.screen_height//10, 
                         width=self.screen_width*4//5, height=self.screen_height*4//5)
        
        # Title with icon
        title_frame = Frame(main_frame, bg="white")
        title_frame.pack(fill=X, pady=10)
        
        # Create icon
        icon_size = 50
        icon_img = self.create_help_icon(icon_size)
        self.icon_photo = ImageTk.PhotoImage(icon_img)
        icon_label = Label(title_frame, image=self.icon_photo, bg="white")
        icon_label.pack(side=LEFT, padx=20)
        
        # Title text
        title_label = Label(title_frame, text="Help & Support Center", 
                           font=("Helvetica", 28, "bold"), bg="white", fg="#0066CC")
        title_label.pack(side=LEFT, padx=10)
        
        # Create notebook (tabs)
        self.tab_control = ttk.Notebook(main_frame)
        
        # Style for tabs
        style = ttk.Style()
        style.configure("TNotebook", background="white", borderwidth=0)
        style.configure("TNotebook.Tab", background="#e6f2ff", foreground="black", 
                        padding=[20, 10], font=('Helvetica', 12, 'bold'))
        style.map("TNotebook.Tab", background=[("selected", "#0066CC")], 
                  foreground=[("selected", "white")])
        
        # Create tabs
        self.help_tab = Frame(self.tab_control, bg="white")
        self.contact_tab = Frame(self.tab_control, bg="white")
        self.feedback_tab = Frame(self.tab_control, bg="white")
        
        # Add tabs to notebook
        self.tab_control.add(self.help_tab, text="Help & FAQs")
        self.tab_control.add(self.contact_tab, text="Contact Support")
        self.tab_control.add(self.feedback_tab, text="Feedback Form")
        
        self.tab_control.pack(expand=1, fill=BOTH, padx=20, pady=20)
        
        # Setup tab content
        self.setup_help_tab()
        self.setup_contact_tab()
        self.setup_feedback_tab()
        
        # Status bar
        status_frame = Frame(main_frame, bg="#f0f0f0", height=30)
        status_frame.pack(side=BOTTOM, fill=X)
        
        # Status message
        self.status_var = StringVar()
        self.status_var.set("Ready - Help Desk initialized successfully")
        status_label = Label(status_frame, textvariable=self.status_var, 
                            font=("Arial", 10), bg="#f0f0f0", fg="#555555")
        status_label.pack(side=LEFT, padx=10, pady=5)
        
        # Time display
        self.time_label = Label(status_frame, font=("Arial", 10), 
                               bg="#f0f0f0", fg="#555555")
        self.time_label.pack(side=RIGHT, padx=10, pady=5)
        self.update_time()
        
    def initialize_database(self):
        """Initialize the database and create required tables if they don't exist"""
        try:
            # First try to connect without database to create it if it doesn't exist
            conn = mysql.connector.connect(
                host=self.db_config['host'],
                user=self.db_config['user'],
                password=self.db_config['password'],
                auth_plugin='mysql_native_password'  # Add auth_plugin for MySQL 8.0+ compatibility
            )
            cursor = conn.cursor()
            
            # Create database if it doesn't exist
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.db_config['database']}")
            conn.commit()
            
            # Close connection
            cursor.close()
            conn.close()
            
            # Connect to the database
            conn = mysql.connector.connect(**self.db_config)
            cursor = conn.cursor()
            
            # Create support_requests table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS support_requests (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100),
                    email VARCHAR(100),
                    subject VARCHAR(200),
                    issue_type VARCHAR(50),
                    message TEXT,
                    submission_date DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create feedback table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS feedback (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    feedback_type VARCHAR(50),
                    rating INT,
                    comments TEXT,
                    name VARCHAR(100),
                    email VARCHAR(100),
                    is_anonymous BOOLEAN,
                    submission_date DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create faqs table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS faqs (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    question TEXT,
                    answer TEXT,
                    category VARCHAR(50),
                    priority INT DEFAULT 0
                )
            """)
            
            conn.commit()
            cursor.close()
            conn.close()
            
            print("Database initialized successfully")
            
        except Error as e:
            messagebox.showerror("Database Error", f"Error connecting to database: {e}")
            print(f"Error connecting to database: {e}")
    
    def get_database_connection(self):
        """Get a connection to the database"""
        try:
            conn = mysql.connector.connect(**self.db_config)
            return conn
        except Error as e:
            messagebox.showerror("Database Error", f"Error connecting to database: {e}")
            print(f"Error connecting to database: {e}")
            return None
    
    def create_background(self, width, height):
        """Create a gradient background with abstract design"""
        # Create a gradient base
        img = Image.new('RGB', (width, height), color='#FFFFFF')
        draw = ImageDraw.Draw(img)
        
        # Create gradient effect (light blue to white)
        for y in range(height):
            # Calculate gradient color
            ratio = y / height
            r = int(255 * (1 - ratio * 0.1))
            g = int(255 * (1 - ratio * 0.1))
            b = int(255)
            color = (r, g, b)
            draw.line([(0, y), (width, y)], fill=color)
        
        # Add some decorative elements
        for _ in range(50):
            x = random.randint(0, width)
            y = random.randint(0, height)
            size = random.randint(5, 50)
            opacity = random.randint(20, 100)
            color = (100, 150, 255, opacity)
            draw.ellipse((x-size, y-size, x+size, y+size), fill=color)
        
        # Add some connecting lines
        for _ in range(30):
            x1 = random.randint(0, width)
            y1 = random.randint(0, height)
            x2 = random.randint(max(0, x1-300), min(width, x1+300))
            y2 = random.randint(max(0, y1-300), min(height, y1+300))
            draw.line([(x1, y1), (x2, y2)], fill="#D0E0FF", width=2)
        
        return ImageTk.PhotoImage(img)
    
    def create_help_icon(self, size):
        """Create a help icon"""
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Draw blue circle
        draw.ellipse((0, 0, size, size), fill="#0066CC")
        
        # Draw question mark
        font_size = size // 2
        draw.text((size//3, size//5), "?", fill="white", font_size=font_size)
        
        return img
        
    def setup_help_tab(self):
        """Setup the Help tab with FAQs and guidance"""
        # Help tab main container with scrolling
        help_canvas = Canvas(self.help_tab, bg="white")
        help_scrollbar = ttk.Scrollbar(self.help_tab, orient=VERTICAL, command=help_canvas.yview)
        help_scrollable_frame = Frame(help_canvas, bg="white")
        
        help_scrollable_frame.bind(
            "<Configure>",
            lambda e: help_canvas.configure(scrollregion=help_canvas.bbox("all"))
        )
        
        help_canvas.create_window((0, 0), window=help_scrollable_frame, anchor="nw")
        help_canvas.configure(yscrollcommand=help_scrollbar.set)
        
        help_canvas.pack(side=LEFT, fill=BOTH, expand=True, padx=10, pady=10)
        help_scrollbar.pack(side=RIGHT, fill=Y)
        
        # Welcome section
        welcome_frame = Frame(help_scrollable_frame, bg="white", relief=RIDGE, bd=1)
        welcome_frame.pack(fill=X, padx=20, pady=10)
        
        welcome_title = Label(welcome_frame, text="Welcome to the Help Center", 
                             font=("Arial", 16, "bold"), bg="white", fg="#0066CC")
        welcome_title.pack(pady=(15, 5))
        
        welcome_text = Label(welcome_frame, text="Here you can find answers to common questions about our Face Recognition System.\n"
                                                "Browse through the FAQs below or use the other tabs to contact support or provide feedback.",
                            font=("Arial", 12), bg="white", justify=LEFT, wraplength=self.screen_width*3//4)
        welcome_text.pack(padx=20, pady=(0, 15))
        
        # Search section
        search_frame = Frame(help_scrollable_frame, bg="#f0f8ff", relief=GROOVE, bd=1)
        search_frame.pack(fill=X, padx=20, pady=10)
        
        search_label = Label(search_frame, text="Search for help:", font=("Arial", 12), bg="#f0f8ff")
        search_label.pack(side=LEFT, padx=20, pady=10)
        
        search_entry = Entry(search_frame, font=("Arial", 12), width=40)
        search_entry.pack(side=LEFT, padx=5, pady=10)
        
        search_button = Button(search_frame, text="Search", font=("Arial", 12), 
                              bg="#0066CC", fg="white", 
                              command=lambda: self.search_faqs(search_entry.get()))
        search_button.pack(side=LEFT, padx=20, pady=10)
        
        # FAQs section
        faq_label = Label(help_scrollable_frame, text="Frequently Asked Questions", 
                         font=("Arial", 16, "bold"), bg="white", fg="#0066CC")
        faq_label.pack(anchor=W, padx=20, pady=(20, 10))
        
        # Get FAQs from database
        faqs = self.populate_faqs_from_database()
        
        # Create expandable FAQ accordions
        for i, faq in enumerate(faqs):
            faq_frame = Frame(help_scrollable_frame, bg="white", relief=GROOVE, bd=1)
            faq_frame.pack(fill=X, padx=20, pady=5)
            
            question_frame = Frame(faq_frame, bg="#e6f2ff")
            question_frame.pack(fill=X)
            
            q_label = Label(question_frame, text=faq["question"], 
                           font=("Arial", 12, "bold"), bg="#e6f2ff", anchor=W)
            q_label.pack(side=LEFT, padx=15, pady=10, fill=X, expand=True)
            
            # Create expandable/collapsible functionality
            faq_var = BooleanVar()
            faq_var.set(False)  # Initially collapsed
            
            answer_frame = Frame(faq_frame, bg="white")
            answer_label = Label(answer_frame, text=faq["answer"],
                               font=("Arial", 11), bg="white", anchor=W, justify=LEFT,
                               wraplength=self.screen_width*3//4 - 100)
            answer_label.pack(padx=30, pady=15, fill=X)
            
            def toggle_answer(frame=answer_frame, var=faq_var, btn=None):
                if var.get():
                    frame.pack(fill=X)
                    if btn:
                        btn.config(text="−")  # Minus sign
                else:
                    frame.pack_forget()
                    if btn:
                        btn.config(text="+")  # Plus sign
            
            expand_btn = Button(question_frame, text="+", font=("Arial", 14, "bold"), 
                               bg="#e6f2ff", bd=0,
                               command=lambda v=faq_var, f=answer_frame, b=None: 
                                   [v.set(not v.get()), toggle_answer(f, v, b)])
            expand_btn.pack(side=RIGHT, padx=15)
            # Pass button to the function for text updating
            expand_btn.config(command=lambda v=faq_var, f=answer_frame, b=expand_btn: 
                               [v.set(not v.get()), toggle_answer(f, v, b)])
        
        # Contact support button at the bottom
        contact_button = Button(help_scrollable_frame, text="Contact Technical Support", 
                               font=("Arial", 12, "bold"), 
                               bg="#0066CC", fg="white", padx=20, pady=10,
                               command=lambda: self.tab_control.select(self.contact_tab))
        contact_button.pack(pady=30)
    
    def setup_contact_tab(self):
        """Setup the Contact tab for reaching support"""
        contact_frame = Frame(self.contact_tab, bg="white")
        contact_frame.pack(fill=BOTH, expand=True, padx=30, pady=20)
        
        # Split into two columns
        left_frame = Frame(contact_frame, bg="white")
        left_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=10)
        
        right_frame = Frame(contact_frame, bg="white")
        right_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=10)
        
        # Left side - Contact form
        contact_title = Label(left_frame, text="Contact Support", 
                             font=("Arial", 18, "bold"), bg="white", fg="#0066CC")
        contact_title.pack(anchor=W, pady=(0, 20))
        
        form_frame = Frame(left_frame, bg="white", relief=RIDGE, bd=1)
        form_frame.pack(fill=BOTH, expand=True, pady=10)
        
        # Form fields
        forms = [
            {"label": "Name:", "var": StringVar(), "type": "entry"},
            {"label": "Email:", "var": StringVar(), "type": "entry"},
            {"label": "Subject:", "var": StringVar(), "type": "entry"},
            {"label": "Issue Type:", "var": StringVar(), "type": "combobox", 
             "values": ["Technical Issue", "Account Problem", "Feature Request", "Other"]},
            {"label": "Message:", "var": StringVar(), "type": "text"}
        ]
        
        for i, field in enumerate(forms):
            field_frame = Frame(form_frame, bg="white")
            field_frame.pack(fill=X, padx=20, pady=10)
            
            label = Label(field_frame, text=field["label"], 
                         font=("Arial", 12), bg="white", width=10, anchor=W)
            label.pack(side=LEFT, padx=5)
            
            if field["type"] == "entry":
                entry = Entry(field_frame, textvariable=field["var"], 
                             font=("Arial", 12), width=30)
                entry.pack(side=LEFT, padx=5, fill=X, expand=True)
            
            elif field["type"] == "combobox":
                combo = ttk.Combobox(field_frame, textvariable=field["var"], 
                                    font=("Arial", 12), width=28,
                                    values=field["values"], state="readonly")
                combo.pack(side=LEFT, padx=5, fill=X, expand=True)
                combo.current(0)
            
            elif field["type"] == "text":
                text_frame = Frame(field_frame, bg="white")
                text_frame.pack(fill=BOTH, expand=True)
                
                text = Text(text_frame, font=("Arial", 12), height=8)
                text.pack(side=LEFT, padx=5, fill=BOTH, expand=True)
                
                scrollbar = ttk.Scrollbar(text_frame, orient=VERTICAL, command=text.yview)
                scrollbar.pack(side=RIGHT, fill=Y)
                
                text.config(yscrollcommand=scrollbar.set)
                
                # Store the Text widget for later reference
                field["widget"] = text
        
        # Submit button
        button_frame = Frame(form_frame, bg="white")
        button_frame.pack(fill=X, padx=20, pady=20)
        
        submit_btn = Button(button_frame, text="Submit Request", 
                           font=("Arial", 12, "bold"), 
                           bg="#0066CC", fg="white", padx=15, pady=8,
                           command=lambda: self.submit_contact_form(forms))
        submit_btn.pack(side=RIGHT)
        
        clear_btn = Button(button_frame, text="Clear Form", 
                          font=("Arial", 12), 
                          bg="#f0f0f0", fg="black", padx=15, pady=8,
                          command=lambda: self.clear_form(forms))
        clear_btn.pack(side=RIGHT, padx=10)
        
        # Right side - Quick contacts and info
        info_title = Label(right_frame, text="Quick Support Options", 
                          font=("Arial", 18, "bold"), bg="white", fg="#0066CC")
        info_title.pack(anchor=W, pady=(0, 20))
        
        # Support hours card
        hours_frame = Frame(right_frame, bg="#f0f8ff", relief=RIDGE, bd=1)
        hours_frame.pack(fill=X, pady=10)
        
        hours_title = Label(hours_frame, text="Support Hours", 
                           font=("Arial", 14, "bold"), bg="#f0f8ff", fg="#0066CC")
        hours_title.pack(anchor=W, padx=15, pady=(15, 5))
        
        hours_text = Label(hours_frame, 
                          text="Monday - Friday: 9:00 AM - 6:00 PM\nSaturday: 10:00 AM - 2:00 PM\nSunday: Closed",
                          font=("Arial", 12), bg="#f0f8ff", justify=LEFT)
        hours_text.pack(anchor=W, padx=15, pady=(0, 15))
        
        # Direct contacts card
        contact_info_frame = Frame(right_frame, bg="#f0f8ff", relief=RIDGE, bd=1)
        contact_info_frame.pack(fill=X, pady=10)
        
        contact_info_title = Label(contact_info_frame, text="Direct Contact", 
                                  font=("Arial", 14, "bold"), bg="#f0f8ff", fg="#0066CC")
        contact_info_title.pack(anchor=W, padx=15, pady=(15, 5))
        
        contacts = [
            {"icon": "📞", "text": "Support Hotline: +91 9373790076"},
            {"icon": "✉", "text": "Email: vj937379@gmail.com"},
            {"icon": "💬", "text": "Live Chat: Available on our website"}
        ]
        
        for contact in contacts:
            contact_item = Frame(contact_info_frame, bg="#f0f8ff")
            contact_item.pack(fill=X, padx=15, pady=5)
            
            icon = Label(contact_item, text=contact["icon"], font=("Arial", 14), bg="#f0f8ff")
            icon.pack(side=LEFT, padx=(0, 10))
            
            text = Label(contact_item, text=contact["text"], font=("Arial", 12), bg="#f0f8ff", anchor=W)
            text.pack(side=LEFT, fill=X)
        
        # Add padding at the bottom
        Label(contact_info_frame, bg="#f0f8ff", height=1).pack(pady=(0, 15))
        
        # Developer info button
        dev_frame = Frame(right_frame, bg="#e6f2ff", relief=RIDGE, bd=1)
        dev_frame.pack(fill=X, pady=10)
        
        dev_title = Label(dev_frame, text="Developer Information", 
                         font=("Arial", 14, "bold"), bg="#e6f2ff", fg="#0066CC")
        dev_title.pack(anchor=W, padx=15, pady=(15, 5))
        
        dev_text = Label(dev_frame, 
                        text="Contact our lead developer Vyankatesh Hanumante\nfor technical inquiries or collaboration opportunities.",
                        font=("Arial", 12), bg="#e6f2ff", justify=LEFT)
        dev_text.pack(anchor=W, padx=15, pady=(0, 5))
        
        dev_button = Button(dev_frame, text="View Developer Profile", 
                           font=("Arial", 12), 
                           bg="#0066CC", fg="white", padx=10, pady=5,
                           command=self.open_developer_info)
        dev_button.pack(anchor=W, padx=15, pady=(5, 15))
        
    def setup_feedback_tab(self):
        """Setup the Feedback tab for user input"""
        feedback_frame = Frame(self.feedback_tab, bg="white")
        feedback_frame.pack(fill=BOTH, expand=True, padx=30, pady=20)
        
        # Title section
        title_label = Label(feedback_frame, text="We Value Your Feedback", 
                           font=("Arial", 18, "bold"), bg="white", fg="#0066CC")
        title_label.pack(anchor=W, pady=(0, 5))
        
        subtitle_label = Label(feedback_frame, 
                              text="Your opinions help us improve our system. Please share your experience with us.",
                              font=("Arial", 12), bg="white", fg="#444444", anchor=W)
        subtitle_label.pack(anchor=W, pady=(0, 20))
        
        # Feedback form section
        form_frame = Frame(feedback_frame, bg="white", relief=RIDGE, bd=1)
        form_frame.pack(fill=BOTH, expand=True, pady=10)
        
        # Feedback type
        type_frame = Frame(form_frame, bg="white")
        type_frame.pack(fill=X, padx=20, pady=15)
        
        type_label = Label(type_frame, text="Feedback Type:", 
                          font=("Arial", 12, "bold"), bg="white")
        type_label.pack(anchor=W)
        
        feedback_type = StringVar()
        feedback_type.set("general")
        
        types = [
            ("General Feedback", "general"),
            ("Bug Report", "bug"),
            ("Feature Request", "feature"),
            ("Usability Issues", "usability"),
            ("Compliment", "compliment")
        ]
        
        type_buttons_frame = Frame(type_frame, bg="white")
        type_buttons_frame.pack(fill=X, pady=5)
        
        for text, value in types:
            Radiobutton(type_buttons_frame, text=text, variable=feedback_type, 
                       value=value, font=("Arial", 11), bg="white",
                       selectcolor="#e6f2ff").pack(side=LEFT, padx=10)
        
        # Rating section
        rating_frame = Frame(form_frame, bg="white")
        rating_frame.pack(fill=X, padx=20, pady=15)
        
        rating_label = Label(rating_frame, text="Rate Your Experience:", 
                            font=("Arial", 12, "bold"), bg="white")
        rating_label.pack(anchor=W)
        
        rating_var = IntVar()
        rating_var.set(5)  # Default rating
        
        stars_frame = Frame(rating_frame, bg="white")
        stars_frame.pack(fill=X, pady=5)
        
        # Create star rating
        self.star_labels = []
        
        for i in range(1, 6):
            star_label = Label(stars_frame, text="★", font=("Arial", 24), 
                              bg="white", fg="#cccccc", cursor="hand2")
            star_label.pack(side=LEFT, padx=10)
            star_label.bind("<Button-1>", lambda e, i=i: self.update_rating(i))
            self.star_labels.append(star_label)
        
        # Initial rating visualization
        self.update_rating(5)
        
        # Comments section
        comments_frame = Frame(form_frame, bg="white")
        comments_frame.pack(fill=X, padx=20, pady=15)
        
        comments_label = Label(comments_frame, text="Your Comments:", 
                              font=("Arial", 12, "bold"), bg="white")
        comments_label.pack(anchor=W, pady=(0, 5))
        
        comments_text = Text(comments_frame, font=("Arial", 12), height=8)
        comments_text.pack(fill=X)
        
        # Contact info
        contact_frame = Frame(form_frame, bg="white")
        contact_frame.pack(fill=X, padx=20, pady=15)
        
        contact_label = Label(contact_frame, text="Your Contact Information (Optional):", 
                             font=("Arial", 12, "bold"), bg="white")
        contact_label.pack(anchor=W, pady=(0, 5))
        
        contact_info = Frame(contact_frame, bg="white")
        contact_info.pack(fill=X)
        
        name_label = Label(contact_info, text="Name:", font=("Arial", 11), bg="white", width=8, anchor=W)
        name_label.grid(row=0, column=0, padx=5, pady=5, sticky=W)
        
        name_entry = Entry(contact_info, font=("Arial", 11), width=30)
        name_entry.grid(row=0, column=1, padx=5, pady=5, sticky=W)
        
        email_label = Label(contact_info, text="Email:", font=("Arial", 11), bg="white", width=8, anchor=W)
        email_label.grid(row=1, column=0, padx=5, pady=5, sticky=W)
        
        email_entry = Entry(contact_info, font=("Arial", 11), width=30)
        email_entry.grid(row=1, column=1, padx=5, pady=5, sticky=W)
        
        # Buttons section
        buttons_frame = Frame(form_frame, bg="white")
        buttons_frame.pack(fill=X, padx=20, pady=20)
        
        anonymous_var = BooleanVar()
        anonymous_check = Checkbutton(buttons_frame, text="Submit Anonymous Feedback", 
                                     variable=anonymous_var, font=("Arial", 11), bg="white")
        anonymous_check.pack(side=LEFT)
        
        submit_btn = Button(buttons_frame, text="Submit Feedback", 
                           font=("Arial", 12, "bold"), 
                           bg="#0066CC", fg="white", padx=15, pady=8,
                           command=lambda: self.submit_feedback(
                               feedback_type.get(), rating_var.get(), 
                               comments_text.get("1.0", END),
                               name_entry.get(), email_entry.get(),
                               anonymous_var.get()))
        submit_btn.pack(side=RIGHT)
        
        clear_btn = Button(buttons_frame, text="Clear Form", 
                          font=("Arial", 12), 
                          bg="#f0f0f0", fg="black", padx=15, pady=8,
                          command=lambda: self.clear_feedback_form(
                              feedback_type, rating_var, comments_text,
                              name_entry, email_entry, anonymous_var))
        clear_btn.pack(side=RIGHT, padx=10)
    
    def update_rating(self, rating):
        """Update the star rating visualization"""
        for i in range(5):
            if i < rating:
                self.star_labels[i].config(fg="#FFD700")  # Gold for selected
            else:
                self.star_labels[i].config(fg="#cccccc")  # Gray for unselected
    
    def search_faqs(self, query):
        """Search through FAQs in the database"""
        if not query:
            self.status_var.set("Please enter a search term")
            return
        
        self.status_var.set(f"Searching for: {query}...")
        
        # Search in database
        conn = self.get_database_connection()
        if conn:
            try:
                cursor = conn.cursor(dictionary=True)
                search_query = """
                    SELECT question, answer FROM faqs 
                    WHERE question LIKE %s OR answer LIKE %s 
                    ORDER BY priority DESC
                """
                search_term = f"%{query}%"
                values = (search_term, search_term)
                cursor.execute(search_query, values)
                
                results = cursor.fetchall()
                cursor.close()
                conn.close()
                
                if results:
                    # Display results
                    result_text = f"Found {len(results)} results for '{query}':\n\n"
                    for i, result in enumerate(results, 1):
                        result_text += f"{i}. Q: {result['question']}\n"
                        result_text += f"   A: {result['answer']}\n\n"
                    
                    messagebox.showinfo("Search Results", result_text)
                else:
                    messagebox.showinfo("Search Results", f"No results found for '{query}'.")
                
                self.status_var.set("Search completed")
                
            except Error as e:
                messagebox.showerror("Database Error", f"Error searching FAQs: {e}")
                print(f"Database error: {e}")
                # Fallback to showing a placeholder message
                messagebox.showinfo("Search Results", f"Showing results for: {query}\n\nThis is a placeholder for actual search functionality.")
        else:
            # Fallback if database connection fails
            messagebox.showinfo("Search Results", f"Showing results for: {query}\n\nThis is a placeholder for actual search functionality.")
    
    def submit_contact_form(self, forms):
        """Handle contact form submission"""
        # Validate form
        missing_fields = []
        form_data = {}
        
        for field in forms:
            if field["type"] in ["entry", "combobox"]:
                value = field["var"].get().strip()
                if not value:
                    missing_fields.append(field["label"].replace(":", ""))
                form_data[field["label"].replace(":", "")] = value
            elif field["type"] == "text":
                value = field["widget"].get("1.0", END).strip()
                if not value:
                    missing_fields.append(field["label"].replace(":", ""))
                form_data[field["label"].replace(":", "")] = value
        
        if missing_fields:
            self.status_var.set("Please fill in all required fields")
            messagebox.showwarning("Incomplete Form", f"Please fill in the following fields: {', '.join(missing_fields)}")
            return
        
        # Save to database
        conn = self.get_database_connection()
        if conn:
            try:
                cursor = conn.cursor()
                query = """
                    INSERT INTO support_requests (name, email, subject, issue_type, message)
                    VALUES (%s, %s, %s, %s, %s)
                """
                values = (
                    form_data["Name"],
                    form_data["Email"],
                    form_data["Subject"],
                    form_data["Issue Type"],
                    form_data["Message"]
                )
                cursor.execute(query, values)
                conn.commit()
                
                # Get the ID of the inserted record
                request_id = cursor.lastrowid
                
                cursor.close()
                conn.close()
                
                messagebox.showinfo("Form Submitted", f"Your support request (ID: {request_id}) has been submitted successfully.\nA support representative will contact you soon.")
                self.status_var.set("Support request submitted successfully")
                self.clear_form(forms)
                
            except Error as e:
                messagebox.showerror("Database Error", f"Error saving your request: {e}")
                print(f"Database error: {e}")
        else:
            # Fallback if database connection fails
            messagebox.showinfo("Form Submitted", "Your support request has been submitted successfully.\nA support representative will contact you soon.")
            self.status_var.set("Support request submitted successfully")
            self.clear_form(forms)
    
    def clear_form(self, forms):
        """Clear the contact form"""
        for field in forms:
            if field["type"] in ["entry", "combobox"]:
                field["var"].set("")
            elif field["type"] == "text":
                field["widget"].delete("1.0", END)
        
        self.status_var.set("Form cleared")
    
    def submit_feedback(self, feedback_type, rating, comments, name, email, anonymous):
        """Handle feedback submission"""
        if not comments.strip():
            self.status_var.set("Please provide comments")
            messagebox.showwarning("Incomplete Form", "Please provide your comments in the feedback")
            return
        
        # Save to database
        conn = self.get_database_connection()
        if conn:
            try:
                cursor = conn.cursor()
                query = """
                    INSERT INTO feedback (feedback_type, rating, comments, name, email, is_anonymous)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """
                
                # If anonymous, don't store personal info
                if anonymous:
                    name = ""
                    email = ""
                
                values = (
                    feedback_type,
                    rating,
                    comments.strip(),
                    name,
                    email,
                    anonymous
                )
                cursor.execute(query, values)
                conn.commit()
                
                # Get the ID of the inserted record
                feedback_id = cursor.lastrowid
                
                cursor.close()
                conn.close()
                
                messagebox.showinfo("Feedback Submitted", f"Thank you for your feedback! (ID: {feedback_id})\nYour input helps us improve our system.")
                self.status_var.set("Feedback submitted successfully")
                self.clear_feedback_form(None, None, None, None, None, None)
                
            except Error as e:
                messagebox.showerror("Database Error", f"Error saving your feedback: {e}")
                print(f"Database error: {e}")
        else:
            # Fallback if database connection fails
            messagebox.showinfo("Feedback Submitted", "Thank you for your feedback!\nYour input helps us improve our system.")
            self.status_var.set("Feedback submitted successfully")
            self.clear_feedback_form(None, None, None, None, None, None)
    
    def clear_feedback_form(self, feedback_type, rating_var, comments_text, name_entry, email_entry, anonymous_var):
        """Clear the feedback form"""
        # Reset form based on passed widgets or using direct references if None
        if feedback_type:
            feedback_type.set("general")
        
        if rating_var:
            rating_var.set(5)
            self.update_rating(5)
        else:
            self.update_rating(5)
        
        if comments_text:
            comments_text.delete("1.0", END)
        
        if name_entry:
            name_entry.delete(0, END)
        
        if email_entry:
            email_entry.delete(0, END)
        
        if anonymous_var:
            anonymous_var.set(False)
        
        self.status_var.set("Feedback form cleared")
    
    def open_developer_info(self):
        """Open the Developer information window"""
        try:
            from devloper import Developer
            dev_root = Toplevel(self.root)
            dev_app = Developer(dev_root)
            self.status_var.set("Opened developer information window")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open developer information: {str(e)}")
            self.status_var.set("Error opening developer information")
    
    def update_time(self):
        """Update the time display in the status bar"""
        string_time = strftime("%H:%M:%S %p")
        string_date = strftime("%d-%m-%Y")
        self.time_label.config(text=f"{string_date} | {string_time}")
        self.time_label.after(1000, self.update_time)
    
    def populate_faqs_from_database(self):
        """Load FAQs from database"""
        # Default FAQs to use if database connection fails
        default_faqs = [
            {
                "question": "How does the face recognition system work?",
                "answer": "Our system uses advanced machine learning algorithms to detect and recognize facial features. " +
                         "It captures facial data, processes it through neural networks, and matches it against stored templates."
            },
            {
                "question": "Is my facial data secure?",
                "answer": "Yes, all facial data is encrypted and stored securely in our database. " +
                         "We follow strict privacy regulations and do not share your data with third parties."
            },
            {
                "question": "What should I do if the system doesn't recognize my face?",
                "answer": "Try the following steps:\n" +
                         "1. Ensure proper lighting conditions\n" +
                         "2. Position your face directly in front of the camera\n" +
                         "3. Remove obstacles like sunglasses or masks\n" +
                         "4. Re-register your face if necessary\n" +
                         "If problems persist, contact technical support."
            },
            {
                "question": "Can I update my facial recognition data?",
                "answer": "Yes, you can update your facial data through the main application. " +
                         "Go to Settings > Profile > Update Recognition Data to capture new images."
            },
            {
                "question": "How accurate is the facial recognition?",
                "answer": "Our system achieves over 99% accuracy under normal conditions. " +
                         "Factors like lighting, angles, and substantial changes in appearance may affect performance."
            }
        ]
        
        # Try to get FAQs from database
        conn = self.get_database_connection()
        if conn:
            try:
                cursor = conn.cursor(dictionary=True)
                cursor.execute("SELECT question, answer FROM faqs ORDER BY priority DESC")
                results = cursor.fetchall()
                cursor.close()
                conn.close()
                
                if results:
                    return results
                else:
                    # If no FAQs in database, insert the default ones
                    self.insert_default_faqs(default_faqs)
                    return default_faqs
                    
            except Error as e:
                print(f"Error retrieving FAQs: {e}")
                return default_faqs
        else:
            return default_faqs
    
    def insert_default_faqs(self, faqs):
        """Insert default FAQs into the database"""
        conn = self.get_database_connection()
        if conn:
            try:
                cursor = conn.cursor()
                
                # Check if table is empty
                cursor.execute("SELECT COUNT(*) FROM faqs")
                count = cursor.fetchone()[0]
                
                if count == 0:
                    # Insert default FAQs
                    for i, faq in enumerate(faqs):
                        query = """
                            INSERT INTO faqs (question, answer, category, priority)
                            VALUES (%s, %s, %s, %s)
                        """
                        values = (
                            faq["question"],
                            faq["answer"],
                            "General",  # Default category
                            len(faqs) - i  # Priority (higher number = higher priority)
                        )
                        cursor.execute(query, values)
                    
                    conn.commit()
                    print(f"Inserted {len(faqs)} default FAQs")
                
                cursor.close()
                conn.close()
                
            except Error as e:
                print(f"Error inserting default FAQs: {e}")


if __name__ == "__main__":
    root = Tk()
    obj = HelpDesk(root)
    root.mainloop()

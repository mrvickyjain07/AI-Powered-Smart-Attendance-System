from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageDraw, ImageOps
from tkinter import messagebox
import mysql.connector
import os
import numpy as np
from datetime import datetime
from time import strftime
import io
import base64
from urllib.request import urlopen


class Developer:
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
        
        # Variables for animation
        self.text_alpha = 0
        self.photo_scale = 0.1
        
        # Create background image programmatically
        self.bg_photoimg = self.create_circuit_background(self.screen_width, self.screen_height)
        
        # Set background
        bg_label = Label(self.root, image=self.bg_photoimg)
        bg_label.place(x=0, y=0, width=self.screen_width, height=self.screen_height)
        
        # Main frame
        main_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        main_frame.place(x=self.screen_width//8, y=self.screen_height//8, 
                         width=self.screen_width*3//4, height=self.screen_height*3//4)
        
        # Title
        title_label = Label(main_frame, text="Developer Information", 
                            font=("Helvetica", 35, "bold"), bg="white", fg="blue")
        title_label.pack(pady=20)
        
        # Inner content frame with semi-transparent background
        content_frame = Frame(main_frame, bg="white")
        content_frame.pack(fill=BOTH, expand=True, padx=50, pady=20)
        
        # Profile photo frame
        profile_frame = Frame(content_frame, bg="white", bd=0)
        profile_frame.pack(side=LEFT, padx=30)
        
        # Create/load profile image
        self.photo_size = min(self.screen_height//2, self.screen_width//3)
        self.original_profile = self.load_profile_image(self.photo_size)
        self.profile_img_container = Label(profile_frame, bg="white")
        self.profile_img_container.pack(padx=20, pady=20)
        
        # Information frame
        info_frame = Frame(content_frame, bg="white", bd=0)
        info_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=30)
        
        # Developer information with styled text
        self.info_container = Frame(info_frame, bg="white")
        self.info_container.pack(pady=30)
        
        # Start animations
        self.animate_photo()
        self.animate_text_fade()
    
    def create_circuit_background(self, width, height):
        """Create a circuit board pattern background"""
        img = Image.new('RGB', (width, height), color='#001840')
        draw = ImageDraw.Draw(img)
        
        # Draw circuit-like lines
        for i in range(0, width, 20):
            # Horizontal lines
            if i % 40 == 0:
                draw.line([(0, i), (width, i)], fill='#003380', width=2)
            
            # Vertical lines
            if i % 80 == 0:
                draw.line([(i, 0), (i, height)], fill='#0066CC', width=2)
        
        # Draw some "nodes"
        for x in range(40, width, 80):
            for y in range(40, height, 80):
                if np.random.random() > 0.7:  # Only some positions get nodes
                    radius = np.random.randint(3, 8)
                    draw.ellipse((x-radius, y-radius, x+radius, y+radius), fill='#00CCFF')
                    
                    # Maybe draw connection to nearby node
                    if np.random.random() > 0.5:
                        draw.line([(x, y), (x+80, y)], fill='#00AAFF', width=2)
                    if np.random.random() > 0.5:
                        draw.line([(x, y), (x, y+80)], fill='#00AAFF', width=2)
        
        return ImageTk.PhotoImage(img)
    
    def load_profile_image(self, size):
        """Load profile image or create a placeholder if not found"""
        try:
            # Try to load from file first
            img_path = "new.png"
            if os.path.exists(img_path):
                img = Image.open(img_path)
                # Create a circular mask
                img = self.create_circular_image(img, size)
                return img
            else:
                # Create yellow background with profile image embedded
                return self.create_yellow_circle_profile(size)
        except Exception as e:
            print(f"Error loading profile image: {e}")
            return self.create_profile_placeholder(size)
    
    def create_yellow_circle_profile(self, size):
        """Create a profile image with yellow circle background"""
        # Create a yellow circle background
        img = Image.new('RGB', (size, size), color='white')
        draw = ImageDraw.Draw(img)
        
        # Draw yellow circle
        margin = 0
        draw.ellipse((margin, margin, size-margin, size-margin), fill='#ffff00')
        
        # Embed the image data for Vyankatesh Hanumante (hardcoded since we can't access external URLs)
        # This would normally be replaced with actual image loading
        try:
            # Create a placeholder for the profile
            placeholder = Image.new('RGBA', (size-40, size-40), (255, 255, 255, 0))
            draw = ImageDraw.Draw(placeholder)
            
            # Add initials as placeholder
            font_size = size // 5
            draw.text((placeholder.width//2-font_size, placeholder.height//2-font_size), 
                      "VH", fill='black', font_size=font_size*2)
            
            # Paste the placeholder onto the yellow background
            img.paste(placeholder, (20, 20), placeholder.convert('RGBA'))
            return img
        except Exception as e:
            print(f"Error creating custom profile: {e}")
            return self.create_profile_placeholder(size)
    
    def create_circular_image(self, img, size):
        """Create a circular image from a square one"""
        img = img.resize((size, size), Image.LANCZOS)
        
        # Create a circular mask
        mask = Image.new('L', (size, size), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, size, size), fill=255)
        
        # Apply the mask
        img_with_mask = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        img_with_mask.paste(img, (0, 0), mask)
        
        return img_with_mask
    
    def create_profile_placeholder(self, size):
        """Create a placeholder profile image"""
        # Create base image with gradient background
        img = Image.new('RGB', (size, size), color='#ffffff')
        draw = ImageDraw.Draw(img)
        
        # Create yellow circular background (to match the provided image)
        draw.ellipse((10, 10, size-10, size-10), fill='#ffff00')
        
        # Add text "VH" for Vyankatesh Hanumante
        font_size = size // 3
        draw.text((size//2-font_size//2, size//2-font_size//2), "VH", 
                 fill='black', font_size=font_size)
        
        return img
    
    def animate_photo(self):
        """Animate the profile photo to grow from small to full size"""
        if self.photo_scale < 1.0:
            self.photo_scale += 0.05
            size = int(self.photo_size * self.photo_scale)
            resized_img = self.original_profile.resize((size, size), Image.LANCZOS)
            photo = ImageTk.PhotoImage(resized_img)
            self.profile_img_container.config(image=photo)
            self.profile_img_container.image = photo
            self.root.after(50, self.animate_photo)
        else:
            # Add a border effect after animation completes
            photo = ImageTk.PhotoImage(self.original_profile)
            self.profile_img_container.config(image=photo, bd=5, relief=RIDGE)
            self.profile_img_container.image = photo
    
    def animate_text_fade(self):
        """Fade in the developer information text"""
        if self.text_alpha < 1.0:
            self.text_alpha += 0.05
            # Clear previous widgets
            for widget in self.info_container.winfo_children():
                widget.destroy()
                
            opacity = int(self.text_alpha * 255)
            color = f'#{opacity:02x}0000'  # Red fading in
            
            # Name (largest font)
            name_label = Label(self.info_container, text="Vyankatesh \nHanumante", 
                              font=("Arial", 25, "bold"), bg="white", fg=color)
            name_label.pack(pady=(0, 20))
            
            # Education
            edu_label = Label(self.info_container, text="T.Y B.Tech ENTC", 
                             font=("Arial", 24), bg="white", fg=color)
            edu_label.pack(pady=5)
            
            # Contact info
            contact_frame = Frame(self.info_container, bg="white")
            contact_frame.pack(pady=20)
            
            # Phone with icon
            phone_frame = Frame(contact_frame, bg="white")
            phone_frame.pack(fill=X, pady=5)
            phone_icon = Label(phone_frame, text="☎", font=("Arial", 20), bg="white", fg=color)
            phone_icon.pack(side=LEFT, padx=5)
            phone_label = Label(phone_frame, text="9373790076", font=("Arial", 18), bg="white", fg=color)
            phone_label.pack(side=LEFT, padx=10)
            
            # Email with icon
            email_frame = Frame(contact_frame, bg="white")
            email_frame.pack(fill=X, pady=5)
            email_icon = Label(email_frame, text="✉", font=("Arial", 20), bg="white", fg=color)
            email_icon.pack(side=LEFT, padx=5)
            email_label = Label(email_frame, text="vj937379@gmail.com", font=("Arial", 18), bg="white", fg=color)
            email_label.pack(side=LEFT, padx=10)
            
            # Motivational quote
            quote_frame = Frame(self.info_container, bg="white", bd=2, relief=GROOVE)
            quote_frame.pack(pady=30, fill=X)
            quote_label = Label(quote_frame, 
                              text='"Crafting intelligent solutions through\nthe power of innovation and code."', 
                              font=("Arial", 15, "italic"), bg="white", fg=color, justify=CENTER)
            quote_label.pack(pady=15, padx=10)
            
            self.root.after(50, self.animate_text_fade)
        else:
            # Final display with full color
            for widget in self.info_container.winfo_children():
                widget.destroy()
                
            # Name (largest font)
            name_label = Label(self.info_container, text="Vyankatesh Hanumante", 
                              font=("Arial", 25, "bold"), bg="white", fg="navy")
            name_label.pack(pady=(0, 20))
            
            # Education
            edu_label = Label(self.info_container, text="T.Y B.Tech ENTC", 
                             font=("Arial", 24), bg="white", fg="darkblue")
            edu_label.pack(pady=5)
            
            # Contact info
            contact_frame = Frame(self.info_container, bg="white")
            contact_frame.pack(pady=20)
            
            # Phone with icon
            phone_frame = Frame(contact_frame, bg="white")
            phone_frame.pack(fill=X, pady=5)
            phone_icon = Label(phone_frame, text="☎", font=("Arial", 20), bg="white", fg="crimson")
            phone_icon.pack(side=LEFT, padx=5)
            phone_label = Label(phone_frame, text="9373790076", font=("Arial", 18), bg="white", fg="black")
            phone_label.pack(side=LEFT, padx=10)
            
            # Email with icon
            email_frame = Frame(contact_frame, bg="white")
            email_frame.pack(fill=X, pady=5)
            email_icon = Label(email_frame, text="✉", font=("Arial", 20), bg="white", fg="crimson")
            email_icon.pack(side=LEFT, padx=5)
            email_label = Label(email_frame, text="vj937379@gmail.com", font=("Arial", 18), bg="white", fg="black")
            email_label.pack(side=LEFT, padx=10)
            
            # Motivational quote
            quote_frame = Frame(self.info_container, bg="#f0f8ff", bd=2, relief=GROOVE)
            quote_frame.pack(pady=30, fill=X)
            quote_label = Label(quote_frame, 
                              text='"Crafting intelligent solutions through\nthe power of innovation and code."', 
                              font=("Arial", 15, "italic"), bg="#f0f8ff", fg="darkblue", justify=CENTER)
            quote_label.pack(pady=15, padx=10)
            
            # # Add skills section
            # skills_frame = Frame(self.info_container, bg="white", bd=2, relief=RIDGE)
            # skills_frame.pack(pady=20, fill=X)
            
            # skills_title = Label(skills_frame, text="Technical Skills", font=("Arial", 15, "bold"), 
            #                    bg="white", fg="navy")
            # skills_title.pack(pady=(10, 3))
            
            # skills_text = Label(skills_frame, 
            #                   text="Python • Machine Learning • Face Recognition\nComputer Vision • GUI Development • Database Management", 
            #                   font=("Arial", 10), bg="white", fg="black", justify=CENTER)
            # skills_text.pack(pady=(0, 10))
            
            # # Add animated timestamp
            # self.timestamp_label = Label(self.info_container, bg="white", fg="grey", font=("Arial", 12))
            # self.timestamp_label.pack(pady=20)
            # self.update_time()
    
    # def update_time(self):
    #     """Update the timestamp with current time"""
    #     string_time = strftime("%H:%M:%S %p")
    #     string_date = strftime("%d-%m-%Y")
    #     self.timestamp_label.config(text=f"Last Updated: {string_date} at {string_time}")
    #     self.timestamp_label.after(1000, self.update_time)


if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()


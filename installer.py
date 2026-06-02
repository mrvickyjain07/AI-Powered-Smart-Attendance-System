#!/usr/bin/env python3
import os
import sys
import subprocess
import platform
import traceback
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import time
import shutil
import io
from contextlib import redirect_stdout, redirect_stderr

class InstallerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System Installer")
        self.root.geometry("700x500")
        self.root.resizable(True, True)
        
        # Set icon if available
        try:
            if os.path.exists("new_face_recognition.ico"):
                self.root.iconbitmap("new_face_recognition.ico")
        except:
            pass
        
        # Setup UI
        self.setup_ui()
        
        # Output capture
        self.output_capture = io.StringIO()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        header_label = ttk.Label(
            header_frame, 
            text="Face Recognition System Installation", 
            font=("Arial", 16, "bold")
        )
        header_label.pack(side=tk.LEFT)
        
        # Description
        desc_frame = ttk.LabelFrame(main_frame, text="Description", padding="10")
        desc_frame.pack(fill=tk.X, pady=(0, 10))
        
        desc_text = "This installer will set up the Face Recognition System on your computer.\n" \
                   "It will install required dependencies, create a database, and configure the application."
        
        desc_label = ttk.Label(desc_frame, text=desc_text, wraplength=650)
        desc_label.pack(fill=tk.X)
        
        # Requirements
        req_frame = ttk.LabelFrame(main_frame, text="System Requirements", padding="10")
        req_frame.pack(fill=tk.X, pady=(0, 10))
        
        reqs = [
            "✓ Python 3.8 or higher",
            "✓ MySQL Database",
            "✓ Webcam",
            "✓ Internet connection (for downloading dependencies)"
        ]
        
        for req in reqs:
            req_label = ttk.Label(req_frame, text=req)
            req_label.pack(anchor=tk.W)
        
        # Options
        options_frame = ttk.LabelFrame(main_frame, text="Installation Options", padding="10")
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Create desktop shortcut option
        self.create_shortcut_var = tk.BooleanVar(value=True)
        create_shortcut_cb = ttk.Checkbutton(
            options_frame,
            text="Create desktop shortcut",
            variable=self.create_shortcut_var
        )
        create_shortcut_cb.pack(anchor=tk.W)
        
        # Start after installation option
        self.start_after_var = tk.BooleanVar(value=True)
        start_after_cb = ttk.Checkbutton(
            options_frame,
            text="Start application after installation",
            variable=self.start_after_var
        )
        start_after_cb.pack(anchor=tk.W)
        
        # Log output
        log_frame = ttk.LabelFrame(main_frame, text="Installation Log", padding="10")
        log_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.log_text = scrolledtext.ScrolledText(log_frame, width=80, height=10)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        self.log_text.config(state=tk.DISABLED)
        
        # Buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X)
        
        self.progress = ttk.Progressbar(btn_frame, orient=tk.HORIZONTAL, length=480, mode='indeterminate')
        self.progress.pack(side=tk.LEFT, padx=(0, 10))
        
        self.install_btn = ttk.Button(btn_frame, text="Install", command=self.start_installation)
        self.install_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.exit_btn = ttk.Button(btn_frame, text="Exit", command=self.root.destroy)
        self.exit_btn.pack(side=tk.LEFT)
    
    def log(self, message):
        """Add message to log widget"""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.root.update()
    
    def start_installation(self):
        """Start the installation process in a separate thread"""
        self.install_btn.config(state=tk.DISABLED)
        self.progress.start()
        
        # Clear log
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
        
        # Start installation thread
        threading.Thread(target=self.installation_process, daemon=True).start()
    
    def installation_process(self):
        """Run the full installation process"""
        try:
            self.log("Starting installation process...")
            
            # Check Python version
            self.log("Checking Python version...")
            if not self.check_python_version():
                self.installation_complete(False)
                return
            
            # Check for MySQL
            self.log("Checking for MySQL...")
            if not self.check_mysql():
                self.log("WARNING: MySQL may not be installed or running.")
                self.log("You will need to install MySQL before using the application.")
                response = messagebox.askquestion("MySQL not found", 
                                                "MySQL may not be installed or running. Continue anyway?")
                if response != 'yes':
                    self.installation_complete(False)
                    return
            
            # Create virtual environment
            self.log("Setting up virtual environment...")
            if not self.create_virtual_env():
                self.installation_complete(False)
                return
            
            # Install dependencies
            self.log("Installing dependencies (this may take a while)...")
            if not self.install_dependencies():
                self.installation_complete(False)
                return
            
            # Set up database
            self.log("Setting up database...")
            if not self.setup_database():
                self.log("WARNING: Database setup failed. You may need to configure it manually.")
            
            # Check directories
            self.log("Creating necessary directories...")
            self.check_directories()
            
            # Create shortcuts if selected
            if self.create_shortcut_var.get() and platform.system() == "Windows":
                self.log("Creating shortcuts...")
                self.create_shortcuts()
            
            # Installation complete
            success = True
            self.installation_complete(success)
            
            # Start application if selected
            if success and self.start_after_var.get():
                self.log("Starting application...")
                self.start_application()
            
        except Exception as e:
            self.log(f"ERROR: {str(e)}")
            traceback.print_exc()
            self.installation_complete(False)
    
    def check_python_version(self):
        """Check if Python version is 3.8 or higher"""
        if sys.version_info < (3, 8):
            self.log("ERROR: Python 3.8 or higher is required")
            self.log(f"Current version: {sys.version}")
            return False
        self.log(f"Python version: {sys.version.split()[0]} ✓")
        return True
    
    def check_mysql(self):
        """Check if MySQL is installed and running"""
        try:
            # Try to import MySQL connector
            import mysql.connector
            self.log("MySQL connector found ✓")
            
            # Try to connect to MySQL server with default settings
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="",  # Default empty password
                    connect_timeout=5
                )
                conn.close()
                self.log("MySQL connection successful ✓")
                return True
            except:
                try:
                    # Try with common default password
                    conn = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="root",
                        connect_timeout=5
                    )
                    conn.close()
                    self.log("MySQL connection successful ✓")
                    return True
                except:
                    self.log("Could not connect to MySQL server")
                    return False
        except ImportError:
            self.log("MySQL connector not found")
            return False
    
    def create_virtual_env(self):
        """Create a virtual environment for the application"""
        try:
            venv_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".venv")
            
            # Check if virtual environment already exists
            if os.path.exists(venv_dir):
                self.log("Virtual environment already exists ✓")
                return True
            
            # Create virtual environment
            subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
            self.log("Virtual environment created ✓")
            
            return True
        except subprocess.CalledProcessError as e:
            self.log(f"Failed to create virtual environment: {str(e)}")
            return False
    
    def get_pip_path(self):
        """Get the path to pip in the virtual environment"""
        if platform.system() == "Windows":
            return os.path.join(".venv", "Scripts", "pip")
        else:
            return os.path.join(".venv", "bin", "pip")
    
    def get_python_path(self):
        """Get the path to python in the virtual environment"""
        if platform.system() == "Windows":
            return os.path.join(".venv", "Scripts", "python")
        else:
            return os.path.join(".venv", "bin", "python")
    
    def install_dependencies(self):
        """Install required dependencies"""
        try:
            pip_path = self.get_pip_path()
            
            # Update pip first
            subprocess.check_call([pip_path, "install", "--upgrade", "pip"])
            self.log("Pip updated ✓")
            
            # Install from requirements.txt
            if os.path.exists("requirements.txt"):
                subprocess.check_call([pip_path, "install", "-r", "requirements.txt"])
                self.log("Dependencies installed from requirements.txt ✓")
            else:
                # Get dependencies from setup.py
                self.log("requirements.txt not found, installing from setup.py...")
                subprocess.check_call([pip_path, "install", "-e", "."])
                self.log("Dependencies installed from setup.py ✓")
            
            return True
        except subprocess.CalledProcessError as e:
            self.log(f"Failed to install dependencies: {str(e)}")
            return False
    
    def setup_database(self):
        """Set up the database"""
        try:
            # Run the database setup part from install.py
            python_path = self.get_python_path()
            
            # Import the necessary modules from the virtual environment
            cmd = [
                python_path, 
                "-c", 
                """
import os
import sys
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

try:
    conn = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        auth_plugin=DB_CONFIG["auth_plugin"]
    )
    cursor = conn.cursor()
    
    # Create database if it doesn't exist
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
    print(f"Database '{DB_CONFIG['database']}' created or already exists")
    
    # Use the database
    cursor.execute(f"USE {DB_CONFIG['database']}")
    
    # Create tables from SQL file if it exists
    if os.path.exists("wit_faculty_db.sql"):
        with open("wit_faculty_db.sql", "r") as sql_file:
            sql_script = sql_file.read()
            if sql_script.strip():  # Only execute if not empty
                for statement in sql_script.split(';'):
                    if statement.strip():
                        cursor.execute(statement)
                conn.commit()
                print("Database tables created from SQL file")
    
    cursor.close()
    conn.close()
    sys.exit(0)
except Exception as e:
    print(f"Database setup error: {e}")
    sys.exit(1)
                """
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.log(result.stdout)
                self.log("Database setup completed ✓")
                return True
            else:
                self.log(f"Database setup failed: {result.stderr}")
                return False
                
        except Exception as e:
            self.log(f"Database setup error: {str(e)}")
            return False
    
    def check_directories(self):
        """Create necessary directories if they don't exist"""
        directories = ["dataset", "images"]
        
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
                self.log(f"Created directory: {directory} ✓")
            else:
                self.log(f"Directory already exists: {directory} ✓")
    
    def create_shortcuts(self):
        """Create shortcuts for the application"""
        try:
            # Check if the create_shortcuts.py file exists
            if os.path.exists("create_shortcuts.py"):
                python_path = self.get_python_path()
                subprocess.check_call([python_path, "create_shortcuts.py"])
                self.log("Shortcuts created successfully ✓")
                return True
            else:
                self.log("Shortcut creation script not found")
                return False
        except subprocess.CalledProcessError as e:
            self.log(f"Failed to create shortcuts: {str(e)}")
            return False
    
    def start_application(self):
        """Start the application after installation"""
        try:
            python_path = self.get_python_path()
            
            if os.path.exists("run_app.py"):
                # Start the application in a new process
                subprocess.Popen([python_path, "run_app.py"])
                self.log("Application started ✓")
                return True
            elif os.path.exists("main.py"):
                # If run_app.py doesn't exist, try main.py directly
                subprocess.Popen([python_path, "main.py"])
                self.log("Application started ✓")
                return True
            else:
                self.log("Application startup file not found")
                return False
        except Exception as e:
            self.log(f"Failed to start application: {str(e)}")
            return False
    
    def installation_complete(self, success):
        """Handle completion of installation"""
        self.progress.stop()
        self.install_btn.config(state=tk.NORMAL)
        
        if success:
            self.log("\nInstallation completed successfully!")
            self.log("You can now run the application with: python run_app.py")
            messagebox.showinfo("Installation Complete", 
                               "Installation completed successfully!\n\n"
                               "You can now run the application with: python run_app.py")
        else:
            self.log("\nInstallation completed with errors!")
            messagebox.showerror("Installation Failed", 
                                "Installation failed. Please check the log for details.")

def create_executable_installer():
    """Function to create a standalone executable with PyInstaller"""
    # This function is used when building the executable with PyInstaller
    pass

if __name__ == "__main__":
    root = tk.Tk()
    app = InstallerGUI(root)
    root.mainloop() 
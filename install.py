#!/usr/bin/env python3
import os
import sys
import subprocess
import platform
import traceback
import mysql.connector
from mysql.connector import Error

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    if sys.version_info < (3, 8):
        print("Python 3.8 or higher is required")
        return False
    return True

def install_dependencies():
    """Install required dependencies"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("Failed to install dependencies")
        return False

def setup_database():
    """Set up MySQL database"""
    print("Setting up database...")
    
    try:
        # Import config after dependencies are installed
        from config import DB_CONFIG
        
        # Try to connect with existing configuration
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
            return True
            
        except Error as e:
            print(f"Database connection error: {e}")
            print("Please update your database credentials in config.py and try again")
            return False
            
    except ImportError:
        print("Could not import config module. Make sure all dependencies are installed.")
        return False

def check_for_dataset_directory():
    """Check if dataset directory exists, create if not"""
    if not os.path.exists("dataset"):
        os.makedirs("dataset")
        print("Created dataset directory")
    else:
        print("Dataset directory already exists")

def main():
    print("=" * 60)
    print("Face Recognition System Installation")
    print("=" * 60)
    
    if not check_python_version():
        return
    
    if not install_dependencies():
        return
    
    check_for_dataset_directory()
    
    if setup_database():
        print("\nInstallation completed successfully!")
        print("\nYou can now run the application with: python main.py")
    else:
        print("\nInstallation completed with warnings. Please fix the issues above and try again.")
    
    print("=" * 60)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("An unexpected error occurred during installation:")
        print(str(e))
        traceback.print_exc() 
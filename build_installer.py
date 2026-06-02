#!/usr/bin/env python3
import os
import sys
import subprocess
import platform
import shutil

def check_pyinstaller():
    """Check if PyInstaller is installed, install if not"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "show", "pyinstaller"], 
                             stdout=subprocess.DEVNULL, 
                             stderr=subprocess.DEVNULL)
        print("PyInstaller is already installed ✓")
        return True
    except subprocess.CalledProcessError:
        print("PyInstaller not found. Installing...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("PyInstaller installed successfully ✓")
            return True
        except subprocess.CalledProcessError:
            print("Failed to install PyInstaller")
            return False

def build_executable():
    """Build the executable installer"""
    # Ensure we have the spec file
    if not os.path.exists("installer.spec"):
        print("installer.spec not found!")
        return False
    
    # Run PyInstaller
    try:
        print("Building executable (this may take a while)...")
        subprocess.check_call([sys.executable, "-m", "PyInstaller", "installer.spec", "--clean"])
        print("Executable built successfully ✓")
        
        # Check if build was successful
        exe_name = "Face_Recognition_System_Installer.exe" if platform.system() == "Windows" else "Face_Recognition_System_Installer"
        if os.path.exists(os.path.join("dist", exe_name)):
            print(f"Installer created: dist/{exe_name}")
            return True
        else:
            print("Build completed but executable not found!")
            return False
    except subprocess.CalledProcessError as e:
        print(f"Failed to build executable: {e}")
        return False

def main():
    print("=" * 60)
    print("Building Face Recognition System Installer")
    print("=" * 60)
    
    if not check_pyinstaller():
        print("Cannot proceed without PyInstaller")
        sys.exit(1)
    
    if build_executable():
        print("\nBuild completed successfully!")
        print("\nYou can distribute the executable from the 'dist' folder")
    else:
        print("\nBuild failed!")
        sys.exit(1)
    
    print("=" * 60)

if __name__ == "__main__":
    main() 
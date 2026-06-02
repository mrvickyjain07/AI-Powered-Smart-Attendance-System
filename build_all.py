#!/usr/bin/env python3
import os
import sys
import subprocess
import platform
import shutil
import time

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    if sys.version_info < (3, 8):
        print("Python 3.8 or higher is required")
        return False
    print(f"Python version: {sys.version.split()[0]} ✓")
    return True

def check_required_modules():
    """Check if required modules for building are installed"""
    modules = ["pyinstaller"]
    missing = []
    
    for module in modules:
        try:
            __import__(module)
        except ImportError:
            missing.append(module)
    
    if missing:
        print(f"Missing required modules: {', '.join(missing)}")
        print("Installing missing modules...")
        
        for module in missing:
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", module])
                print(f"Installed {module} ✓")
            except subprocess.CalledProcessError:
                print(f"Failed to install {module}")
                return False
    
    return True

def build_executable():
    """Build the executable installer"""
    print("Building executable installer...")
    
    # Create the spec file if it doesn't exist
    if not os.path.exists("installer.spec"):
        print("installer.spec not found. Creating...")
        
        # List all Python files
        py_files = [f for f in os.listdir() if f.endswith('.py')]
        
        # List all important data files
        data_files = [
            'new_face_recognition.ico',
            'requirements.txt',
            'setup.py',
            'config.py',
            'README.md',
            'haarcascade_frontalface_default.xml',
            'wit_faculty_db.sql',
            'logo.png',
            'new.png',
            'classifier.xml'
        ]
        
        # Filter existing files
        data_files = [f for f in data_files if os.path.exists(f)]
        
        # Create the spec file
        with open("installer.spec", "w") as f:
            f.write("# -*- mode: python ; coding: utf-8 -*-\n\n")
            f.write("block_cipher = None\n\n")
            
            f.write("a = Analysis(\n")
            f.write("    ['installer.py'],\n")
            f.write("    pathex=[],\n")
            f.write("    binaries=[],\n")
            f.write("    datas=[\n")
            
            # Add data files
            for data_file in data_files:
                f.write(f"        ('{data_file}', '.'),\n")
            
            f.write("    ],\n")
            f.write("    hiddenimports=['PIL', 'cv2', 'numpy', 'tkinter', 'mysql.connector', 'dlib', 'face_recognition', 'imutils', 'tqdm'],\n")
            f.write("    hookspath=[],\n")
            f.write("    hooksconfig={},\n")
            f.write("    runtime_hooks=[],\n")
            f.write("    excludes=[],\n")
            f.write("    win_no_prefer_redirects=False,\n")
            f.write("    win_private_assemblies=False,\n")
            f.write("    cipher=block_cipher,\n")
            f.write("    noarchive=False,\n")
            f.write(")\n\n")
            
            f.write("pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)\n\n")
            
            f.write("exe = EXE(\n")
            f.write("    pyz,\n")
            f.write("    a.scripts,\n")
            f.write("    a.binaries,\n")
            f.write("    a.zipfiles,\n")
            f.write("    a.datas,\n")
            f.write("    [],\n")
            f.write("    name='Face_Recognition_System_Installer',\n")
            f.write("    debug=False,\n")
            f.write("    bootloader_ignore_signals=False,\n")
            f.write("    strip=False,\n")
            f.write("    upx=True,\n")
            f.write("    upx_exclude=[],\n")
            f.write("    runtime_tmpdir=None,\n")
            f.write("    console=False,\n")
            f.write("    disable_windowed_traceback=False,\n")
            f.write("    argv_emulation=False,\n")
            f.write("    target_arch=None,\n")
            f.write("    codesign_identity=None,\n")
            f.write("    entitlements_file=None,\n")
            
            if os.path.exists("new_face_recognition.ico"):
                f.write("    icon='new_face_recognition.ico',\n")
            
            f.write(")")
        
        print("installer.spec created ✓")
    
    # Run PyInstaller
    try:
        print("Running PyInstaller (this may take a while)...")
        subprocess.check_call([sys.executable, "-m", "PyInstaller", "installer.spec", "--clean"])
        print("PyInstaller completed successfully ✓")
        
        # Check if the executable was created
        exe_name = "Face_Recognition_System_Installer.exe" if platform.system() == "Windows" else "Face_Recognition_System_Installer"
        exe_path = os.path.join("dist", exe_name)
        
        if os.path.exists(exe_path):
            print(f"Executable created: {exe_path} ✓")
            
            # Create a README file in the dist directory
            readme_path = os.path.join("dist", "README.txt")
            with open(readme_path, "w") as f:
                f.write("Face Recognition System Installer\n")
                f.write("================================\n\n")
                f.write("This is a standalone installer for the Face Recognition System.\n\n")
                f.write("To install the application:\n")
                f.write("1. Run the executable Face_Recognition_System_Installer.exe\n")
                f.write("2. Follow the on-screen instructions\n")
                f.write("3. After installation, you can run the application from the desktop shortcut\n")
                f.write("   or by running run_app.py in the installation directory\n\n")
                f.write("For troubleshooting, please refer to the README.md file included with the application.\n")
            
            print(f"README created: {readme_path} ✓")
            return True
        else:
            print(f"Error: Executable was not created at {exe_path}")
            return False
    except subprocess.CalledProcessError as e:
        print(f"Error running PyInstaller: {e}")
        return False

def main():
    print("=" * 70)
    print("Face Recognition System - All-in-One Build Script")
    print("=" * 70)
    print()
    
    start_time = time.time()
    
    if not check_python_version():
        print("Build failed: Python version requirement not met")
        sys.exit(1)
    
    if not check_required_modules():
        print("Build failed: Required modules could not be installed")
        sys.exit(1)
    
    if not build_executable():
        print("Build failed: Could not create executable")
        sys.exit(1)
    
    end_time = time.time()
    duration = end_time - start_time
    
    print()
    print(f"Build completed successfully in {duration:.2f} seconds!")
    print()
    print("You can find the executable installer in the 'dist' directory.")
    print("=" * 70)

if __name__ == "__main__":
    main() 
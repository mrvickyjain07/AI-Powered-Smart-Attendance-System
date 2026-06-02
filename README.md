# Face Recognition System

A sophisticated face recognition system with a modern GUI, built using Python, dlib, and MySQL database integration.

## Features

- **Student Management**: Add, update, delete, and manage student records
- **Face Recognition**: Advanced face detection and recognition using dlib for accurate identification
- **Training Module**: Train the system with student faces for improved recognition

## System Requirements

- Python 3.8+
- MySQL Database
- Webcam

## Installation

### Standalone Installer (Recommended)

#### Using the Installer

1. Download the latest installer from the releases page.
2. Run the installer executable (`Face_Recognition_System_Installer.exe` on Windows).
3. Follow the on-screen instructions to complete the installation.

#### Building the Installer

If you want to build the installer yourself:

1. Make sure you have Python 3.8+ installed.
2. On Windows, run `build_installer.bat`.
3. On Linux/Mac, run `chmod +x build_installer.sh && ./build_installer.sh`.
4. The installer will be created in the `dist` folder.

### Easy Installation

#### Windows

1. Double-click on `install.bat`
2. Follow the on-screen instructions

#### Linux/Mac

1. Open terminal in the project directory
2. Run: `chmod +x install.sh && ./install.sh`
3. Follow the on-screen instructions

### Manual Installation

1. Clone this repository:

   ```
   git clone <repository-url>
   ```

2. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

3. Make sure you have MySQL installed and running.

4. Create a MySQL database named `face_recognizer`.

5. The system will automatically create the necessary tables on first run.

### Using setup.py

For developers who want to install the package:

```
pip install -e .
```

## Usage

1. Run the main application:

   ```
   python main.py
   ```

2. Use the student management section to add students to the system.

3. Capture face samples for each student using the "Generate Dataset" option.

4. Train the system using the "Train Data" feature.

5. Start the face recognition to identify students.

## System Components

### Main Modules

- **main.py**: Main application entry point with the dashboard GUI
- **student.py**: Student management module with CRUD operations
- **train.py**: Face recognition model training module
- **face_recognition.py**: Face detection and recognition module

### Database Structure

- **student**: Stores student information

## How It Works

1. **Student Registration**:

   - Add student details to the database
   - Capture face images for the student
   - Store images in the dataset directory

2. **Training**:

   - System processes the dataset images
   - Creates feature encodings using dlib
   - Stores the trained model

3. **Recognition**:
   - Camera captures real-time video
   - Faces are detected and compared with the trained model
   - Upon recognition, student information is displayed

## Troubleshooting

If you encounter issues with face recognition:

1. Ensure proper lighting conditions when capturing student images
2. Make sure the student is looking directly at the camera
3. Train the system with multiple images of each student for better accuracy
4. Check that the database connection details are correct

### Installation Issues

If you encounter issues during installation:

1. Make sure you have Python 3.8 or higher installed
2. Check that MySQL is properly installed and running
3. Update the database credentials in `config.py` if needed
4. For dlib installation issues on Windows, you may need to install Visual C++ Build Tools

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- OpenCV for computer vision capabilities
- dlib for advanced face recognition
- MySQL for database management
- Tkinter for the graphical user interface

@echo off
echo Face Recognition System Installation
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    echo Please install Python 3.8 or higher from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

REM Check Python version
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)"
if %errorlevel% neq 0 (
    echo You need Python 3.8 or higher.
    echo Current Python version is:
    python --version
    pause
    exit /b 1
)

REM Create and activate virtual environment
echo Creating virtual environment...
python -m venv .venv
call .venv\Scripts\activate

REM Run the installation script
echo Running installation script...
python install.py

echo.
echo If no errors were reported, the installation was successful.
echo You can now run the application with: python main.py
echo.
pause 
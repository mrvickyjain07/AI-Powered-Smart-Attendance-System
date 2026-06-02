#!/bin/bash

echo "Face Recognition System Installation"
echo "===================================="
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed or not in PATH."
    echo "Please install Python 3.8 or higher."
    exit 1
fi

# Check Python version
python3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)"
if [ $? -ne 0 ]; then
    echo "You need Python 3.8 or higher."
    echo "Current Python version is:"
    python3 --version
    exit 1
fi

# Create and activate virtual environment
echo "Creating virtual environment..."
python3 -m venv .venv
source .venv/bin/activate

# Make sure pip is up to date
pip install --upgrade pip

# Run the installation script
echo "Running installation script..."
python install.py

echo
echo "If no errors were reported, the installation was successful."
echo "You can now run the application with: python main.py"
echo

# Make the script executable
chmod +x install.py
chmod +x main.py 
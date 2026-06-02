import tkinter as tk
import os

def test_icon():
    """Test if the icon file can be loaded correctly"""
    root = tk.Tk()
    root.title("Icon Test")
    root.geometry("400x300")
    
    # Get icon path using relative path
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'new_face_recognition.ico')
    print(f"Looking for icon at: {icon_path}")
    
    if os.path.exists(icon_path):
        print(f"Icon file found at: {icon_path}")
        try:
            root.iconbitmap(icon_path)
            print("Icon set successfully!")
            status_label = tk.Label(root, text="Icon loaded successfully!", fg="green", font=("Arial", 14))
            status_label.pack(pady=20)
        except Exception as e:
            print(f"Error setting icon: {str(e)}")
            status_label = tk.Label(root, text=f"Error: {str(e)}", fg="red", font=("Arial", 14))
            status_label.pack(pady=20)
    else:
        print(f"Icon file not found at: {icon_path}")
        status_label = tk.Label(root, text=f"Icon not found at: {icon_path}", fg="red", font=("Arial", 14))
        status_label.pack(pady=20)
    
    # Button to close the test
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    test_icon() 
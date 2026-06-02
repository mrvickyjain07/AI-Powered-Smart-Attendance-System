from PIL import Image, ImageDraw, ImageFont
import os

def create_face_recognition_icon():
    """Create a custom icon for the Face Recognition App"""
    # Create a base square image (256x256 pixels)
    size = (256, 256)
    icon = Image.new('RGBA', size, color=(0, 0, 0, 0))
    draw = ImageDraw.Draw(icon)
    
    # Draw a blue circular background
    circle_color = (41, 128, 185)  # Blue
    draw.ellipse([(16, 16), (240, 240)], fill=circle_color)
    
    # Draw a face outline
    face_color = (255, 255, 255)  # White
    draw.ellipse([(66, 56), (190, 180)], outline=face_color, width=6)
    
    # Draw facial recognition grid lines
    grid_color = (255, 255, 255, 180)  # Semi-transparent white
    
    # Horizontal lines
    draw.line([(66, 89), (190, 89)], fill=grid_color, width=2)
    draw.line([(66, 118), (190, 118)], fill=grid_color, width=2)
    draw.line([(66, 147), (190, 147)], fill=grid_color, width=2)
    
    # Vertical lines
    draw.line([(95, 56), (95, 180)], fill=grid_color, width=2)
    draw.line([(128, 56), (128, 180)], fill=grid_color, width=2)
    draw.line([(161, 56), (161, 180)], fill=grid_color, width=2)
    
    # Draw eyes
    eye_color = (255, 255, 255)  # White
    draw.ellipse([(88, 89), (108, 109)], fill=eye_color)
    draw.ellipse([(148, 89), (168, 109)], fill=eye_color)
    
    # Draw pupils
    pupil_color = (41, 128, 185)  # Blue
    draw.ellipse([(94, 95), (102, 103)], fill=pupil_color)
    draw.ellipse([(154, 95), (162, 103)], fill=pupil_color)
    
    # Add a scan line effect
    scan_color = (52, 231, 228, 180)  # Cyan with transparency
    draw.rectangle([(66, 110), (190, 116)], fill=scan_color)
    
    # Save as ICO
    icon.save('new_face_recognition.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print(f"Icon created successfully: {os.path.abspath('new_face_recognition.ico')}")
    
    return 'new_face_recognition.ico'

if __name__ == "__main__":
    icon_path = create_face_recognition_icon()
    print(f"Icon saved to: {icon_path}")
    print("To use this icon, update the icon_path in main.py to 'new_face_recognition.ico'") 
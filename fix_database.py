import mysql.connector

def fix_database():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            username="root",
            password="Sachita@3112",
            database="face_recognizer"
        )
        
        cursor = conn.cursor()
        
        # Drop existing table
        cursor.execute("DROP TABLE IF EXISTS student")
        
        # Create table with complete structure and correct field order
        cursor.execute("""
            CREATE TABLE student (
                Dep VARCHAR(50),
                course VARCHAR(50),
                year VARCHAR(20),
                semester VARCHAR(20),
                Student_Id BIGINT PRIMARY KEY,
                Student_Name VARCHAR(50),
                class_div VARCHAR(10),
                Roll_No VARCHAR(20),
                gender VARCHAR(20),
                dob VARCHAR(20),
                email VARCHAR(50),
                phone VARCHAR(20),
                address VARCHAR(100),
                teacher VARCHAR(50),
                photoSample VARCHAR(10)
            )
        """)
        
        # Insert sample student with ID=1 for easier face recognition
        cursor.execute("""
            INSERT INTO student (
                Dep, course, year, semester, Student_Id, Student_Name, class_div,
                Roll_No, gender, dob, email, phone, address, teacher, photoSample
            ) VALUES (
                'ENTC', 'TE', '2023-24', 'Semester 6', 1, 
                'Student', 'A', '18', 'Male', '11/03/2003', 
                'vj93737@gmail.com', '9373790076', 'WIT BOYS HOSTEL', 'Patnaik Sir', 'Yes'
            )
        """)
        
        conn.commit()
        print("Database updated with complete student information!")
        
        cursor.close()
        conn.close()
        
    except mysql.connector.Error as e:
        print(f"Database Error: {e}")

if __name__ == "__main__":
    fix_database() 
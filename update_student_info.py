import mysql.connector
import argparse

def update_student_info(student_id=1, name="Vyankatesh Hanumante", student_id_value=2204111040, roll_no=18):
    try:
        # Connect to the database
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Sachita@3112",
            database="face_recognizer"
        )
        cursor = conn.cursor()
        
        # Update the student record
        cursor.execute("""UPDATE student SET 
                          Student_Name=%s, 
                          Student_Id=%s, 
                          Roll_No=%s 
                          WHERE id=%s""", 
                       (name, student_id_value, roll_no, student_id))
        
        conn.commit()
        print(f"Successfully updated student information:")
        print(f"Name: {name}")
        print(f"Student ID: {student_id_value}")
        print(f"Roll No: {roll_no}")
        
        # Verify the update
        cursor.execute("SELECT * FROM student WHERE id=%s", (student_id,))
        student = cursor.fetchone()
        if student:
            print("\nUpdated Record:")
            print(student)
        else:
            print(f"Warning: Could not find student with ID {student_id} after update")
        
        conn.close()
        
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
        
        # Try alternative update method if the first one fails
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Sachita@3112",
                database="face_recognizer"
            )
            cursor = conn.cursor()
            
            cursor.execute("""UPDATE student SET 
                            Student_Name=%s, 
                            Roll_No=%s 
                            WHERE Student_Id=%s""", 
                        (name, roll_no, student_id_value))
            
            if cursor.rowcount == 0:
                # Try creating a new record if update fails
                print("Trying to create a new record...")
                cursor.execute("""INSERT INTO student (
                                Dep, course, year, semester, Student_Id, Student_Name, 
                                class_div, Roll_No, gender, dob, email, phone, address, 
                                teacher, photoSample) VALUES (
                                'ENTC', 'TE', '2023-24', 'Semester 6', %s, %s, 
                                'A', %s, 'Male', '11/03/2003', 'vj93737@gmail.com', 
                                '9373790076', 'WIT BOYS HOSTEL', 'Patnaik Sir', 'Yes')""", 
                            (student_id_value, name, roll_no))
            
            conn.commit()
            print(f"Successfully updated student information using alternative method")
            print(f"Name: {name}")
            print(f"Student ID: {student_id_value}")
            print(f"Roll No: {roll_no}")
            
            conn.close()
            
        except mysql.connector.Error as err2:
            print(f"Second attempt also failed: {err2}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Update student information in database')
    parser.add_argument('--id', type=int, default=1, help='Database ID of the student')
    parser.add_argument('--name', type=str, default='Vyankatesh Hanumante', help='Student name')
    parser.add_argument('--student_id', type=int, default=2204111040, help='Student ID/registration number')
    parser.add_argument('--roll', type=int, default=18, help='Roll number')
    
    args = parser.parse_args()
    
    update_student_info(args.id, args.name, args.student_id, args.roll) 
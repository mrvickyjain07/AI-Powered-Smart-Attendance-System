import mysql.connector

def check_database():
    try:
        # Connect to the database
        conn = mysql.connector.connect(
            host="localhost",
            username="root",
            password="Sachita@3112",
            database="face_recognizer"
        )
        
        cursor = conn.cursor()
        
        # Get table structure
        cursor.execute("DESCRIBE student")
        columns = cursor.fetchall()
        
        print("=== Student Table Structure ===")
        print("Field                Type                Null  Key  Default  Extra")
        print("-" * 80)
        for column in columns:
            col0 = column[0] if column[0] else ""
            col1 = column[1] if column[1] else ""
            col2 = column[2] if column[2] else ""
            col3 = column[3] if column[3] else ""
            col4 = column[4] if column[4] else ""
            col5 = column[5] if column[5] else ""
            print(f"{col0:<20} {col1:<20} {col2:<5} {col3:<4} {col4:<8} {col5}")
        
        # Fetch student data
        cursor.execute("SELECT * FROM student")
        students = cursor.fetchall()
        field_names = [column[0] for column in cursor.description]
        
        # Print student data
        if students:
            print("\n=== Student Records ===")
            for student in students:
                print("\nStudent Details:")
                print("-" * 50)
                for i, field in enumerate(field_names):
                    print(f"{field:<15}: {student[i] if student[i] else 'None'}")
        else:
            print("\nNo student records found.")
        
        cursor.close()
        conn.close()
        
    except mysql.connector.Error as e:
        print(f"Database Error: {e}")

if __name__ == "__main__":
    check_database() 
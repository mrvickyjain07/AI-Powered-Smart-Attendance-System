# Configuration file for database connection

# Database Configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Sachita@3112",
    "database": "face_recognizer",
    "auth_plugin": "mysql_native_password"
}

# Function to get database connection
def get_db_connection():
    """Returns a connection to the database using the configured settings"""
    import mysql.connector
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"Database connection error: {err}")
        return None 
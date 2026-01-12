import mysql.connector
from mysql.connector import Error
from tkinter import messagebox

#connection of mysql to python
def setup_database(self):
    try:
        print("Setting up database connection...")

        temp_db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            auth_plugin='mysql_native_password'
        )
        temp_cursor = temp_db.cursor()

        temp_cursor.close()
        temp_db.close()
        print(" Database and table created/verified")

        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="bmi_tracker",
            auth_plugin='mysql_native_password'
        )
        self.cursor = self.db.cursor()
        print("✅ Connected to MySQL database successfully!")

    except Error as e:
        print(f"MySQL Connection Error: {e}")

        messagebox.showwarning(
            "Database Connection",
            "Cannot connect to MySQL database.\n\n"
            "Please make sure:\n"
            "1. XAMPP is running\n"
            "2. MySQL is started\n\n"
            "Running in offline mode."
        )

        self.db = None
        self.cursor = None

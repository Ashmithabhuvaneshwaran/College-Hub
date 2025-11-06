import pymysql

# Database connection settings from Django settings
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'Ashmi',
    'database': 'django',
    'charset': 'utf8mb4'
}

def check_table_structure():
    """Check the actual structure of Staff and CustomUser tables"""
    
    try:
        # Connect to MySQL
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("Connected to MySQL database")
        
        # Check CustomUser table structure
        print("\n=== main_app_customuser table ===")
        cursor.execute("DESCRIBE main_app_customuser")
        for row in cursor.fetchall():
            print(f"  {row[0]:20} {row[1]:15} Null:{row[2]:5} Key:{row[3]:5} Default:{row[4]}")
        
        # Check Staff table structure
        print("\n=== main_app_staff table ===")
        cursor.execute("DESCRIBE main_app_staff")
        for row in cursor.fetchall():
            print(f"  {row[0]:20} {row[1]:15} Null:{row[2]:5} Key:{row[3]:5} Default:{row[4]}")
        
        # Check current data
        print("\n=== Current staff data ===")
        cursor.execute("""
            SELECT 
                u.id,
                u.email,
                u.first_name,
                u.last_name,
                s.id as staff_id,
                s.course_id
            FROM main_app_customuser u
            LEFT JOIN main_app_staff s ON s.admin_id = u.id
            WHERE u.email = %s
        """, ('kanishkakanagaraj23102005@gmail.com',))
        
        result = cursor.fetchone()
        if result:
            user_id, email, first_name, last_name, staff_id, course_id = result
            print(f"  User ID: {user_id}")
            print(f"  Email: {email}")
            print(f"  Current name: '{first_name}' '{last_name}'")
            print(f"  Staff ID: {staff_id}")
            print(f"  Course ID: {course_id}")
        else:
            print("  No data found")
        
    except pymysql.Error as e:
        print(f"❌ MySQL Error: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if 'connection' in locals():
            connection.close()
            print("\nDatabase connection closed")

if __name__ == "__main__":
    check_table_structure()
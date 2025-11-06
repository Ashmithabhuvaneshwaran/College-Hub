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

def update_staff_name():
    """Update the staff member's name from incorrect parsing to correct name"""
    
    try:
        # Connect to MySQL
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("Connected to MySQL database")
        
        # First, check current data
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
        if not result:
            print("❌ User not found!")
            return
            
        user_id, email, first_name, last_name, staff_id, course_id = result
        print(f"Current data:")
        print(f"  User ID: {user_id}")
        print(f"  Email: {email}")
        print(f"  Current name: '{first_name}' '{last_name}'")
        print(f"  Staff ID: {staff_id}")
        print(f"  Course ID: {course_id}")
        
        # Update CustomUser table
        cursor.execute("""
            UPDATE main_app_customuser 
            SET first_name = %s, last_name = %s
            WHERE email = %s
        """, ('KANISHKA', 'K', 'kanishkakanagaraj23102005@gmail.com'))
        
        print(f"✅ Updated CustomUser: {cursor.rowcount} row(s) affected")
        
        # Staff table doesn't have a name field, so we only update CustomUser
        print("ℹ️ Staff table only has admin_id and course_id fields")
        
        # Commit changes
        connection.commit()
        
        # Verify the changes
        cursor.execute("""
            SELECT 
                u.email,
                u.first_name,
                u.last_name,
                s.course_id
            FROM main_app_customuser u
            LEFT JOIN main_app_staff s ON s.admin_id = u.id
            WHERE u.email = %s
        """, ('kanishkakanagaraj23102005@gmail.com',))
        
        result = cursor.fetchone()
        if result:
            email, first_name, last_name, course_id = result
            print(f"\n🎉 Updated data:")
            print(f"  Email: {email}")
            print(f"  Name: '{first_name}' '{last_name}'")
            print(f"  Course ID: {course_id}")
        
    except pymysql.Error as e:
        print(f"❌ MySQL Error: {e}")
        if 'connection' in locals():
            connection.rollback()
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if 'connection' in locals():
            connection.close()
            print("Database connection closed")

if __name__ == "__main__":
    update_staff_name()
import pymysql

# Database connection settings
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'Ashmi',
    'database': 'django',
    'charset': 'utf8mb4'
}

def check_current_gender():
    """Check the current gender setting for the user"""
    
    try:
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("Checking current gender setting...")
        
        cursor.execute("""
            SELECT 
                email,
                first_name,
                last_name,
                gender,
                CASE 
                    WHEN gender = 'M' THEN 'Male'
                    WHEN gender = 'F' THEN 'Female'
                    ELSE 'Unknown'
                END as gender_display
            FROM main_app_customuser 
            WHERE email = %s
        """, ('kanishkakanagaraj23102005@gmail.com',))
        
        result = cursor.fetchone()
        if result:
            email, first_name, last_name, gender, gender_display = result
            print(f"User: {first_name} {last_name}")
            print(f"Email: {email}")
            print(f"Current Gender: '{gender}' ({gender_display})")
            
            if gender == 'M':
                print(f"⚠️ This was incorrectly defaulted to Male!")
                print(f"💡 Since gender cannot be determined from the resume,")
                print(f"   the admin should manually set this based on additional information.")
            else:
                print(f"✅ Gender setting looks appropriate")
        else:
            print("User not found")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'connection' in locals():
            connection.close()

if __name__ == "__main__":
    check_current_gender()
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

def update_resume_processing_note():
    """Add a note to the ResumeUpload record about gender assignment"""
    
    try:
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("Updating resume upload record...")
        
        # Find the resume upload for this user
        cursor.execute("""
            SELECT ru.id, ru.processing_error, u.email
            FROM main_app_resumeupload ru
            JOIN main_app_customuser u ON ru.created_user_id = u.id
            WHERE u.email = %s
        """, ('kanishkakanagaraj23102005@gmail.com',))
        
        result = cursor.fetchone()
        if result:
            upload_id, current_error, email = result
            print(f"Found ResumeUpload ID: {upload_id}")
            print(f"Current error: {current_error or 'None'}")
            
            # Update with gender note
            new_note = "Gender defaulted to Male - please verify and update if needed"
            if current_error:
                new_note = f"{current_error}. {new_note}"
            
            cursor.execute("""
                UPDATE main_app_resumeupload
                SET processing_error = %s
                WHERE id = %s
            """, (new_note, upload_id))
            
            connection.commit()
            print(f"✅ Updated processing note: {new_note}")
        else:
            print("No matching ResumeUpload record found")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'connection' in locals():
            connection.close()

if __name__ == "__main__":
    update_resume_processing_note()
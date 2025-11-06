import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from django.db import connection

# Check Student table structure
with connection.cursor() as cursor:
    cursor.execute("DESCRIBE main_app_student")
    columns = cursor.fetchall()
    print("main_app_student table structure:")
    for col in columns:
        print(f"  {col[0]:20} {col[1]:15} Null:{col[2]:5} Key:{col[3]:5} Default:{col[4]}")

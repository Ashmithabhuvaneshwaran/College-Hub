import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student, Course, Session
from django.db import transaction, connection

print("Creating missing Student profile for KANISHKA K...")

try:
    with transaction.atomic():
        # Get the KANISHKA K user
        user = CustomUser.objects.get(id=7, email='kanishkakanagaraj23102005@gmail.com')
        
        print(f"\nUser: {user.first_name} {user.last_name}")
        print(f"Email: {user.email}")
        print(f"User Type: {user.user_type} (Student)")
        print(f"Gender: {user.gender}")
        
        # Check if Student profile already exists
        if Student.objects.filter(admin=user).exists():
            print("\n✓ Student profile already exists!")
        else:
            # Get default course and session
            course = Course.objects.first()
            session = Session.objects.first()
            
            if not course:
                raise Exception("No course found! Please create a course first.")
            if not session:
                raise Exception("No session found! Please create a session first.")
            
            # Create Student profile using raw SQL (because database has 'name' field but model doesn't)
            student_name = f"{user.first_name} {user.last_name}".strip()
            
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO main_app_student (admin_id, course_id, session_id, name) VALUES (%s, %s, %s, %s)",
                    [user.id, course.id, session.id, student_name]
                )
                student_id = cursor.lastrowid
            
            print(f"\n{'='*80}")
            print(f"✓ SUCCESS! Student profile created:")
            print(f"{'='*80}")
            print(f"Student ID: {student_id}")
            print(f"Student Name: {student_name}")
            print(f"Course: {course.name}")
            print(f"Session: {session}")
            print(f"\nThe user can now be displayed in the student management page!")
            
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    import traceback
    traceback.print_exc()

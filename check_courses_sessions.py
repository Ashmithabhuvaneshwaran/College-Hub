import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Course, Session

print("Available Courses:")
courses = Course.objects.all()
if courses.exists():
    for course in courses:
        print(f"  ID: {course.id}, Name: {course.name}")
else:
    print("  No courses found!")

print("\nAvailable Sessions:")
sessions = Session.objects.all()
if sessions.exists():
    for session in sessions:
        print(f"  ID: {session.id}, Name: {session.name if hasattr(session, 'name') else session}")
else:
    print("  No sessions found!")

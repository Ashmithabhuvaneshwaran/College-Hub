import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Course, Session
from datetime import datetime

# Create default course
course, created = Course.objects.get_or_create(
    name="General Studies",
    defaults={
        'created_at': datetime.now(),
        'updated_at': datetime.now()
    }
)
if created:
    print(f"✅ Created course: {course.name}")
else:
    print(f"Course already exists: {course.name}")

# Create default session
from datetime import date
session, created = Session.objects.get_or_create(
    start_year=date(2024, 1, 1),
    end_year=date(2024, 12, 31)
)
if created:
    print(f"✅ Created session: {session}")
else:
    print(f"Session already exists: {session}")

print("\nDefault course and session are ready for resume uploads!")

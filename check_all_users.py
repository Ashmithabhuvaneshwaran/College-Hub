import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff, Student

print("="*80)
print("Checking All Users in Database")
print("="*80)

users = CustomUser.objects.all()

print(f"\nTotal Users: {users.count()}\n")

for user in users:
    print(f"ID: {user.id}")
    print(f"  Email: {user.email}")
    print(f"  Name: '{user.first_name}' '{user.last_name}'")
    print(f"  Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")
    
    # Check for profile
    if user.user_type == '2':  # Staff
        try:
            staff = Staff.objects.get(admin=user)
            print(f"  ✓ Staff Profile: ID {staff.id}, Course: {staff.course.name if staff.course else 'None'}")
        except Staff.DoesNotExist:
            print(f"  ✗ Missing Staff Profile")
    elif user.user_type == '3':  # Student
        try:
            student = Student.objects.get(admin=user)
            print(f"  ✓ Student Profile: ID {student.id}, Course: {student.course.name if student.course else 'None'}")
        except Student.DoesNotExist:
            print(f"  ✗ Missing Student Profile")
    
    print()

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student

# Find all users with user_type=3 (Student)
print("Checking all users with user_type=3 (Student)...")
student_users = CustomUser.objects.filter(user_type=3)

print(f"\nTotal student users: {student_users.count()}\n")

for user in student_users:
    print(f"{'='*80}")
    print(f"User: {user.first_name} {user.last_name}")
    print(f"Email: {user.email}")
    print(f"User Type: {user.user_type}")
    
    # Check if has Student profile
    try:
        student_profile = Student.objects.get(admin=user)
        print(f"✓ Has Student Profile (ID: {student_profile.id})")
        print(f"  Course: {student_profile.course.name if student_profile.course else 'None'}")
        print(f"  Session: {student_profile.session if student_profile.session else 'None'}")
    except Student.DoesNotExist:
        print(f"✗ MISSING Student Profile - This will cause the error!")
        print(f"  User ID: {user.id}")

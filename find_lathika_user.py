import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student, Staff

# Search for users with email containing "lathika"
print("Searching for users with 'lathika' in email...")
users = CustomUser.objects.filter(email__icontains='lathika')

print(f"\nFound {users.count()} user(s):")

for user in users:
    print(f"\n{'='*80}")
    print(f"User ID: {user.id}")
    print(f"Email: {user.email}")
    print(f"First Name: {user.first_name}")
    print(f"Last Name: {user.last_name}")
    print(f"User Type: {user.user_type} ({'Admin' if user.user_type == 1 else 'Staff' if user.user_type == 2 else 'Student'})")
    
    # Check profiles
    try:
        student = Student.objects.get(admin=user)
        print(f"Profile: STUDENT")
        print(f"  Gender: {student.gender}")
        print(f"  Course: {student.course.name if student.course else 'None'}")
        print(f"  Session: {student.session.name if student.session else 'None'}")
    except Student.DoesNotExist:
        pass
    
    try:
        staff = Staff.objects.get(admin=user)
        print(f"Profile: STAFF")
        print(f"  Gender: {staff.gender}")
    except Staff.DoesNotExist:
        pass

# Also check by name
print(f"\n{'='*80}")
print("Searching for users with 'LATHIKAA' in name...")
users_by_name = CustomUser.objects.filter(first_name__icontains='LATHIKAA') | CustomUser.objects.filter(last_name__icontains='LATHIKAA')

print(f"\nFound {users_by_name.count()} user(s):")

for user in users_by_name:
    print(f"\nUser ID: {user.id}")
    print(f"Email: {user.email}")
    print(f"Full Name: {user.first_name} {user.last_name}")
    print(f"User Type: {user.user_type} ({'Admin' if user.user_type == 1 else 'Staff' if user.user_type == 2 else 'Student'})")

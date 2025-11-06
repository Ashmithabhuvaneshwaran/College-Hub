import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student

# Check the john.doe user
user = CustomUser.objects.filter(email='john.doe@email.com').first()
if user:
    print(f"User: {user.email}")
    print(f"User Type: {user.user_type}")
    print(f"First Name: {user.first_name}")
    print(f"Last Name: {user.last_name}")
    print()
    
    # Check if Student profile exists
    try:
        student = Student.objects.get(admin=user)
        print(f"✅ Student Profile EXISTS")
        print(f"  Course: {student.course}")
        print(f"  Session: {student.session}")
        print(f"  Name: {student.name}")
        print(f"  Address: {user.address}")
    except Student.DoesNotExist:
        print(f"❌ Student Profile DOES NOT EXIST")
        print("This is why /student/home/ returns 404!")
else:
    print("User not found")

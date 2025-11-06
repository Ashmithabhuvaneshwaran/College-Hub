import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff, Student

def check_user():
    """Check liyamurugesh5@gmail.com user details"""
    
    email = "liyamurugesh5@gmail.com"
    
    print("=" * 80)
    print("Checking User: liyamurugesh5@gmail.com")
    print("=" * 80)
    
    try:
        user = CustomUser.objects.get(email=email)
        print(f"\n✓ Found User:")
        print(f"  ID: {user.id}")
        print(f"  Email: {user.email}")
        print(f"  Name: {user.first_name} {user.last_name}")
        print(f"  User Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")
        print(f"  Gender: {user.gender}")
        print(f"  Created: {user.created_at}")
        
        # Check profiles
        try:
            student_profile = Student.objects.get(admin=user)
            print(f"✓ Student Profile: ID {student_profile.id}, Course: {student_profile.course.name}")
        except Student.DoesNotExist:
            print("✗ No Student profile")
        
        try:
            staff_profile = Staff.objects.get(admin=user)
            print(f"✓ Staff Profile: ID {staff_profile.id}, Course: {staff_profile.course.name}")
        except Staff.DoesNotExist:
            print("✗ No Staff profile")
            
        print("\n" + "=" * 80)
        if user.user_type == '3':
            print("✓ User is correctly classified as STUDENT (Gmail domain)")
        elif user.user_type == '2':
            print("⚠ User is classified as STAFF - may need investigation")
        print("=" * 80)
        
    except CustomUser.DoesNotExist:
        print(f"\n✗ ERROR: User with email {email} not found in database!")
        print("This user may not have been created yet.")

if __name__ == '__main__':
    check_user()

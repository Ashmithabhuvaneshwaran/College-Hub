import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student, Staff, Course, Session
from django.db import transaction

# Find LATHIKAA user
print("Finding LATHIKAA user...")
user = CustomUser.objects.get(email='ceitlathikaa27@gmail.comHigher')

print(f"\n{'='*80}")
print(f"Current User Details:")
print(f"{'='*80}")
print(f"User ID: {user.id}")
print(f"Email: {user.email}")
print(f"Name: {user.first_name} {user.last_name}")
print(f"User Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")

# Check current profiles
has_student = Student.objects.filter(admin=user).exists()
has_staff = Staff.objects.filter(admin=user).exists()

print(f"\nCurrent Profiles:")
print(f"  Student Profile: {'YES' if has_student else 'NO'}")
print(f"  Staff Profile: {'YES' if has_staff else 'NO'}")

print(f"\n{'='*80}")
print(f"Fixing User Type...")
print(f"{'='*80}")

try:
    with transaction.atomic():
        # Step 1: Change user type from 2 (Staff) to 3 (Student)
        old_type = user.user_type
        user.user_type = '3'  # Student
        user.save()
        print(f"✓ Changed user_type from '{old_type}' to '3' (Student)")
        
        # Step 2: Delete Staff profile if exists
        if has_staff:
            staff_profile = Staff.objects.get(admin=user)
            staff_profile.delete()
            print(f"✓ Deleted Staff profile")
        
        # Step 3: Update user gender
        user.gender = 'F'  # Female
        user.save()
        print(f"✓ Updated user gender to 'F' (Female)")
        
        # Step 4: Create Student profile if doesn't exist
        if not has_student:
            # Get a default course and session (you may need to adjust this)
            course = Course.objects.first()
            session = Session.objects.first()
            
            if course and session:
                student_profile = Student.objects.create(
                    admin=user,
                    course=course,
                    session=session
                )
                print(f"✓ Created Student profile")
                print(f"  Assigned to Course: {course.name}")
                print(f"  Assigned to Session: {session.name}")
            else:
                print(f"✗ Cannot create Student profile: No Course or Session found")
                print(f"  Please create a course and session first, then run this script again")
                raise Exception("No course or session available")
        else:
            print(f"✓ Student profile already exists")
        
        print(f"\n{'='*80}")
        print(f"✓ SUCCESS! User fixed:")
        print(f"{'='*80}")
        print(f"  Name: {user.first_name} {user.last_name}")
        print(f"  Email: {user.email}")
        print(f"  User Type: Student (3)")
        print(f"  Gender: Female (F)")
        print(f"  Profile: Student")
        
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    print(f"Transaction rolled back")

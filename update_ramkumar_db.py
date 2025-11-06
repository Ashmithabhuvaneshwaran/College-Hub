import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff

print("="*80)
print("Checking Dr. S. Ramkumar in Database")
print("="*80)

# Find the user
try:
    user = CustomUser.objects.get(email='ramkumar.cs@ksrct.ac.in')
    print(f"\n✓ Found User:")
    print(f"  ID: {user.id}")
    print(f"  Email: {user.email}")
    print(f"  Current Name: '{user.first_name}' '{user.last_name}'")
    print(f"  User Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")
    
    # Check if Staff profile exists
    try:
        staff = Staff.objects.get(admin=user)
        print(f"\n✓ Staff Profile Found:")
        print(f"  Staff ID: {staff.id}")
        print(f"  Course: {staff.course.name if staff.course else 'Not assigned'}")
    except Staff.DoesNotExist:
        print(f"\n✗ No Staff profile found for this user")
        print(f"  User type is: {user.user_type}")
        print(f"  Should be: 2 (for Staff)")
    
    # Update the name
    print(f"\n" + "="*80)
    print("Updating Name...")
    print("="*80)
    
    user.first_name = 'S'
    user.last_name = 'Ramkumar'
    user.user_type = '2'  # Ensure it's Staff
    user.save()
    
    print(f"✓ Updated successfully!")
    print(f"  New Name: {user.first_name} {user.last_name}")
    print(f"  User Type: {user.user_type} (Staff)")
    
    # Create Staff profile if it doesn't exist
    try:
        staff = Staff.objects.get(admin=user)
        print(f"\n✓ Staff profile already exists (ID: {staff.id})")
    except Staff.DoesNotExist:
        print(f"\n! Staff profile missing, creating one...")
        # Get first available course
        from main_app.models import Course
        course = Course.objects.first()
        if course:
            staff = Staff.objects.create(
                admin=user,
                course=course
            )
            print(f"✓ Created Staff profile (ID: {staff.id}) with Course ID: {course.id}")
        else:
            print(f"✗ No courses available in database. Please create a course first.")
    
    print(f"\n" + "="*80)
    print("VERIFICATION")
    print("="*80)
    
    # Verify the changes
    user.refresh_from_db()
    print(f"✓ Final User Details:")
    print(f"  Email: {user.email}")
    print(f"  Name: {user.first_name} {user.last_name}")
    print(f"  Type: {user.user_type} (Staff)")
    
    try:
        staff = Staff.objects.get(admin=user)
        print(f"✓ Staff Profile:")
        print(f"  ID: {staff.id}")
        print(f"  Course: {staff.course.name if staff.course else 'Not assigned'}")
    except Staff.DoesNotExist:
        print(f"✗ No Staff profile")
    
except CustomUser.DoesNotExist:
    print(f"\n✗ User with email 'ramkumar.cs@ksrct.ac.in' not found in database")
    print(f"  The user may need to be created from a resume upload first")

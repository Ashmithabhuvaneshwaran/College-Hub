import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff, Student, Course

print("="*80)
print("Updating meena.k@ksrct.ac.in from Student to Staff")
print("="*80)

try:
    # Find the user
    user = CustomUser.objects.get(email='meena.k@ksrct.ac.in')
    print(f"\n✓ Found User:")
    print(f"  ID: {user.id}")
    print(f"  Email: {user.email}")
    print(f"  Name: {user.first_name} {user.last_name}")
    print(f"  Current Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")
    
    # Check for Student profile
    try:
        student = Student.objects.get(admin=user)
        print(f"\n✓ Found Student Profile:")
        print(f"  Student ID: {student.id}")
        print(f"  Course: {student.course.name if student.course else 'None'}")
        
        # Save the course for later
        course = student.course
        
        # Delete the student profile
        print(f"\n! Deleting Student profile...")
        student.delete()
        print(f"✓ Student profile deleted")
        
    except Student.DoesNotExist:
        print(f"\n! No Student profile found")
        # Get first available course
        course = Course.objects.first()
    
    # Update user type to Staff
    print(f"\n{'='*80}")
    print("Updating User Type...")
    print("="*80)
    
    user.user_type = '2'  # Change to Staff
    user.save()
    print(f"✓ User type updated to: 2 (Staff)")
    
    # Create Staff profile
    try:
        staff = Staff.objects.get(admin=user)
        print(f"\n✓ Staff profile already exists (ID: {staff.id})")
    except Staff.DoesNotExist:
        print(f"\n! Creating Staff profile...")
        if course:
            staff = Staff.objects.create(
                admin=user,
                course=course
            )
            print(f"✓ Created Staff profile (ID: {staff.id}) with Course: {course.name}")
        else:
            print(f"✗ No courses available. Please create a course first.")
    
    # Verify changes
    print(f"\n{'='*80}")
    print("VERIFICATION")
    print("="*80)
    
    user.refresh_from_db()
    print(f"✓ User Details:")
    print(f"  ID: {user.id}")
    print(f"  Email: {user.email}")
    print(f"  Name: {user.first_name} {user.last_name}")
    print(f"  Type: {user.user_type} (Staff)")
    
    try:
        staff = Staff.objects.get(admin=user)
        print(f"\n✓ Staff Profile:")
        print(f"  ID: {staff.id}")
        print(f"  Course: {staff.course.name if staff.course else 'Not assigned'}")
    except Staff.DoesNotExist:
        print(f"\n✗ No Staff profile found")
    
    # Check that Student profile is gone
    try:
        student = Student.objects.get(admin=user)
        print(f"\n⚠️  WARNING: Student profile still exists (ID: {student.id})")
    except Student.DoesNotExist:
        print(f"\n✓ Student profile successfully removed")
    
    print(f"\n{'='*80}")
    print("✅ UPDATE COMPLETE!")
    print("="*80)
    
except CustomUser.DoesNotExist:
    print(f"\n✗ User with email 'meena.k@ksrct.ac.in' not found")
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()

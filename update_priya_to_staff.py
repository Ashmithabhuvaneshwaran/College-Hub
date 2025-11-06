import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff, Student, Course

def update_priya_to_staff():
    """Update Priya Natarajan from Student to Staff"""
    
    email = "priya.n@ksrct.ac.in"
    
    print("=" * 80)
    print("Checking Priya Natarajan User")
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
        
        # Check current profiles
        try:
            student_profile = Student.objects.get(admin=user)
            print(f"✓ Student Profile: ID {student_profile.id}")
        except Student.DoesNotExist:
            student_profile = None
            print("✗ No Student profile")
        
        try:
            staff_profile = Staff.objects.get(admin=user)
            print(f"✓ Staff Profile: ID {staff_profile.id}")
        except Staff.DoesNotExist:
            staff_profile = None
            print("✗ No Staff profile")
        
        # If already Staff, skip
        if user.user_type == '2' and staff_profile:
            print("\n✓ User is already Staff. No changes needed.")
            return
        
        # Update to Staff
        print("\n" + "=" * 80)
        print("FIXING USER TYPE")
        print("=" * 80)
        print("⚠ Email domain @ksrct.ac.in indicates STAFF member!")
        
        # Delete Student profile if exists
        if student_profile:
            print("! Deleting Student profile...")
            student_profile.delete()
            print("✓ Student profile deleted")
        
        # Update user type
        user.user_type = '2'
        user.save()
        print(f"✓ User type updated to: {user.user_type} (Staff)")
        
        # Create Staff profile if doesn't exist
        if not staff_profile:
            course = Course.objects.first()
            staff_profile = Staff.objects.create(
                admin=user,
                course=course
            )
            print(f"✓ Created Staff profile (ID: {staff_profile.id})")
        
        # Verify
        print("\n" + "=" * 80)
        print("VERIFICATION")
        print("=" * 80)
        user.refresh_from_db()
        staff_profile = Staff.objects.get(admin=user)
        print(f"✓ Name: {user.first_name} {user.last_name}")
        print(f"✓ Type: {user.user_type} (Staff)")
        print(f"✓ Staff Profile: ID {staff_profile.id}, Course: {staff_profile.course.name}")
        
        try:
            Student.objects.get(admin=user)
            print("✗ WARNING: Student profile still exists!")
        except Student.DoesNotExist:
            print("✓ Student profile removed")
        
        print("\n" + "=" * 80)
        print("✅ UPDATE COMPLETE!")
        print("=" * 80)
        
    except CustomUser.DoesNotExist:
        print(f"\n✗ ERROR: User with email {email} not found!")
        return

if __name__ == '__main__':
    update_priya_to_staff()

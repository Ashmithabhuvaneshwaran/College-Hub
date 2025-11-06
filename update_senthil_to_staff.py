import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student, Staff, Course

print("="*80)
print("Checking R Senthil User")
print("="*80)

try:
    user = CustomUser.objects.get(email='senthil.r@ksrct.ac.in')
    print(f"\n✓ Found User:")
    print(f"  ID: {user.id}")
    print(f"  Email: {user.email}")
    print(f"  Name: {user.first_name} {user.last_name}")
    print(f"  User Type: {user.user_type} ({'Staff' if user.user_type == '2' else 'Student'})")
    print(f"  Gender: {user.gender}")
    print(f"  Created: {user.created_at}")
    
    # Check profiles
    try:
        student = Student.objects.get(admin=user)
        print(f"\n✓ Student Profile: ID {student.id}")
    except Student.DoesNotExist:
        print(f"\n✗ No Student profile")
    
    try:
        staff = Staff.objects.get(admin=user)
        print(f"✓ Staff Profile: ID {staff.id}")
    except Staff.DoesNotExist:
        print(f"✗ No Staff profile")
    
    # Fix: Change to Staff
    print(f"\n{'='*80}")
    print("FIXING USER TYPE")
    print("="*80)
    
    # Delete student profile if exists
    try:
        student = Student.objects.get(admin=user)
        course = student.course
        print(f"! Deleting Student profile...")
        student.delete()
        print(f"✓ Student profile deleted")
    except Student.DoesNotExist:
        course = Course.objects.first()
    
    # Update to Staff
    user.user_type = '2'
    user.save()
    print(f"✓ User type updated to: 2 (Staff)")
    
    # Create Staff profile
    try:
        staff = Staff.objects.get(admin=user)
        print(f"✓ Staff profile already exists")
    except Staff.DoesNotExist:
        if course:
            staff = Staff.objects.create(admin=user, course=course)
            print(f"✓ Created Staff profile (ID: {staff.id})")
        else:
            print(f"✗ No course available")
    
    # Verify
    print(f"\n{'='*80}")
    print("VERIFICATION")
    print("="*80)
    user.refresh_from_db()
    print(f"✓ Name: {user.first_name} {user.last_name}")
    print(f"✓ Type: {user.user_type} (Staff)")
    
    try:
        staff = Staff.objects.get(admin=user)
        print(f"✓ Staff Profile: ID {staff.id}, Course: {staff.course.name}")
    except:
        print(f"✗ No Staff profile")
    
    try:
        student = Student.objects.get(admin=user)
        print(f"⚠️  WARNING: Student profile still exists")
    except:
        print(f"✓ Student profile removed")
    
    print(f"\n{'='*80}")
    print("✅ UPDATE COMPLETE!")
    print("="*80)
    
except CustomUser.DoesNotExist:
    print(f"\n✗ User not found")
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()

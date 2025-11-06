import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student, Staff, ResumeUpload

print("="*80)
print("Checking Arun Venkatesh User")
print("="*80)

try:
    user = CustomUser.objects.get(email='arun.venkatesh@ksrct.ac.in')
    print(f"\n✓ Found User:")
    print(f"  ID: {user.id}")
    print(f"  Email: {user.email}")
    print(f"  Name: {user.first_name} {user.last_name}")
    print(f"  User Type: {user.user_type} ({'Staff' if user.user_type == '2' else 'Student'})")
    print(f"  Gender: {user.gender}")
    
    # Check for Student profile
    try:
        student = Student.objects.get(admin=user)
        print(f"\n✓ Student Profile Found: ID {student.id}")
    except Student.DoesNotExist:
        print(f"\n✗ No Student profile")
    
    # Check for Staff profile
    try:
        staff = Staff.objects.get(admin=user)
        print(f"✓ Staff Profile Found: ID {staff.id}")
    except Staff.DoesNotExist:
        print(f"✗ No Staff profile")
    
    # Check if there's a resume upload
    try:
        resume = ResumeUpload.objects.filter(user=user).first()
        if resume:
            print(f"\n✓ Resume Upload Found:")
            print(f"  File: {resume.resume_file.name if resume.resume_file else 'N/A'}")
            print(f"  Status: {resume.status}")
            print(f"  Uploaded: {resume.uploaded_at}")
    except Exception as e:
        print(f"\n✗ No resume upload found: {e}")
    
except CustomUser.DoesNotExist:
    print(f"\n✗ User not found")

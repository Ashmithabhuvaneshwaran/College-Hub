import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import ResumeUpload, CustomUser, Student, Staff
from main_app.resume_parser import parse_resume

# Find the lathika.pdf resume upload (ID: 5)
print("Finding lathika.pdf resume upload...")
upload = ResumeUpload.objects.get(id=5)

print(f"\n{'='*80}")
print(f"Current Status:")
print(f"{'='*80}")
print(f"Resume: {upload.resume.name}")
print(f"Processing Error: {upload.processing_error}")
print(f"Created User: {upload.created_user.email if upload.created_user else 'None'}")

if upload.created_user:
    user = upload.created_user
    print(f"\nUser Details:")
    print(f"  Email: {user.email}")
    print(f"  First Name: {user.first_name}")
    print(f"  Last Name: {user.last_name}")
    print(f"  User Type: {user.user_type} ({'Admin' if user.user_type == 1 else 'Staff' if user.user_type == 2 else 'Student'})")
    
    # Check if user has student or staff profile
    try:
        student_profile = Student.objects.get(admin=user)
        print(f"  Has Student Profile: YES")
        print(f"    Gender: {student_profile.gender}")
    except Student.DoesNotExist:
        print(f"  Has Student Profile: NO")
    
    try:
        staff_profile = Staff.objects.get(admin=user)
        print(f"  Has Staff Profile: YES")
        print(f"    Gender: {staff_profile.gender}")
    except Staff.DoesNotExist:
        print(f"  Has Staff Profile: NO")

print(f"\n{'='*80}")
print(f"Re-parsing with improved detection:")
print(f"{'='*80}")

# Parse the resume again
file_path = upload.resume.path
parsed_data = parse_resume(file_path)

print(f"\nParsed Data:")
print(f"  First Name: {parsed_data['first_name']}")
print(f"  Last Name: {parsed_data['last_name']}")
print(f"  Gender: {parsed_data['gender']} ({'Male' if parsed_data['gender'] == 'M' else 'Female' if parsed_data['gender'] == 'F' else 'Not determined'})")
print(f"  User Type: {parsed_data['user_type']} ({'Admin' if parsed_data['user_type'] == 1 else 'Staff' if parsed_data['user_type'] == 2 else 'Student'})")

print(f"\n{'='*80}")
if parsed_data['user_type'] == 3 and parsed_data['gender'] == 'F':
    print("✓ Parsing now correct: Student, Female")
    print("\nThe user account needs to be updated from Staff to Student.")
else:
    print("✗ Still issues with parsing")

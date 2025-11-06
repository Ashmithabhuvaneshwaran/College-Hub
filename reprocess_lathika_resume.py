import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import ResumeUpload
from main_app.resume_parser import parse_resume

# Find the lathika.pdf resume upload (ID: 5)
print("Finding lathika.pdf resume upload...")
upload = ResumeUpload.objects.get(id=5)

print(f"\n{'='*80}")
print(f"Resume Upload Details:")
print(f"{'='*80}")
print(f"ID: {upload.id}")
print(f"File: {upload.resume.name}")
print(f"Current Processing Error: {upload.processing_error}")
print(f"\n{'='*80}")
print(f"Re-parsing with improved gender detection:")
print(f"{'='*80}\n")

# Get the file path
file_path = upload.resume.path

# Parse the resume
parsed_data = parse_resume(file_path)

print(f"Parsed Data:")
print(f"  First Name: {parsed_data['first_name']}")
print(f"  Last Name: {parsed_data['last_name']}")
print(f"  Email: {parsed_data['email']}")
print(f"  Phone: {parsed_data['phone']}")
print(f"  Gender: {parsed_data['gender']} ({'Male' if parsed_data['gender'] == 'M' else 'Female' if parsed_data['gender'] == 'F' else 'Not determined'})")
print(f"  User Type: {parsed_data['user_type']}")

print(f"\n{'='*80}")
if parsed_data['gender']:
    print(f"✓ SUCCESS! Gender detected as: {'Male' if parsed_data['gender'] == 'M' else 'Female'}")
else:
    print(f"✗ FAILED: Gender still could not be determined")
print(f"{'='*80}")

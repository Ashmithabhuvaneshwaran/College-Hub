import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import ResumeUpload
from main_app.resume_parser import debug_resume_parsing

# Find the resume upload for kanishkakanagaraj23102005@gmail.com
print("Looking for existing resume uploads...")
uploads = ResumeUpload.objects.all()

for upload in uploads:
    print(f"\nUpload: {upload.resume.name}")
    print(f"Uploaded by: {upload.uploaded_by.email}")
    print(f"Created user: {upload.created_user.email if upload.created_user else 'None'}")
    
    if upload.created_user and upload.created_user.email == 'kanishkakanagaraj23102005@gmail.com':
        print(f"\n🔍 Testing parser on this resume:")
        try:
            file_path = upload.resume.path
            debug_resume_parsing(file_path)
        except Exception as e:
            print(f"Error testing parser: {e}")
        break
else:
    print("No matching resume found for kanishkakanagaraj23102005@gmail.com")
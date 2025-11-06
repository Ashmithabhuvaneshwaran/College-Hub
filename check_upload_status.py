import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import ResumeUpload

# Find all resume uploads
print("All resume uploads:")
uploads = ResumeUpload.objects.all().order_by('-created_at')

for upload in uploads:
    print(f"\n{'='*80}")
    print(f"ID: {upload.id}")
    print(f"File: {upload.resume.name}")
    print(f"Uploaded by: {upload.uploaded_by.email if upload.uploaded_by else 'Unknown'}")
    print(f"Processed: {upload.processed}")
    print(f"Processing error: {upload.processing_error}")
    print(f"Created at: {upload.created_at}")
    if upload.created_user:
        print(f"Created user: {upload.created_user.email}")
        print(f"  First name: {upload.created_user.first_name}")
        print(f"  Last name: {upload.created_user.last_name}")
        if hasattr(upload.created_user, 'student'):
            print(f"  Gender: {upload.created_user.student.gender}")

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import ResumeUpload, CustomUser

# Check resume uploads
resumes = ResumeUpload.objects.all()
print(f"Total Resume Uploads: {resumes.count()}")
print()

if resumes.exists():
    for ru in resumes:
        print(f"Resume: {ru.resume.name}")
        print(f"  Uploaded by: {ru.uploaded_by.email}")
        print(f"  Processed: {ru.processed}")
        print(f"  Error: {ru.processing_error or 'None'}")
        print(f"  Created User: {ru.created_user.email if ru.created_user else 'None'}")
        if ru.created_user:
            print(f"  User Type: {ru.created_user.user_type} (1=Admin, 2=Staff, 3=Student)")
            print(f"  Generated Password: {ru.generated_password}")
        print()
else:
    print("No resume uploads found.")
    print()

# Check all users
print(f"Total CustomUsers: {CustomUser.objects.count()}")
users = CustomUser.objects.all()
for u in users[:5]:  # Show first 5
    print(f"  {u.email} - Type: {u.user_type}")

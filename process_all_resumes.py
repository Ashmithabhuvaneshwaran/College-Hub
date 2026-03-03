import os
import django
from pathlib import Path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import ResumeUpload, CustomUser
from django.core.files.base import ContentFile

# Path to resume directory
RESUME_DIR = Path('D:/for intern cube/College-ERP/media/resumes')

if not RESUME_DIR.exists():
    print(f"ERROR: Resume directory not found: {RESUME_DIR}")
    exit(1)

# Get admin user (the one who will be marked as uploader)
admin_user = CustomUser.objects.filter(is_superuser=True).first()
if not admin_user:
    print("ERROR: No admin user found. Please create a superuser first.")
    exit(1)

print(f"Using admin user: {admin_user.email}")
print(f"Processing resumes from: {RESUME_DIR}\n")

# Get all resume files
resume_files = sorted([f for f in RESUME_DIR.glob('*') if f.is_file() and f.suffix.lower() in ['.pdf', '.docx', '.doc']])

print(f"Found {len(resume_files)} resume files\n")

created_count = 0
skipped_count = 0
error_count = 0

for resume_path in resume_files:
    filename = resume_path.name
    
    # Check if resume already in database
    if ResumeUpload.objects.filter(resume__endswith=filename).exists():
        print(f"[SKIP] Already in DB: {filename}")
        skipped_count += 1
        continue
    
    try:
        # Read the file
        with open(resume_path, 'rb') as f:
            file_content = f.read()
        
        # Create ResumeUpload object
        resume_upload = ResumeUpload(
            uploaded_by=admin_user,
            resume=ContentFile(file_content, name=filename)
        )
        resume_upload.save()
        
        # Check if user was created successfully
        if resume_upload.created_user:
            print(f"[OK] Created user from: {filename}")
            print(f"     Email: {resume_upload.created_user.email}")
            print(f"     Name: {resume_upload.created_user.first_name} {resume_upload.created_user.last_name}")
            print(f"     Type: {dict(CustomUser.USER_TYPE).get(int(resume_upload.created_user.user_type), 'Unknown')}")
            created_count += 1
        else:
            print(f"[WARN] Error processing: {filename}")
            if resume_upload.processing_error:
                print(f"       Error: {resume_upload.processing_error}")
            error_count += 1
            
    except Exception as e:
        print(f"[ERROR] Exception processing {filename}: {str(e)[:100]}")
        error_count += 1

print(f"\n{'='*60}")
print(f"Summary:")
print(f"  [OK] Users created: {created_count}")
print(f"  [SKIP] Already in DB: {skipped_count}")
print(f"  [WARN/ERROR] Errors: {error_count}")
print(f"{'='*60}")

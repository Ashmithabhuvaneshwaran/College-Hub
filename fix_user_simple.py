import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student, Staff
from django.db import transaction

# Find LATHIKAA user
print("Finding LATHIKAA user...")
user = CustomUser.objects.get(email='ceitlathikaa27@gmail.comHigher')

print(f"\n{'='*80}")
print(f"BEFORE:")
print(f"{'='*80}")
print(f"User ID: {user.id}")
print(f"Email: {user.email}")
print(f"Name: {user.first_name} {user.last_name}")
print(f"User Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")
print(f"Gender: {user.gender if hasattr(user, 'gender') and user.gender else 'Not set'}")

try:
    with transaction.atomic():
        # Update user type and gender
        user.user_type = '3'  # Student
        user.gender = 'F'  # Female
        user.save()
        
        print(f"\n{'='*80}")
        print(f"AFTER:")
        print(f"{'='*80}")
        print(f"User ID: {user.id}")
        print(f"Email: {user.email}")
        print(f"Name: {user.first_name} {user.last_name}")
        print(f"User Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")
        print(f"Gender: {user.gender} ({'Male' if user.gender == 'M' else 'Female'})")
        
        print(f"\n{'='*80}")
        print(f"✓ SUCCESS!")
        print(f"{'='*80}")
        print(f"User type changed to: Student (3)")
        print(f"Gender set to: Female (F)")
        print(f"\nNote: Student profile may need to be created manually via admin panel")
        print(f"or by uploading the resume again with the fixed parser.")
        
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    print(f"Transaction rolled back")
    import traceback
    traceback.print_exc()

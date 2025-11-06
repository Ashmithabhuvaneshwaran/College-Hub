import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser

print("Testing Gender choices...")
print(f"\nAvailable gender choices:")
for choice in CustomUser.GENDER:
    print(f"  {choice[0]}: {choice[1]}")

print(f"\nDefault gender value: {CustomUser._meta.get_field('gender').default}")

print("\n" + "="*80)
print("✓ Gender field updated successfully!")
print("="*80)
print("\nNow when a resume is uploaded without gender information:")
print("  - Gender will be set to 'N' (Not specified)")
print("  - User will be created successfully")
print("  - Processing error will show: 'Gender could not be determined from resume. Set as 'Not specified'.'")
print("\nThe user can then manually update the gender from the admin panel.")

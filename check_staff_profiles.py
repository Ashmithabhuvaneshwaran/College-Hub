import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff

# Check staff users and their profiles
staff_users = CustomUser.objects.filter(user_type=2)
print(f"Staff Users (user_type=2): {staff_users.count()}")

for user in staff_users:
    print(f"\nUser: {user.email}")
    print(f"  ID: {user.id}")
    print(f"  Name: {user.first_name} {user.last_name}")
    try:
        staff_profile = Staff.objects.get(admin=user)
        print(f"  ✅ Staff Profile EXISTS - ID: {staff_profile.id}")
        print(f"     Course: {staff_profile.course}")
    except Staff.DoesNotExist:
        print(f"  ❌ Staff Profile MISSING")
        print(f"     This is causing the NoReverseMatch error!")

print(f"\nTotal Staff objects: {Staff.objects.count()}")
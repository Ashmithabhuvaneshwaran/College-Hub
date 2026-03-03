import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser

# Create superuser if it doesn't exist
email = 'admin@example.com'
if not CustomUser.objects.filter(email=email).exists():
    user = CustomUser.objects.create_superuser(
        email=email,
        password='admin',
        first_name='Admin',
        last_name='User'
    )
    print("✓ Superuser created successfully")
    print(f"  Email: {email}")
    print(f"  Password: admin")
    print(f"  Name: Admin User")
else:
    print("✓ Superuser already exists")
    user = CustomUser.objects.get(email=email)

# List all superusers
print("\nExisting superusers:")
for user in CustomUser.objects.filter(is_superuser=True):
    print(f"  - {user.email} ({user.first_name} {user.last_name})")

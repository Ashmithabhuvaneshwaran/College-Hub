import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser

u = CustomUser.objects.get(email='hello@resumeworder.com')
print(f"User ID: {u.id}")
print(f"Email: {u.email}")
print(f"Name: {u.first_name} {u.last_name}")
print(f"Type: {'Staff' if u.user_type == '2' else 'Student'}")

"""
Update the existing staff member's name from incorrect parsing
"""
import os
import sys
import subprocess

# Try using Django shell command instead of direct setup
cmd = [
    'python', 'manage.py', 'shell', '-c',
    '''
from main_app.models import CustomUser, Staff

# Find the user
user = CustomUser.objects.filter(email="kanishkakanagaraj23102005@gmail.com").first()
if user:
    print(f"Found user: {user.email}")
    print(f"Current name: {user.first_name} {user.last_name}")
    
    # Update with correct name
    user.first_name = "KANISHKA" 
    user.last_name = "K"
    user.save()
    print(f"Updated name to: {user.first_name} {user.last_name}")
    
    # Update Staff name field too
    try:
        staff = Staff.objects.get(admin=user)
        staff.name = f"{user.first_name} {user.last_name}"
        staff.save()
        print(f"Updated Staff.name to: {staff.name}")
    except Staff.DoesNotExist:
        print("Staff profile not found")
else:
    print("User not found")
'''
]

result = subprocess.run(cmd, capture_output=True, text=True, cwd='.')
print("STDOUT:")
print(result.stdout)
if result.stderr:
    print("STDERR:")
    print(result.stderr)
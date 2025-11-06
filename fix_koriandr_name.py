import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser

def fix_koriandr_name():
    """Fix user with email hello@resumeworder.com to have correct name Koriand'r"""
    
    email = "hello@resumeworder.com"
    
    print("=" * 80)
    print("Fixing Koriand'r Name")
    print("=" * 80)
    
    try:
        user = CustomUser.objects.get(email=email)
        print(f"\n✓ Found User:")
        print(f"  ID: {user.id}")
        print(f"  Email: {user.email}")
        print(f"  Current Name: '{user.first_name}' '{user.last_name}'")
        print(f"  User Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")
        
        print(f"\n💡 Updating to correct name from resume: Koriand'r")
        
        # Update user with correct name
        user.first_name = "Koriand'r"
        user.last_name = ""
        user.save()
        
        print(f"\n✅ Updated!")
        print(f"   New Name: {user.first_name} {user.last_name}")
        print(f"   Email: {user.email}")
        print(f"   User Type: Staff")
        
        print("\n" + "=" * 80)
        print("✅ COMPLETE! Name correctly set to Koriand'r")
        print("=" * 80)
        
    except CustomUser.DoesNotExist:
        print(f"\n✗ ERROR: User with email {email} not found!")
        return

if __name__ == '__main__':
    fix_koriandr_name()

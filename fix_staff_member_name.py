import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser

def fix_staff_member_name():
    """Fix user with 'Staff Member' as name"""
    
    email = "hello@resumeworder.com"
    
    print("=" * 80)
    print("Fixing 'Staff Member' Name Issue")
    print("=" * 80)
    
    try:
        user = CustomUser.objects.get(email=email)
        print(f"\n✓ Found User:")
        print(f"  ID: {user.id}")
        print(f"  Email: {user.email}")
        print(f"  Current Name: '{user.first_name}' '{user.last_name}'")
        print(f"  User Type: {user.user_type} ({'HOD' if user.user_type == '1' else 'Staff' if user.user_type == '2' else 'Student'})")
        
        # Check if name is "Staff Member" or empty
        if user.first_name == "Staff" and user.last_name == "Member":
            print("\n⚠️  ISSUE: Name is incorrectly set as 'Staff Member'")
            print("   This is a user type indicator, not an actual name!")
            
            # Extract name from email username as fallback
            email_username = user.email.split('@')[0]
            new_first_name = email_username.replace('.', ' ').replace('_', ' ').title()
            
            print(f"\n💡 Suggested Fix:")
            print(f"   Using email username as name: {new_first_name}")
            
            # Update user
            user.first_name = new_first_name
            user.last_name = ""
            user.save()
            
            print(f"\n✅ Updated!")
            print(f"   New Name: {user.first_name} {user.last_name}")
            print(f"   Email: {user.email}")
            
        elif not user.first_name and not user.last_name:
            print("\n⚠️  ISSUE: Name is empty")
            
            # Extract name from email username as fallback
            email_username = user.email.split('@')[0]
            new_first_name = email_username.replace('.', ' ').replace('_', ' ').title()
            
            print(f"\n💡 Using email username as name: {new_first_name}")
            
            # Update user
            user.first_name = new_first_name
            user.last_name = ""
            user.save()
            
            print(f"\n✅ Updated!")
            print(f"   New Name: {user.first_name}")
            print(f"   Email: {user.email}")
        else:
            print("\n✓ Name looks fine, no changes needed.")
        
        print("\n" + "=" * 80)
        print("✅ COMPLETE!")
        print("=" * 80)
        
    except CustomUser.DoesNotExist:
        print(f"\n✗ ERROR: User with email {email} not found!")
        return

if __name__ == '__main__':
    fix_staff_member_name()

"""
Script to create missing Staff profiles for CustomUser objects with user_type=2
This fixes the NoReverseMatch error in /staff/manage/
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff, Course

def fix_missing_staff_profiles():
    """Create Staff profiles for users who don't have them"""
    
    # Get all users with user_type=2 (Staff)
    staff_users = CustomUser.objects.filter(user_type=2)
    print(f"Found {staff_users.count()} staff users")
    
    missing_profiles = []
    
    for user in staff_users:
        try:
            # Check if Staff profile exists
            staff_profile = Staff.objects.get(admin=user)
            print(f"✅ {user.email} - Staff profile exists (ID: {staff_profile.id})")
        except Staff.DoesNotExist:
            missing_profiles.append(user)
            print(f"❌ {user.email} - Missing Staff profile")
    
    if missing_profiles:
        print(f"\n🔧 Creating {len(missing_profiles)} missing Staff profiles...")
        
        # Get default course or create one
        default_course = Course.objects.first()
        if not default_course:
            default_course = Course.objects.create(name="General Department")
            print(f"Created default course: {default_course.name}")
        
        for user in missing_profiles:
            try:
                staff_profile = Staff.objects.create(
                    admin=user,
                    course=default_course
                )
                print(f"✅ Created Staff profile for {user.email} (ID: {staff_profile.id})")
            except Exception as e:
                print(f"❌ Failed to create Staff profile for {user.email}: {e}")
        
        print(f"\n🎉 Fixed {len(missing_profiles)} missing Staff profiles!")
    else:
        print("\n✅ All staff users have Staff profiles. No action needed.")

if __name__ == "__main__":
    fix_missing_staff_profiles()
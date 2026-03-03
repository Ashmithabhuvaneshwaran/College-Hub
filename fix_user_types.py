import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Student, Staff

print("="*70)
print("CORRECTING USER TYPES BASED ON EMAIL DOMAIN")
print("="*70)
print("\nCriteria:")
print("  - @ksrct.ac.in = Staff (user_type=2)")
print("  - gmail.com, yahoo.com, etc. = Student (user_type=3)")
print("\n" + "="*70)

# Get all users except superusers (which we don't want to change)
all_users = CustomUser.objects.filter(is_superuser=False)

staff_count = 0
student_count = 0
already_correct = 0

for user in all_users:
    email_lower = user.email.lower()
    
    # Determine correct user_type based on email
    if '@ksrct.ac.in' in email_lower:
        correct_type = '2'  # Staff
        type_name = 'Staff'
    else:
        correct_type = '3'  # Student
        type_name = 'Student'
    
    current_type = user.user_type
    
    if current_type == correct_type:
        already_correct += 1
        print(f"[OK] {user.email}: {type_name} (correct)")
    else:
        # Need to change user_type
        old_type_name = 'Staff' if current_type == '2' else 'Student'
        print(f"[CHANGE] {user.email}: {old_type_name} -> {type_name}")
        
        # If changing from Student to Staff, delete Student profile and create Staff
        if current_type == '3' and correct_type == '2':
            try:
                student = Student.objects.get(admin=user)
                student.delete()
                print(f"         Deleted Student profile")
            except Student.DoesNotExist:
                print(f"         No Student profile to delete")
            
            # Create Staff profile if doesn't exist
            staff, created = Staff.objects.get_or_create(admin=user)
            if created:
                print(f"         Created Staff profile")
            else:
                print(f"         Staff profile already exists")
            staff_count += 1
        
        # If changing from Staff to Student, delete Staff profile and create Student
        elif current_type == '2' and correct_type == '3':
            try:
                staff = Staff.objects.get(admin=user)
                staff.delete()
                print(f"         Deleted Staff profile")
            except Staff.DoesNotExist:
                print(f"         No Staff profile to delete")
            
            # Create Student profile if doesn't exist
            student, created = Student.objects.get_or_create(admin=user)
            if created:
                print(f"         Created Student profile")
            else:
                print(f"         Student profile already exists")
            student_count += 1
        
        # Update user_type
        user.user_type = correct_type
        user.save()
        print(f"         Updated user_type to: {correct_type}")

print("\n" + "="*70)
print("SUMMARY:")
print(f"  Users already correct: {already_correct}")
print(f"  Changed to Staff: {staff_count}")
print(f"  Changed to Student: {student_count}")
print("="*70)

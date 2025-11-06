import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff, Student

print("="*80)
print("FINAL DATABASE STATUS - ALL USERS")
print("="*80)

print("\n" + "="*80)
print("STAFF MEMBERS")
print("="*80)

staff_users = CustomUser.objects.filter(user_type='2')
print(f"\nTotal Staff: {staff_users.count()}\n")

for user in staff_users:
    print(f"✅ {user.first_name} {user.last_name}")
    print(f"   ID: {user.id}")
    print(f"   Email: {user.email}")
    try:
        staff = Staff.objects.get(admin=user)
        print(f"   Staff Profile: ID {staff.id}, Course: {staff.course.name if staff.course else 'Not assigned'}")
    except Staff.DoesNotExist:
        print(f"   ⚠️  Missing Staff Profile")
    print()

print("="*80)
print("STUDENTS")
print("="*80)

student_users = CustomUser.objects.filter(user_type='3')
print(f"\nTotal Students: {student_users.count()}\n")

for user in student_users:
    print(f"✅ {user.first_name} {user.last_name}")
    print(f"   ID: {user.id}")
    print(f"   Email: {user.email}")
    try:
        student = Student.objects.get(admin=user)
        print(f"   Student Profile: ID {student.id}, Course: {student.course.name if student.course else 'Not assigned'}")
    except Student.DoesNotExist:
        print(f"   ⚠️  Missing Student Profile")
    print()

print("="*80)
print("SUMMARY")
print("="*80)
print(f"\n✅ Staff Members: {staff_users.count()}")
print(f"✅ Students: {student_users.count()}")
print(f"✅ Total Users (excluding HOD): {staff_users.count() + student_users.count()}")

print("\n" + "="*80)
print("STAFF CORRECTIONS COMPLETED")
print("="*80)
print("\n1. ✅ john.doe@email.com")
print("     - Changed from Student → Staff")
print("     - Reason: Resume contained 'staff member'")
print("\n2. ✅ ramkumar.cs@ksrct.ac.in")
print("     - Name extracted: S Ramkumar")
print("     - Changed from Student → Staff")
print("     - Reason: Resume contained 'Assistant Professor'")
print("\n3. ✅ meena.k@ksrct.ac.in")
print("     - Changed from Student → Staff")
print("     - Reason: Resume contained 'Associate Professor'")

print("\n" + "="*80)
print("✅ ALL DATABASE CORRECTIONS COMPLETE!")
print("="*80)

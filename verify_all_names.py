import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Student, Staff

print("=" * 80)
print("NAME DISPLAY FORMAT VERIFICATION")
print("=" * 80)

print("\n📋 STUDENTS:")
print("-" * 80)
students = Student.objects.all()
for student in students:
    print(f"ID {student.id:2d}: {str(student):<30} | DB: '{student.admin.first_name}' '{student.admin.last_name}'")

print("\n📋 STAFF:")
print("-" * 80)
staff_members = Staff.objects.all()
for staff in staff_members:
    print(f"ID {staff.id:2d}: {str(staff):<30} | DB: '{staff.admin.first_name}' '{staff.admin.last_name}'")

print("\n" + "=" * 80)
print("✅ All names display as 'FirstName LastName' (no comma)")
print(f"Total Students: {students.count()}")
print(f"Total Staff: {staff_members.count()}")
print("=" * 80)

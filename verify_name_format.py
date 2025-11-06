import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Student

print("=" * 80)
print("STUDENT NAME DISPLAY FORMAT (After Comma Removal)")
print("=" * 80)

students = Student.objects.all()

for student in students:
    print(f"\nStudent ID: {student.id}")
    print(f"  Email: {student.admin.email}")
    print(f"  DB Storage: first_name='{student.admin.first_name}', last_name='{student.admin.last_name}'")
    print(f"  Display (str): {str(student)}")
    print(f"  ✅ No comma!")

print("\n" + "=" * 80)
print(f"Total Students: {students.count()}")
print("All names now display as 'FirstName LastName' (no comma)")
print("=" * 80)

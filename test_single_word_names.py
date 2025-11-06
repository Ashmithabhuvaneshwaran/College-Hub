"""Test that single-word names (empty last_name) don't cause errors"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import CustomUser, Staff, Student

def test_single_word_names():
    """Test that models handle empty last_name gracefully"""
    
    print("=" * 80)
    print("TEST: Single-Word Names (Empty last_name)")
    print("=" * 80)
    
    # Test Staff with single-word name
    print("\n1. Testing Staff with single-word name (Koriand'r):")
    print("-" * 80)
    try:
        user = CustomUser.objects.get(email="hello@resumeworder.com")
        print(f"   User: {user.first_name} / {user.last_name}")
        print(f"   last_name length: {len(user.last_name)}")
        
        staff = Staff.objects.get(admin=user)
        staff_str = str(staff)
        print(f"   Staff.__str__(): '{staff_str}'")
        print("   ✅ PASS - No IndexError!")
        
    except IndexError as e:
        print(f"   ❌ FAIL - IndexError: {e}")
    except Exception as e:
        print(f"   ❌ FAIL - Other error: {e}")
    
    # Test all students
    print("\n2. Testing all Students:")
    print("-" * 80)
    students = Student.objects.all()
    errors = 0
    for student in students:
        try:
            student_str = str(student)
            print(f"   Student ID {student.id}: '{student_str}' - ✅")
        except IndexError as e:
            print(f"   Student ID {student.id}: ❌ IndexError - {e}")
            errors += 1
    
    if errors == 0:
        print(f"   ✅ All {students.count()} students passed!")
    else:
        print(f"   ❌ {errors} students failed!")
    
    # Test all staff
    print("\n3. Testing all Staff:")
    print("-" * 80)
    all_staff = Staff.objects.all()
    errors = 0
    for staff in all_staff:
        try:
            staff_str = str(staff)
            has_last = "✓" if staff.admin.last_name else "✗"
            print(f"   Staff ID {staff.id}: '{staff_str}' [Last name: {has_last}] - ✅")
        except IndexError as e:
            print(f"   Staff ID {staff.id}: ❌ IndexError - {e}")
            errors += 1
    
    if errors == 0:
        print(f"   ✅ All {all_staff.count()} staff passed!")
    else:
        print(f"   ❌ {errors} staff failed!")
    
    print("\n" + "=" * 80)
    print("TEST COMPLETE")
    print("=" * 80)

if __name__ == '__main__':
    test_single_word_names()

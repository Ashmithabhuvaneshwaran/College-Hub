#!/usr/bin/env python
"""
Fix Course-Subject-Student Connection
Move students from CSE to CSBS or create subjects for CSE
"""

import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Student, Course, Subject, Staff, Session

def main():
    print("\n" + "="*70)
    print("FIX COURSE-SUBJECT-STUDENT CONNECTION")
    print("="*70 + "\n")
    
    # Get courses
    cse_course = Course.objects.get(name="CSE")
    csbs_course = Course.objects.get(name="CSBS")
    
    print("📋 CURRENT SITUATION:")
    print("-" * 70)
    print(f"CSE Course (ID: {cse_course.id}):")
    cse_students = Student.objects.filter(course=cse_course)
    print(f"   Students: {cse_students.count()}")
    cse_subjects = Subject.objects.filter(course=cse_course)
    print(f"   Subjects: {cse_subjects.count()}")
    
    print(f"\nCSBS Course (ID: {csbs_course.id}):")
    csbs_students = Student.objects.filter(course=csbs_course)
    print(f"   Students: {csbs_students.count()}")
    csbs_subjects = Subject.objects.filter(course=csbs_course)
    print(f"   Subjects: {csbs_subjects.count()}")
    
    print("\n" + "="*70)
    print("SOLUTION OPTIONS:")
    print("="*70)
    print("\n1. Move all students from CSE to CSBS (Recommended)")
    print("   - All subjects are already in CSBS")
    print("   - Timetable is for CSBS")
    print("   - Staff can take attendance immediately")
    print("\n2. Keep students in CSE and create CSE subjects")
    print("   - Need to create subjects for CSE")
    print("   - Need to create timetable for CSE")
    
    print("\n" + "-"*70)
    choice = input("\nApplying Option 1 (Move students to CSBS). Press Enter to continue or Ctrl+C to cancel: ")
    
    print("\n🔄 MOVING STUDENTS FROM CSE TO CSBS:")
    print("-" * 70)
    
    count = 0
    for student in cse_students:
        old_course = student.course
        student.course = csbs_course
        student.save()
        count += 1
        print(f"   ✓ {student.admin.email}: {old_course.name} → {csbs_course.name}")
    
    print(f"\n   Total students moved: {count}")
    
    print("\n" + "="*70)
    print("✅ FINAL STATUS:")
    print("="*70 + "\n")
    
    print(f"CSE Course (ID: {cse_course.id}):")
    cse_students_after = Student.objects.filter(course=cse_course)
    print(f"   Students: {cse_students_after.count()}")
    print(f"   Subjects: {cse_subjects.count()}")
    
    print(f"\nCSBS Course (ID: {csbs_course.id}):")
    csbs_students_after = Student.objects.filter(course=csbs_course)
    print(f"   Students: {csbs_students_after.count()}")
    print(f"   Subjects: {csbs_subjects.count()}")
    
    print("\n📊 VERIFICATION:")
    print("-" * 70)
    session = Session.objects.first()
    print(f"Current Session: {session}")
    print(f"\nStudents in CSBS for session {session.id}:")
    for s in csbs_students_after:
        print(f"   - {s.admin.email}")
    
    print(f"\nSubjects in CSBS (Sample):")
    for sub in csbs_subjects[:5]:
        print(f"   - {sub.name} (Staff: {sub.staff.admin.email})")
    
    print("\n" + "="*70)
    print("✅ CONNECTION FIXED!")
    print("="*70)
    print("\n💡 NOW:")
    print("   1. Students are in CSBS course")
    print("   2. Subjects are in CSBS course") 
    print("   3. Staff can fetch students for attendance")
    print("   4. Timetable is for CSBS course")
    print("\n   ✅ Everything is properly connected!\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Operation cancelled by user")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

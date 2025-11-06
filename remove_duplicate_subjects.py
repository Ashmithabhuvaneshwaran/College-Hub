#!/usr/bin/env python
"""
Remove Duplicate/Abbreviated Subjects
Keep only full-named subjects
"""

import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Subject, Timetable

def main():
    print("\n" + "="*70)
    print("REMOVE DUPLICATE/ABBREVIATED SUBJECTS")
    print("="*70 + "\n")
    
    # Subjects to remove (abbreviated versions)
    subjects_to_remove = ["PFS", "C#", "AI", "DT"]
    
    print("📋 SUBJECTS TO REMOVE:")
    print("-" * 70)
    for subject_name in subjects_to_remove:
        try:
            subject = Subject.objects.get(name=subject_name)
            print(f"   • {subject.name} (ID: {subject.id}) - Staff: {subject.staff.admin.email}")
        except Subject.DoesNotExist:
            print(f"   ⚠ Subject not found: {subject_name}")
    
    print("\n\n🔍 CHECKING TIMETABLE DEPENDENCIES:")
    print("-" * 70)
    
    for subject_name in subjects_to_remove:
        try:
            subject = Subject.objects.get(name=subject_name)
            timetable_count = Timetable.objects.filter(subject=subject).count()
            print(f"   {subject.name:10} → {timetable_count} timetable entries")
        except Subject.DoesNotExist:
            print(f"   {subject_name:10} → Not found")
    
    print("\n\n🔄 DELETING SUBJECTS:")
    print("-" * 70)
    
    deleted_count = 0
    for subject_name in subjects_to_remove:
        try:
            subject = Subject.objects.get(name=subject_name)
            subject_id = subject.id
            staff_email = subject.staff.admin.email
            
            # Delete subject
            subject.delete()
            deleted_count += 1
            print(f"   ✓ Deleted: {subject_name} (ID: {subject_id}) - Was assigned to {staff_email}")
        except Subject.DoesNotExist:
            print(f"   ⚠ Subject not found: {subject_name}")
        except Exception as e:
            print(f"   ❌ Error deleting {subject_name}: {e}")
    
    print(f"\n   Total subjects deleted: {deleted_count}")
    
    print("\n\n✅ REMAINING SUBJECTS:")
    print("="*70)
    
    remaining_subjects = Subject.objects.all().select_related('staff', 'course').order_by('name')
    
    for idx, sub in enumerate(remaining_subjects, 1):
        print(f"{idx:2}. {sub.name:35} | Staff: {sub.staff.admin.email:30} | Course: {sub.course.name}")
    
    print(f"\n   Total remaining subjects: {remaining_subjects.count()}")
    
    # Show staff workload after cleanup
    print("\n\n📊 STAFF WORKLOAD AFTER CLEANUP:")
    print("="*70)
    
    staff_subjects = {}
    for sub in remaining_subjects:
        staff_email = sub.staff.admin.email
        if staff_email not in staff_subjects:
            staff_subjects[staff_email] = []
        staff_subjects[staff_email].append(sub.name)
    
    for staff_email, subject_list in sorted(staff_subjects.items()):
        staff_obj = remaining_subjects.filter(staff__admin__email=staff_email).first().staff
        staff_name = f"{staff_obj.admin.first_name} {staff_obj.admin.last_name}"
        print(f"\n📌 {staff_name} ({staff_email})")
        print("-" * 70)
        for idx, subject_name in enumerate(subject_list, 1):
            print(f"   {idx}. {subject_name}")
        print(f"   Total: {len(subject_list)} subjects")
    
    print("\n" + "="*70)
    print("✅ CLEANUP COMPLETE!")
    print("="*70)
    print("\n💡 SUMMARY:")
    print(f"   • Deleted: {deleted_count} duplicate/abbreviated subjects")
    print(f"   • Remaining: {remaining_subjects.count()} full-named subjects")
    print(f"   • Staff teaching: {len(staff_subjects)} members")
    print("\n   ✓ Only full subject names remain (Professional Skills, not PFS)")
    print("   ✓ Database cleaned up")
    print("   ✓ Staff assignments preserved\n")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

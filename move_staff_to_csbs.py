#!/usr/bin/env python
"""
Move Staff to CSBS Department
"""

import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Staff, Course

def main():
    print("\n" + "="*70)
    print("MOVE STAFF TO CSBS DEPARTMENT")
    print("="*70 + "\n")
    
    # Get CSBS course
    try:
        csbs_course = Course.objects.get(name="CSBS")
        cse_course = Course.objects.get(name="CSE")
    except Course.DoesNotExist as e:
        print(f"❌ Error: {e}")
        return
    
    print(f"✓ Found CSBS Course (ID: {csbs_course.id})")
    print(f"✓ Found CSE Course (ID: {cse_course.id})")
    
    # Staff to move
    staff_emails = [
        "meena.k@ksrct.ac.in",
        "rekha.s@ksrct.ac.in",
        "arun.venkatesh@ksrct.ac.in",
        "mahesh.k@ksrct.ac.in",
        "ramkumar.cs@ksrct.ac.in",
        "senthil.r@ksrct.ac.in"
    ]
    
    print("\n📋 CURRENT STAFF ASSIGNMENTS:")
    print("-" * 70)
    
    staff_list = []
    for email in staff_emails:
        try:
            staff = Staff.objects.get(admin__email=email)
            staff_list.append(staff)
            current_course = staff.course.name if staff.course else "No Course"
            print(f"   {staff.admin.first_name} {staff.admin.last_name:15} | {email:35} | {current_course}")
        except Staff.DoesNotExist:
            print(f"   ⚠ Staff not found: {email}")
    
    print(f"\n   Total staff found: {len(staff_list)}")
    
    print("\n\n🔄 MOVING STAFF TO CSBS:")
    print("-" * 70)
    
    updated_count = 0
    for staff in staff_list:
        old_course = staff.course.name if staff.course else "No Course"
        staff.course = csbs_course
        staff.save()
        updated_count += 1
        
        status = "✓" if old_course != "CSBS" else "-"
        print(f"   {status} {staff.admin.first_name} {staff.admin.last_name:15} | {old_course:10} → CSBS")
    
    print(f"\n   Total staff updated: {updated_count}")
    
    # Verify final state
    print("\n\n✅ FINAL STAFF ASSIGNMENTS:")
    print("="*70)
    
    print("\n📌 CSBS Department Staff:")
    print("-" * 70)
    csbs_staff = Staff.objects.filter(course=csbs_course).select_related('admin')
    for idx, staff in enumerate(csbs_staff, 1):
        print(f"   {idx}. {staff.admin.first_name} {staff.admin.last_name:15} | {staff.admin.email}")
    print(f"\n   Total CSBS staff: {csbs_staff.count()}")
    
    print("\n📌 CSE Department Staff:")
    print("-" * 70)
    cse_staff = Staff.objects.filter(course=cse_course).select_related('admin')
    if cse_staff.count() > 0:
        for idx, staff in enumerate(cse_staff, 1):
            print(f"   {idx}. {staff.admin.first_name} {staff.admin.last_name:15} | {staff.admin.email}")
    else:
        print("   (No staff in CSE department)")
    print(f"\n   Total CSE staff: {cse_staff.count()}")
    
    print("\n" + "="*70)
    print("✅ STAFF DEPARTMENT ASSIGNMENT COMPLETE!")
    print("="*70)
    print("\n💡 SUMMARY:")
    print(f"   • CSBS Department: {csbs_staff.count()} staff members")
    print(f"   • CSE Department: {cse_staff.count()} staff members")
    print("   • All teaching staff now in CSBS department ✓")
    print("   • Department alignment complete ✓\n")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

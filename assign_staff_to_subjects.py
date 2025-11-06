#!/usr/bin/env python
"""
Assign Separate Staff to Each Subject
"""

import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Staff, Subject, Course

def main():
    print("\n" + "="*70)
    print("ASSIGN SEPARATE STAFF TO SUBJECTS")
    print("="*70 + "\n")
    
    # Get all staff
    print("📋 AVAILABLE STAFF MEMBERS:")
    print("-" * 70)
    staff_list = Staff.objects.all().select_related('admin', 'course')
    for idx, s in enumerate(staff_list, 1):
        course_name = s.course.name if s.course else "No Course"
        print(f"{idx}. {s.admin.email:40} | Course: {course_name}")
    
    print(f"\nTotal Staff: {staff_list.count()}")
    
    # Get all subjects
    print("\n\n📚 CURRENT SUBJECT ASSIGNMENTS:")
    print("-" * 70)
    subjects = Subject.objects.all().select_related('staff', 'course')
    for sub in subjects:
        print(f"{sub.name:35} | Staff: {sub.staff.admin.email:30} | Course: {sub.course.name}")
    
    print(f"\nTotal Subjects: {subjects.count()}")
    
    # Create proper assignments
    print("\n\n🔄 CREATING PROPER STAFF ASSIGNMENTS:")
    print("-" * 70)
    
    # Get staff members
    try:
        ramkumar = Staff.objects.get(admin__email="ramkumar.cs@ksrct.ac.in")
        arun = Staff.objects.get(admin__email="arun.venkatesh@ksrct.ac.in")
        meena = Staff.objects.get(admin__email="meena.k@ksrct.ac.in")
        rekha = Staff.objects.get(admin__email="rekha.s@ksrct.ac.in")
        senthil = Staff.objects.get(admin__email="senthil.kumar@ksrct.ac.in")
        priya = Staff.objects.get(admin__email="priya.nair@ksrct.ac.in")
        mahesh = Staff.objects.get(admin__email="mahesh.k@ksrct.ac.in")
    except Exception as e:
        print(f"❌ Error getting staff: {e}")
        return
    
    # Subject assignments mapping
    assignments = {
        # Core CS Subjects
        "Computer Networks": ramkumar,
        "Artificial Intelligence": arun,
        "Professional Skills": meena,
        "C# Programming": rekha,
        "Digital Techniques": mahesh,
        
        # Duplicate subjects (CN, AI, PFS, DT, CSD IV)
        "CN": ramkumar,  # Computer Networks
        "AI": arun,      # Artificial Intelligence
        "PFS": meena,    # Professional Skills
        "DT": mahesh,    # Digital Techniques
        "Computer Science Design IV": senthil,
        "CSD IV": senthil,
        
        # Lab subjects
        "C# Programming Lab": rekha,
        "C# LAB": rekha,
        
        # Other subjects
        "Software and UI Engineering": priya,
        "SUE": priya,
        "Modern History": meena,
        "MH": meena,
        "Human History": meena,
        "HH": meena,
        "NPTEL Course": arun,
        "NPTEL": arun,
    }
    
    updated_count = 0
    for subject_name, staff in assignments.items():
        try:
            subject = Subject.objects.get(name=subject_name)
            old_staff = subject.staff
            subject.staff = staff
            subject.save()
            updated_count += 1
            print(f"✓ {subject_name:35} | {old_staff.admin.email:30} → {staff.admin.email}")
        except Subject.DoesNotExist:
            print(f"⚠ Subject not found: {subject_name}")
    
    print(f"\n   Total subjects updated: {updated_count}")
    
    # Show final assignments
    print("\n\n✅ FINAL SUBJECT ASSIGNMENTS:")
    print("="*70)
    
    # Group by staff
    staff_subjects = {}
    subjects = Subject.objects.all().select_related('staff', 'course').order_by('staff__admin__email', 'name')
    
    for sub in subjects:
        staff_email = sub.staff.admin.email
        if staff_email not in staff_subjects:
            staff_subjects[staff_email] = []
        staff_subjects[staff_email].append(sub.name)
    
    for staff_email, subject_list in sorted(staff_subjects.items()):
        print(f"\n📌 {staff_email}")
        print("-" * 70)
        for idx, subject_name in enumerate(subject_list, 1):
            print(f"   {idx}. {subject_name}")
        print(f"   Total: {len(subject_list)} subjects")
    
    print("\n" + "="*70)
    print("✅ STAFF ASSIGNMENTS COMPLETE!")
    print("="*70)
    print("\n💡 BENEFITS:")
    print("   ✓ Each subject has a dedicated staff member")
    print("   ✓ Workload distributed among staff")
    print("   ✓ Staff can take attendance for their subjects only")
    print("   ✓ Better course management\n")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

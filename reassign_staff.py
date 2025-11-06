#!/usr/bin/env python
"""
Check and Assign Staff to Subjects
"""

import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Staff, Subject

def main():
    print("\n" + "="*70)
    print("ASSIGN STAFF TO SUBJECTS")
    print("="*70 + "\n")
    
    # Get all staff
    staff_list = list(Staff.objects.all().select_related('admin'))
    
    print("📋 AVAILABLE STAFF:")
    print("-" * 70)
    for idx, s in enumerate(staff_list, 1):
        print(f"{idx}. {s.admin.email}")
    
    # Smart assignment based on available staff
    if len(staff_list) < 5:
        print("\n⚠️  Not enough staff members for separate assignments")
        return
    
    # Get specific staff (using actual emails)
    staff_emails = [s.admin.email for s in staff_list]
    
    # Find staff by checking existing assignments
    ramkumar = None
    arun = None
    meena = None
    rekha = None
    mahesh = None
    senthil = None
    priya = None
    
    for s in staff_list:
        email = s.admin.email.lower()
        if 'ramkumar' in email:
            ramkumar = s
        elif 'arun' in email:
            arun = s
        elif 'meena' in email:
            meena = s
        elif 'rekha' in email:
            rekha = s
        elif 'mahesh' in email:
            mahesh = s
        elif 'senthil' in email:
            senthil = s
        elif 'priya' in email or 'priya' in s.admin.first_name.lower():
            priya = s
    
    print("\n\n🔍 IDENTIFIED STAFF:")
    print("-" * 70)
    print(f"Ramkumar: {ramkumar.admin.email if ramkumar else 'NOT FOUND'}")
    print(f"Arun: {arun.admin.email if arun else 'NOT FOUND'}")
    print(f"Meena: {meena.admin.email if meena else 'NOT FOUND'}")
    print(f"Rekha: {rekha.admin.email if rekha else 'NOT FOUND'}")
    print(f"Mahesh: {mahesh.admin.email if mahesh else 'NOT FOUND'}")
    print(f"Senthil: {senthil.admin.email if senthil else 'NOT FOUND'}")
    print(f"Priya: {priya.admin.email if priya else 'NOT FOUND'}")
    
    # Use fallback staff if specific ones not found
    staff_pool = [ramkumar, arun, meena, rekha, mahesh, senthil, priya]
    staff_pool = [s for s in staff_pool if s is not None]  # Remove None values
    
    if len(staff_pool) < 5:
        # Not enough specific staff, use any available
        staff_pool = staff_list[:7]  # Use first 7 staff
    
    print(f"\n\n📌 USING {len(staff_pool)} STAFF MEMBERS FOR ASSIGNMENT")
    
    # Subject assignments
    assignments = {
        "Computer Networks": staff_pool[0] if len(staff_pool) > 0 else staff_list[0],
        "Artificial Intelligence": staff_pool[1] if len(staff_pool) > 1 else staff_list[0],
        "Professional Skills": staff_pool[2] if len(staff_pool) > 2 else staff_list[0],
        "Digital Techniques": staff_pool[3] if len(staff_pool) > 3 else staff_list[0],
        "Computer Science Design IV": staff_pool[4] if len(staff_pool) > 4 else staff_list[0],
        "C# Programming Lab": staff_pool[3] if len(staff_pool) > 3 else staff_list[0],
        "Software and UI Engineering": staff_pool[5] if len(staff_pool) > 5 else staff_list[0],
        "Modern History": staff_pool[2] if len(staff_pool) > 2 else staff_list[0],
        "Human History": staff_pool[2] if len(staff_pool) > 2 else staff_list[0],
        "NPTEL Course": staff_pool[1] if len(staff_pool) > 1 else staff_list[0],
        "C# Programming": staff_pool[3] if len(staff_pool) > 3 else staff_list[0],
        
        # Short names (duplicates)
        "CN": staff_pool[0] if len(staff_pool) > 0 else staff_list[0],
        "AI": staff_pool[1] if len(staff_pool) > 1 else staff_list[0],
        "PFS": staff_pool[2] if len(staff_pool) > 2 else staff_list[0],
        "DT": staff_pool[3] if len(staff_pool) > 3 else staff_list[0],
        "C#": staff_pool[3] if len(staff_pool) > 3 else staff_list[0],
    }
    
    print("\n\n🔄 UPDATING SUBJECT ASSIGNMENTS:")
    print("-" * 70)
    
    updated_count = 0
    for subject_name, staff in assignments.items():
        try:
            subject = Subject.objects.get(name=subject_name)
            old_staff_email = subject.staff.admin.email
            subject.staff = staff
            subject.save()
            updated_count += 1
            
            if old_staff_email != staff.admin.email:
                print(f"✓ {subject_name:35} | {old_staff_email} → {staff.admin.email}")
            else:
                print(f"- {subject_name:35} | {staff.admin.email} (no change)")
        except Subject.DoesNotExist:
            print(f"⚠ Subject not found: {subject_name}")
    
    print(f"\n   Total subjects updated: {updated_count}")
    
    # Show final distribution
    print("\n\n✅ FINAL STAFF WORKLOAD:")
    print("="*70)
    
    staff_subjects = {}
    subjects = Subject.objects.all().select_related('staff').order_by('staff__admin__email')
    
    for sub in subjects:
        staff_email = sub.staff.admin.email
        if staff_email not in staff_subjects:
            staff_subjects[staff_email] = []
        staff_subjects[staff_email].append(sub.name)
    
    for staff_email, subject_list in sorted(staff_subjects.items()):
        staff_name = next((s.admin.first_name + ' ' + s.admin.last_name for s in staff_list if s.admin.email == staff_email), 'Unknown')
        print(f"\n📌 {staff_name} ({staff_email})")
        print("-" * 70)
        for idx, subject_name in enumerate(subject_list, 1):
            print(f"   {idx}. {subject_name}")
        print(f"   Total: {len(subject_list)} subjects")
    
    print("\n" + "="*70)
    print("✅ STAFF ASSIGNMENT COMPLETE!")
    print("="*70 + "\n")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

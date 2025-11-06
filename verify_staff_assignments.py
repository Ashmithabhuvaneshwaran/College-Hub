#!/usr/bin/env python
"""
Verify Staff Assignments
"""

import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Staff, Subject

print("\n" + "="*80)
print("STAFF-SUBJECT ASSIGNMENT VERIFICATION")
print("="*80 + "\n")

# Get all subjects grouped by staff
subjects = Subject.objects.all().select_related('staff', 'course').order_by('staff__admin__email', 'name')

staff_subjects = {}
for sub in subjects:
    staff_email = sub.staff.admin.email
    staff_name = f"{sub.staff.admin.first_name} {sub.staff.admin.last_name}"
    
    if staff_email not in staff_subjects:
        staff_subjects[staff_email] = {
            'name': staff_name,
            'subjects': []
        }
    staff_subjects[staff_email]['subjects'].append(sub.name)

print("📊 STAFF WORKLOAD DISTRIBUTION:")
print("-" * 80)

for idx, (email, data) in enumerate(sorted(staff_subjects.items()), 1):
    subject_count = len(data['subjects'])
    print(f"\n{idx}. {data['name']} ({email})")
    print(f"   Subjects: {subject_count}")
    for sub_idx, subject in enumerate(data['subjects'], 1):
        print(f"      {sub_idx}. {subject}")

print("\n" + "="*80)
print(f"Total Staff Teaching: {len(staff_subjects)}")
print(f"Total Subjects: {Subject.objects.count()}")
print("="*80 + "\n")

print("✅ DISTRIBUTION SUMMARY:")
print("-" * 80)
for email, data in sorted(staff_subjects.items(), key=lambda x: len(x[1]['subjects']), reverse=True):
    print(f"  {data['name']:30} → {len(data['subjects']):2} subjects")

print("\n")

#!/usr/bin/env python
"""
Verify Session Connection
"""

import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Session, Student, Course

session = Session.objects.first()
print(f'\n✅ CURRENT SESSION: {session}')
print(f'   Session ID: {session.id}\n')

print('📋 STUDENTS CONNECTED TO THIS SESSION:')
print('-' * 70)

students = Student.objects.filter(session=session).select_related('admin', 'course')
for idx, s in enumerate(students, 1):
    course_name = s.course.name if s.course else "No Course"
    print(f'{idx}. {s.admin.email:40} | Course: {course_name}')

print(f'\n📊 Total Students: {students.count()}')
print(f'📅 Session: {session}\n')

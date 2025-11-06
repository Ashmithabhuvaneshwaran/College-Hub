#!/usr/bin/env python
"""
Session Management Script
- Deletes old/outdated sessions
- Creates current academic year session (2025-2026)
- Updates all students to use the current session
"""

import os
import sys
import django
from datetime import date

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Session, Student, Attendance

def main():
    print("\n" + "="*60)
    print("SESSION MANAGEMENT SYSTEM")
    print("="*60 + "\n")
    
    # Step 1: Show current sessions
    print("📋 CURRENT SESSIONS IN DATABASE:")
    print("-" * 60)
    all_sessions = Session.objects.all()
    for session in all_sessions:
        print(f"   ID: {session.id} | {session}")
    print()
    
    # Step 2: Check which sessions are being used
    print("🔍 CHECKING SESSION USAGE:")
    print("-" * 60)
    
    # Check students using sessions
    student_sessions = Student.objects.filter(session__isnull=False).values_list('session_id', flat=True).distinct()
    print(f"   Sessions used by Students: {list(student_sessions)}")
    
    # Check attendance using sessions
    attendance_sessions = Attendance.objects.values_list('session_id', flat=True).distinct()
    print(f"   Sessions used by Attendance: {list(attendance_sessions)}")
    print()
    
    # Step 3: Define current academic year
    # Academic year 2025-2026
    current_start = date(2025, 6, 1)  # June 1, 2025
    current_end = date(2026, 5, 31)   # May 31, 2026
    
    print("📅 CURRENT ACADEMIC YEAR:")
    print("-" * 60)
    print(f"   Start Date: {current_start}")
    print(f"   End Date: {current_end}")
    print()
    
    # Step 4: Check if current session exists
    current_session, created = Session.objects.get_or_create(
        start_year=current_start,
        end_year=current_end
    )
    
    if created:
        print(f"✅ Created new session: {current_session} (ID: {current_session.id})")
    else:
        print(f"✅ Current session already exists: {current_session} (ID: {current_session.id})")
    print()
    
    # Step 5: Update all students to current session
    print("🔄 UPDATING STUDENTS TO CURRENT SESSION:")
    print("-" * 60)
    students = Student.objects.all()
    updated_count = 0
    
    for student in students:
        if student.session != current_session:
            old_session = student.session
            student.session = current_session
            student.save()
            updated_count += 1
            print(f"   ✓ Updated: {student.admin.email} | {old_session} → {current_session}")
    
    if updated_count == 0:
        print("   ℹ️  All students already on current session")
    else:
        print(f"\n   Total students updated: {updated_count}")
    print()
    
    # Step 6: Identify old sessions that can be deleted
    print("🗑️  OLD SESSIONS (CANDIDATES FOR DELETION):")
    print("-" * 60)
    
    old_sessions = Session.objects.exclude(id=current_session.id)
    
    if not old_sessions.exists():
        print("   ℹ️  No old sessions found")
    else:
        for session in old_sessions:
            # Check if this session is still being used
            student_count = Student.objects.filter(session=session).count()
            attendance_count = Attendance.objects.filter(session=session).count()
            
            print(f"\n   Session ID {session.id}: {session}")
            print(f"      - Students using: {student_count}")
            print(f"      - Attendance records: {attendance_count}")
            
            if student_count == 0 and attendance_count == 0:
                print(f"      ✅ Safe to delete (no dependencies)")
            else:
                print(f"      ⚠️  Cannot delete (has dependencies)")
    print()
    
    # Step 7: Delete old unused sessions
    print("🗑️  DELETING UNUSED OLD SESSIONS:")
    print("-" * 60)
    
    deleted_count = 0
    for session in old_sessions:
        student_count = Student.objects.filter(session=session).count()
        attendance_count = Attendance.objects.filter(session=session).count()
        
        if student_count == 0 and attendance_count == 0:
            session_str = str(session)
            session_id = session.id
            session.delete()
            deleted_count += 1
            print(f"   ✓ Deleted: ID {session_id} - {session_str}")
    
    if deleted_count == 0:
        print("   ℹ️  No sessions deleted (all have dependencies or only current exists)")
    else:
        print(f"\n   Total sessions deleted: {deleted_count}")
    print()
    
    # Step 8: Final summary
    print("="*60)
    print("✅ SESSION MANAGEMENT COMPLETE!")
    print("="*60)
    print(f"\n📊 FINAL STATUS:")
    print("-" * 60)
    remaining_sessions = Session.objects.all()
    print(f"   Total sessions in database: {remaining_sessions.count()}")
    for session in remaining_sessions:
        student_count = Student.objects.filter(session=session).count()
        attendance_count = Attendance.objects.filter(session=session).count()
        is_current = " ⭐ CURRENT" if session.id == current_session.id else ""
        print(f"   - ID {session.id}: {session}{is_current}")
        print(f"     Students: {student_count} | Attendance: {attendance_count}")
    print()
    
    print("💡 RECOMMENDATIONS:")
    print("-" * 60)
    print("   1. All students are now on the current session (2025-2026)")
    print("   2. Old sessions with attendance data have been preserved")
    print("   3. Only unused sessions have been deleted")
    print("   4. Use this current session for all new operations")
    print()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

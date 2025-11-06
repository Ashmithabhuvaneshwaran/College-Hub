#!/usr/bin/env python
"""
Add New Session
Quick script to add a new academic session
"""

import os
import sys
import django
from datetime import date

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Session

def add_session(start_date, end_date):
    """Add a new session"""
    session, created = Session.objects.get_or_create(
        start_year=start_date,
        end_year=end_date
    )
    
    if created:
        print(f"✅ Created new session: {session} (ID: {session.id})")
    else:
        print(f"ℹ️  Session already exists: {session} (ID: {session.id})")
    
    return session

def main():
    print("\n" + "="*60)
    print("ADD NEW SESSION")
    print("="*60 + "\n")
    
    # Define common academic years
    sessions_to_add = [
        # Academic Year 2025-2026 (Current)
        (date(2025, 6, 1), date(2026, 5, 31)),
        
        # Academic Year 2026-2027 (Next)
        (date(2026, 6, 1), date(2027, 5, 31)),
        
        # Academic Year 2027-2028 (Future)
        (date(2027, 6, 1), date(2028, 5, 31)),
    ]
    
    print("Adding academic year sessions:\n")
    
    for start, end in sessions_to_add:
        add_session(start, end)
    
    print("\n" + "="*60)
    print("ALL SESSIONS IN DATABASE:")
    print("="*60 + "\n")
    
    all_sessions = Session.objects.all().order_by('start_year')
    for session in all_sessions:
        print(f"   ID {session.id}: {session}")
    
    print(f"\n   Total sessions: {all_sessions.count()}\n")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

"""
Script to populate CSBS Department Timetable based on the provided schedule
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')
django.setup()

from main_app.models import Course, Subject, Staff, Timetable

def create_csbs_timetable():
    """Create timetable for CSBS department"""
    
    print("=" * 80)
    print("CREATING CSBS DEPARTMENT TIMETABLE")
    print("=" * 80)
    
    # Get or create CSBS course
    course, created = Course.objects.get_or_create(name='CSBS')
    if created:
        print(f"✅ Created new course: {course.name}")
    else:
        print(f"✓ Found existing course: {course.name}")
    
    # Delete existing timetable entries for CSBS
    deleted_count = Timetable.objects.filter(course=course).delete()[0]
    print(f"✓ Cleared {deleted_count} existing timetable entries")
    
    # Create subjects if they don't exist
    subjects_data = {
        'CN': 'Computer Networks',
        'AI': 'Artificial Intelligence',
        'PFS': 'Professional Skills',
        'DT': 'Digital Techniques',
        'CSD IV': 'Computer Science Design IV',
        'C# LAB': 'C# Programming Lab',
        'SUE': 'Software and UI Engineering',
        'MH': 'Modern History',
        'HH': 'Human History',
        'NPTEL': 'NPTEL Course',
        'C#': 'C# Programming',
    }
    
    subjects = {}
    for code, name in subjects_data.items():
        subject, created = Subject.objects.get_or_create(
            name=name,
            defaults={'course': course, 'staff': Staff.objects.first()}
        )
        subjects[code] = subject
        if created:
            print(f"✅ Created subject: {name} ({code})")
    
    print("\n" + "=" * 80)
    print("POPULATING TIMETABLE")
    print("=" * 80)
    
    # Timetable schedule based on the image
    schedule = [
        # MONDAY
        {'day': 'MONDAY', 'period': 'I', 'subject': None, 'notes': 'OE'},
        {'day': 'MONDAY', 'period': 'III', 'subject': 'CSD IV'},
        {'day': 'MONDAY', 'period': 'V', 'subject': 'C#'},
        {'day': 'MONDAY', 'period': 'VI', 'subject': 'SUE'},
        {'day': 'MONDAY', 'period': 'VII', 'subject': 'CN'},
        
        # TUESDAY
        {'day': 'TUESDAY', 'period': 'I', 'subject': 'CN'},
        {'day': 'TUESDAY', 'period': 'II', 'subject': 'AI'},
        {'day': 'TUESDAY', 'period': 'III', 'subject': 'AI'},
        {'day': 'TUESDAY', 'period': 'IV', 'subject': 'C# LAB', 'is_lab': True},
        {'day': 'TUESDAY', 'period': 'VI', 'subject': 'C# LAB', 'is_lab': True},
        
        # WEDNESDAY
        {'day': 'WEDNESDAY', 'period': 'I', 'subject': 'PFS'},
        {'day': 'WEDNESDAY', 'period': 'II', 'is_break': True, 'notes': 'INTERVAL'},
        {'day': 'WEDNESDAY', 'period': 'III', 'subject': 'AI'},
        {'day': 'WEDNESDAY', 'period': 'IV', 'subject': 'CN LAB', 'is_lab': True, 'notes': 'C# LAB'},
        {'day': 'WEDNESDAY', 'period': 'V', 'is_break': True, 'notes': 'LUNCH'},
        {'day': 'WEDNESDAY', 'period': 'VI', 'subject': 'CN LAB', 'is_lab': True, 'notes': 'C# LAB'},
        
        # THURSDAY
        {'day': 'THURSDAY', 'period': 'I', 'subject': 'DT'},
        {'day': 'THURSDAY', 'period': 'III', 'subject': 'CN'},
        {'day': 'THURSDAY', 'period': 'IV', 'subject': 'SUE'},
        {'day': 'THURSDAY', 'period': 'V', 'subject': 'DT'},
        {'day': 'THURSDAY', 'period': 'VI', 'subject': 'HH'},
        {'day': 'THURSDAY', 'period': 'VII', 'subject': 'DT'},
        
        # FRIDAY
        {'day': 'FRIDAY', 'period': 'I', 'subject': 'PFS'},
        {'day': 'FRIDAY', 'period': 'III', 'subject': 'AI'},
        {'day': 'FRIDAY', 'period': 'IV', 'subject': 'C#'},
        {'day': 'FRIDAY', 'period': 'V', 'subject': 'PFS'},
        {'day': 'FRIDAY', 'period': 'VI', 'subject': 'NPTEL'},
        {'day': 'FRIDAY', 'period': 'VII', 'subject': 'C#'},
        
        # SATURDAY
        {'day': 'SATURDAY', 'period': 'I', 'is_activity': True, 'notes': 'ACTIVITY'},
        {'day': 'SATURDAY', 'period': 'III', 'is_activity': True, 'notes': 'ACTIVITY'},
        {'day': 'SATURDAY', 'period': 'IV', 'subject': 'MH'},
        {'day': 'SATURDAY', 'period': 'V', 'is_activity': True, 'notes': 'ACTIVITY'},
        {'day': 'SATURDAY', 'period': 'VII', 'subject': 'MH'},
    ]
    
    created_count = 0
    for entry in schedule:
        day = entry['day']
        period = entry['period']
        subject_code = entry.get('subject')
        is_lab = entry.get('is_lab', False)
        is_break = entry.get('is_break', False)
        is_activity = entry.get('is_activity', False)
        notes = entry.get('notes', '')
        
        # Get subject object if specified
        subject_obj = subjects.get(subject_code) if subject_code else None
        
        timetable_entry = Timetable.objects.create(
            course=course,
            day=day,
            period=period,
            subject=subject_obj,
            is_lab=is_lab,
            is_break=is_break,
            is_activity=is_activity,
            notes=notes
        )
        created_count += 1
        
        # Display entry
        if is_break:
            print(f"✅ {day:10s} Period {period:3s} - BREAK/INTERVAL")
        elif is_activity:
            print(f"✅ {day:10s} Period {period:3s} - ACTIVITY")
        elif subject_obj:
            lab_marker = " [LAB]" if is_lab else ""
            print(f"✅ {day:10s} Period {period:3s} - {subject_obj.name}{lab_marker}")
        else:
            print(f"✅ {day:10s} Period {period:3s} - {notes}")
    
    print("\n" + "=" * 80)
    print(f"✅ TIMETABLE CREATED SUCCESSFULLY!")
    print(f"Total entries: {created_count}")
    print("=" * 80)
    
    # Display summary
    print("\n📊 SUMMARY:")
    print(f"   Course: {course.name}")
    print(f"   Total Classes: {Timetable.objects.filter(course=course, subject__isnull=False).count()}")
    print(f"   Lab Sessions: {Timetable.objects.filter(course=course, is_lab=True).count()}")
    print(f"   Activities: {Timetable.objects.filter(course=course, is_activity=True).count()}")
    print(f"   Breaks: {Timetable.objects.filter(course=course, is_break=True).count()}")
    print("=" * 80)

if __name__ == '__main__':
    create_csbs_timetable()

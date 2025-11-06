#!/usr/bin/env python
"""
Test Course Extraction from Resume
"""

import os
import sys

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management_system.settings')

import django
django.setup()

from main_app.resume_parser import parse_resume, _extract_course, _extract_text

def test_course_extraction():
    print("\n" + "="*70)
    print("TEST COURSE EXTRACTION FROM RESUME")
    print("="*70 + "\n")
    
    # Test with sample text from the resume image
    sample_text = """
    SAIMOHANA K
    Tamil Nadu, India
    +(91) 6374708815 saimohanakgmail.com
    https://www.linkedin.com/in/sai-mohana-b0764a295
    
    Education
    K S Rangasamy College of Technology, Tamil Nadu.
    Bachelor of Technology in Computer Science And Business Systems
    CGPA-8.5
    Sept 2023 - June 2027
    """
    
    print("📄 SAMPLE RESUME TEXT:")
    print("-" * 70)
    print(sample_text)
    
    print("\n\n🔍 EXTRACTING COURSE:")
    print("-" * 70)
    course = _extract_course(sample_text)
    
    if course:
        print(f"✅ Course extracted: {course}")
    else:
        print("❌ No course found")
    
    print("\n\n" + "="*70)
    print("EXPECTED RESULT: CSBS")
    print(f"ACTUAL RESULT: {course}")
    print("="*70)
    
    if course == "CSBS":
        print("\n✅ TEST PASSED! Course extraction working correctly.")
    else:
        print("\n❌ TEST FAILED! Expected 'CSBS' but got:", course)
    
    # Test full parse_resume function
    print("\n\n" + "="*70)
    print("TEST FULL RESUME PARSING")
    print("="*70 + "\n")
    
    # Create a temporary file with sample text
    import tempfile
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write(sample_text)
        temp_file = f.name
    
    try:
        result = parse_resume(temp_file)
        print("📋 PARSED DATA:")
        print("-" * 70)
        print(f"Name: {result.get('first_name')} {result.get('last_name')}")
        print(f"Email: {result.get('email')}")
        print(f"Phone: {result.get('phone')}")
        print(f"Gender: {result.get('gender')}")
        print(f"User Type: {result.get('user_type')}")
        print(f"Course: {result.get('course')} ✅")
        
        if result.get('course') == 'CSBS':
            print("\n✅ FULL PARSING TEST PASSED!")
        else:
            print(f"\n⚠️  Course extracted as: {result.get('course')} (Expected: CSBS)")
            
    finally:
        # Clean up temp file
        if os.path.exists(temp_file):
            os.remove(temp_file)
    
    print("\n\n" + "="*70)
    print("ADDITIONAL COURSE PATTERN TESTS")
    print("="*70 + "\n")
    
    test_cases = [
        ("Bachelor of Technology in Computer Science And Business Systems", "CSBS"),
        ("BTech in Computer Science and Business Systems", "CSBS"),
        ("B.Tech Computer Science & Business Systems", "CSBS"),
        ("Bachelor of Engineering in Computer Science and Engineering", "CSE"),
        ("BTech CSE", "CSE"),
        ("Bachelor of Technology in Information Technology", "IT"),
        ("BE in Electronics and Communication Engineering", "ECE"),
        ("Mechanical Engineering", "MECH"),
        ("Artificial Intelligence and Data Science", "AIDS"),
    ]
    
    for text, expected in test_cases:
        result = _extract_course(text)
        status = "✅" if result == expected else "❌"
        print(f"{status} '{text[:50]}...' → Expected: {expected}, Got: {result}")
    
    print("\n" + "="*70)
    print("COURSE EXTRACTION TESTS COMPLETE")
    print("="*70 + "\n")

if __name__ == "__main__":
    try:
        test_course_extraction()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

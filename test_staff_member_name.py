"""Test that 'Staff Member' is NOT extracted as a name"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main_app.resume_parser import parse_resume, _extract_name

def test_staff_member_not_as_name():
    """Verify that 'Staff Member' is skipped during name extraction"""
    
    print("=" * 80)
    print("TEST: 'Staff Member' Should NOT Be Extracted as Name")
    print("=" * 80)
    
    test_cases = [
        {
            'text': """Staff Member
Email: john.doe@ksrct.ac.in
Phone: 9876543210
Department: Computer Science""",
            'description': "Resume with 'Staff Member' at top (no actual name)",
            'expected_first': None,  # Should return None since no real name found
            'expected_last': None
        },
        {
            'text': """Teaching Staff
Email: teacher@ksrct.ac.in
Phone: 9876543210
Experience: 5 years""",
            'description': "Resume with 'Teaching Staff' at top (no actual name)",
            'expected_first': None,
            'expected_last': None
        },
        {
            'text': """Staff Member

John Doe
Email: john.doe@ksrct.ac.in
Phone: 9876543210""",
            'description': "Resume with 'Staff Member' header then actual name",
            'expected_first': "John",
            'expected_last': "Doe"
        },
        {
            'text': """Faculty Member
Email: faculty@college.edu
Phone: 1234567890""",
            'description': "Resume with 'Faculty Member' (no actual name)",
            'expected_first': None,
            'expected_last': None
        },
        {
            'text': """Dr. Priya Sharma
Staff Member
Email: priya@ksrct.ac.in
Phone: 9999999999""",
            'description': "Resume with actual name first, then 'Staff Member' descriptor",
            'expected_first': "Priya",
            'expected_last': "Sharma"
        },
    ]
    
    passed = 0
    failed = 0
    
    for i, test in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test['description']}")
        print("-" * 80)
        
        first_name, last_name = _extract_name(test['text'])
        
        expected_first = test['expected_first']
        expected_last = test['expected_last']
        
        # Check results
        first_match = first_name == expected_first
        last_match = last_name == expected_last
        
        if first_match and last_match:
            print(f"✅ PASS")
            print(f"   Extracted: '{first_name}' '{last_name}'")
            print(f"   Expected: '{expected_first}' '{expected_last}'")
            passed += 1
        else:
            print(f"❌ FAIL")
            print(f"   Extracted: '{first_name}' '{last_name}'")
            print(f"   Expected: '{expected_first}' '{expected_last}'")
            failed += 1
    
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print(f"Total Tests: {len(test_cases)}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {(passed/len(test_cases)*100):.1f}%")
    print("=" * 80)
    
    if failed == 0:
        print("\n🎉 ALL TESTS PASSED!")
        print("\n✅ 'Staff Member' and similar user type indicators are correctly skipped")
        print("   They will NOT be extracted as names!")
    else:
        print("\n❌ SOME TESTS FAILED")

if __name__ == '__main__':
    test_staff_member_not_as_name()

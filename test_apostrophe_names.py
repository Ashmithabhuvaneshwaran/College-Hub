"""Test extraction of names with apostrophes"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main_app.resume_parser import _extract_name

def test_apostrophe_names():
    """Test that names with apostrophes are correctly extracted"""
    
    print("=" * 80)
    print("TEST: Names with Apostrophes")
    print("=" * 80)
    
    test_cases = [
        {
            'text': """Koriand'r
Email: hello@resumeworder.com
Phone: 9876543210
Staff Member
Department: Computer Science""",
            'expected_first': "Koriand'r",
            'expected_last': "",
            'description': "Single-word name with apostrophe: Koriand'r"
        },
        {
            'text': """O'Brien Smith
Email: obrien@example.com
Phone: 1234567890""",
            'expected_first': "O'Brien",
            'expected_last': "Smith",
            'description': "First name with apostrophe: O'Brien Smith"
        },
        {
            'text': """Mary O'Connor
Email: mary@example.com""",
            'expected_first': "Mary",
            'expected_last': "O'Connor",
            'description': "Last name with apostrophe: Mary O'Connor"
        },
    ]
    
    for i, test in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test['description']}")
        print("-" * 80)
        
        first_name, last_name = _extract_name(test['text'])
        
        print(f"Input text (first 100 chars):")
        print(f"  {test['text'][:100]}...")
        print(f"\nExtracted: '{first_name}' '{last_name}'")
        print(f"Expected:  '{test['expected_first']}' '{test['expected_last']}'")
        
        if first_name == test['expected_first'] and last_name == test['expected_last']:
            print("✅ PASS")
        else:
            print("❌ FAIL - Apostrophe is causing issues!")

if __name__ == '__main__':
    test_apostrophe_names()

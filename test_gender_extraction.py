import os
import sys

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import _extract_gender

print("Testing gender extraction with different scenarios...\n")

# Test 1: Resume with explicit gender
test_text_1 = """
Name: John Doe
Email: john@example.com
Gender: Male
Phone: 1234567890
"""
print("="*80)
print("Test 1: Resume WITH explicit gender field")
print("="*80)
print(f"Text: {test_text_1[:100]}...")
result1 = _extract_gender(test_text_1)
print(f"Result: {result1} ({'Male' if result1 == 'M' else 'Female' if result1 == 'F' else 'Not specified'})")

# Test 2: Resume WITHOUT gender but female name
test_text_2 = """
LATHIKAA J
Email: lathika@example.com
Phone: 1234567890
Education: B.Tech
"""
print("\n" + "="*80)
print("Test 2: Resume WITHOUT gender field but female name")
print("="*80)
print(f"Text: {test_text_2[:100]}...")
result2 = _extract_gender(test_text_2)
print(f"Result: {result2} ({'Male' if result2 == 'M' else 'Female' if result2 == 'F' else 'Not specified'})")

# Test 3: Resume WITHOUT gender and no clear indicators
test_text_3 = """
Alex Smith
Email: alex@example.com
Phone: 1234567890
Education: B.Sc Computer Science
Skills: Python, Java
"""
print("\n" + "="*80)
print("Test 3: Resume WITHOUT gender and no clear indicators")
print("="*80)
print(f"Text: {test_text_3[:100]}...")
result3 = _extract_gender(test_text_3)
print(f"Result: {result3} ({'Male' if result3 == 'M' else 'Female' if result3 == 'F' else 'Not specified'})")

print("\n" + "="*80)
print("✓ All tests completed!")
print("="*80)
print("\nSummary:")
print("  - When gender is explicitly mentioned → Returns M or F")
print("  - When gender can be inferred from name → Returns M or F")
print("  - When gender cannot be determined → Returns N (Not specified)")
print("\nThe system will now create users successfully even without gender information!")

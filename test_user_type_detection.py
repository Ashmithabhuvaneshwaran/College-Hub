import os
import sys

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import parse_resume, _extract_text, _guess_user_type

# Test lathika.pdf user type detection
file_path = r'c:\Users\vishn\Downloads\deepcollege\college-erp\media\resumes\lathika.pdf'

print(f"Testing user type detection on: {file_path}\n")

text = _extract_text(file_path)

print("="*80)
print("Key Text Sections:")
print("="*80)
print(text[:800])
print("\n")

# Check for keywords
print("="*80)
print("Keyword Analysis:")
print("="*80)

lower = text.lower()

if 'student' in lower:
    print("✓ Contains 'student' keyword")
    import re
    matches = re.finditer(r'.{0,40}student.{0,40}', lower)
    for match in matches:
        print(f"  Context: ...{match.group()}...")

if 'cgpa' in lower:
    print("✓ Contains 'CGPA' (indicates active student)")
    
if 'present' in lower:
    print("✓ Contains 'present' (might indicate currently studying)")
    
if 'bachelor' in lower or 'b.tech' in lower:
    print("✓ Contains bachelor's degree reference")

print("\n")

# Guess user type
user_type = _guess_user_type(text)
print("="*80)
print(f"Detected User Type: {user_type}")
print(f"User Type Display: {'Admin' if user_type == 1 else 'Staff' if user_type == 2 else 'Student'}")
print("="*80)

print("\n")

# Full parse
parsed_data = parse_resume(file_path)
print("="*80)
print("Complete Parse Results:")
print("="*80)
print(f"  First Name: {parsed_data['first_name']}")
print(f"  Last Name: {parsed_data['last_name']}")
print(f"  Email: {parsed_data['email']}")
print(f"  Phone: {parsed_data['phone']}")
print(f"  Gender: {parsed_data['gender']} ({'Male' if parsed_data['gender'] == 'M' else 'Female' if parsed_data['gender'] == 'F' else 'Not determined'})")
print(f"  User Type: {parsed_data['user_type']} ({'Admin' if parsed_data['user_type'] == 1 else 'Staff' if parsed_data['user_type'] == 2 else 'Student'})")

if parsed_data['user_type'] == 3:
    print("\n✓ SUCCESS! User correctly identified as STUDENT")
else:
    print(f"\n✗ FAILED: User identified as {'Staff' if parsed_data['user_type'] == 2 else 'Admin'} instead of Student")

import os
import sys

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import _extract_text, _extract_gender

# Test lathika.pdf with improved gender detection
file_path = r'c:\Users\vishn\Downloads\deepcollege\college-erp\media\resumes\lathika.pdf'

print(f"Testing improved gender detection on: {file_path}\n")

text = _extract_text(file_path)

print("="*80)
print("Extracted Text (first 1000 chars):")
print("="*80)
print(text[:1000])
print("\n")

print("="*80)
print("Gender Detection Test:")
print("="*80)

# Try gender detection
gender = _extract_gender(text)
print(f"\nDetected Gender: {gender}")
print(f"Gender Display: {'Male' if gender == 'M' else 'Female' if gender == 'F' else 'Not determined'}")

# Check for specific patterns
text_lower = text.lower()
if 'gender' in text_lower:
    print("\n✓ Found 'gender' keyword in text")
    # Find context around gender
    import re
    matches = re.finditer(r'.{0,50}gender.{0,50}', text_lower)
    for match in matches:
        print(f"  Context: ...{match.group()}...")
        
if 'genter' in text_lower:
    print("\n✓ Found 'genter' keyword in text (typo)")
    # Find context around genter
    import re
    matches = re.finditer(r'.{0,50}genter.{0,50}', text_lower)
    for match in matches:
        print(f"  Context: ...{match.group()}...")

if 'female' in text_lower:
    print("\n✓ Found 'female' keyword in text")
    # Find context
    import re
    matches = re.finditer(r'.{0,50}female.{0,50}', text_lower)
    for match in matches:
        print(f"  Context: ...{match.group()}...")

if 'male' in text_lower and 'female' not in text_lower:
    print("\n✓ Found 'male' keyword in text")

# Check name
print(f"\n\nName Analysis:")
lines = text.split('\n')
if lines:
    first_line = lines[0].strip()
    print(f"First line (likely name): {first_line}")
    
    # Check if name suggests female
    if first_line.lower().endswith(('a', 'i', 'ka', 'ika')):
        print("✓ Name ending suggests female gender")

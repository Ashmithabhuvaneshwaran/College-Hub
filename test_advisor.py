import sys
sys.path.insert(0, '.')
from main_app.resume_parser import _guess_user_type
import re

text = """John Doe
Email: john@college.edu

Academic Advisor, Student Affairs
K.S. Rangasamy College
Experience: 5 years
"""

print("Text:", text)
print("\nChecking patterns:")
print(f"  Has 'advisor': {'advisor' in text.lower()}")
print(f"  Has 'academic advisor': {bool(re.search(r'academic\s+advisor', text.lower()))}")
print(f"  Pattern match: {bool(re.search(r'\\b(manager|supervisor|coordinator|director|head|advisor)\\b', text.lower()))}")

result = _guess_user_type(text)
print(f"\nResult: {result} ({'Staff' if result == 2 else 'Student'})")

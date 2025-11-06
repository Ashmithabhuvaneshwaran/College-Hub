import os
import sys

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import debug_resume_parsing, _extract_text

# Test lathika.pdf
file_path = r'c:\Users\vishn\Downloads\deepcollege\college-erp\media\resumes\lathika.pdf'

if os.path.exists(file_path):
    print(f"Testing resume parser on: {file_path}\n")
    
    # First, let's see the raw text
    text = _extract_text(file_path)
    print("=" * 80)
    print("FULL RAW TEXT:")
    print("=" * 80)
    print(text)
    print("\n" + "=" * 80)
    print("PARSER DEBUG OUTPUT:")
    print("=" * 80)
    
    # Now run the debug parser
    result = debug_resume_parsing(file_path)
else:
    print(f"File not found: {file_path}")

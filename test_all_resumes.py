import os
import sys

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import _extract_text, _extract_gender

# Test all PDF files
resumes_dir = r'c:\Users\vishn\Downloads\deepcollege\college-erp\media\resumes'

pdf_files = [f for f in os.listdir(resumes_dir) if f.endswith('.pdf')]

for pdf_file in pdf_files:
    file_path = os.path.join(resumes_dir, pdf_file)
    print(f"\n{'='*80}")
    print(f"File: {pdf_file}")
    print('='*80)
    
    text = _extract_text(file_path)
    
    # Check for gender keywords
    if 'gender' in text.lower() or 'male' in text.lower() or 'female' in text.lower():
        print("✓ Contains gender-related keywords!")
        
        # Print lines containing gender
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in ['gender', 'male', 'female', 'sex']):
                print(f"Line {i+1}: {line.strip()}")
        
        # Show first 800 chars
        print("\nFirst 800 characters:")
        print(text[:800])
        
        # Try to extract gender
        gender = _extract_gender(text)
        print(f"\nExtracted gender: {gender}")
    else:
        print("✗ No gender-related keywords found")
        print(f"First 300 chars: {text[:300]}")

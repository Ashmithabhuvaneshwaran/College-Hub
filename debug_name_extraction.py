import os
import sys
import re

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(__file__))

test_text = """Dr. S. Ramkumar
Email: ramkumar.cs@ksrct.ac.in
"""

lines = test_text.splitlines()

print("Debugging name extraction for 'Dr. S. Ramkumar'\n")
print("="*80)

for i, line in enumerate(lines[:5]):
    line = line.strip()
    if not line:
        continue
    
    print(f"\nLine {i}: '{line}'")
    
    # Remove titles
    cleaned_line = line
    titles = [r'\bDr\.?\s+', r'\bMr\.?\s+', r'\bMs\.?\s+', r'\bMrs\.?\s+', 
              r'\bProf\.?\s+', r'\bProfessor\s+', r'\bDr\b\s+']
    for title in titles:
        cleaned_line = re.sub(title, '', cleaned_line, flags=re.IGNORECASE)
    
    print(f"  After removing titles: '{cleaned_line}'")
    
    # Remove punctuation
    cleaned = re.sub(r'[^\w\s]', '', cleaned_line)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    
    print(f"  After removing punctuation: '{cleaned}'")
    
    words = cleaned.split()
    print(f"  Words: {words} (count: {len(words)})")
    
    # Check conditions (NEW LOGIC)
    if 2 <= len(words) <= 5:
        print(f"  ✓ Word count OK (2-5)")
        if all(len(word) >= 1 and word.isalpha() for word in words):
            print(f"  ✓ All words are alphabetic")
            if any(len(word) >= 2 for word in words):
                print(f"  ✓ At least one word >= 2 chars")
                print(f"  → This should be a CANDIDATE!")
            else:
                print(f"  ✗ No word is >= 2 chars (e.g., 'S K')")
        else:
            print(f"  ✗ Not all words are alphabetic")
            for j, word in enumerate(words):
                print(f"    Word {j}: '{word}' - len={len(word)}, isalpha={word.isalpha()}")
    else:
        print(f"  ✗ Wrong word count (not 2-5)")

import re

test_text = """Dr. S. Ramkumar
Email: ramkumar.cs@ksrct.ac.in
Phone: +91-9876543210
Assistant Professor, K.S. Rangasamy College of Technology (2016–Present)"""

lines = test_text.split('\n')
candidates = []

skip_patterns = [
    r'^(phone|mobile|email|address|objective|summary|skills|experience|education|projects|certifications?)',
    r'@',
    r'\d{5,}',
    r'^(linkedin|github|portfolio)',
    r'curriculum vitae',
    r'resume',
]

for i, line in enumerate(lines[:10]):  # Check first 10 lines
    line = line.strip()
    if not line or len(line) < 4:
        continue
    
    print(f"\n{'='*80}")
    print(f"Line {i}: '{line}'")
    
    # Check skip patterns
    skip = False
    for pattern in skip_patterns:
        if re.search(pattern, line, re.IGNORECASE):
            print(f"  ⊗ SKIPPED by pattern: {pattern}")
            skip = True
            break
    
    if skip:
        continue
    
    # Clean the line - but first handle titles
    cleaned_line = line
    
    # Remove common titles
    titles = [r'\bDr\.?\s+', r'\bMr\.?\s+', r'\bMs\.?\s+', r'\bMrs\.?\s+', 
              r'\bProf\.?\s+', r'\bProfessor\s+', r'\bDr\b\s+']
    for title in titles:
        cleaned_line = re.sub(title, '', cleaned_line, flags=re.IGNORECASE)
    
    print(f"  After removing titles: '{cleaned_line}'")
    
    # Remove punctuation
    cleaned = re.sub(r'[^\w\s]', '', cleaned_line)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    
    print(f"  After removing punctuation: '{cleaned}'")
    
    if not cleaned:
        print("  ⊗ Empty after cleaning")
        continue
    
    # Name should be 2-5 words
    words = cleaned.split()
    print(f"  Words: {words} (count: {len(words)})")
    
    if 2 <= len(words) <= 5:
        print(f"  ✓ Word count OK (2-5)")
        # All words should be alphabetic
        if all(len(word) >= 1 and word.isalpha() for word in words):
            print(f"  ✓ All words are alphabetic")
            # At least one word must be >= 2 chars
            if any(len(word) >= 2 for word in words):
                print(f"  ✓ At least one word >= 2 chars")
                candidate = {
                    'line': cleaned,
                    'words': words,
                    'position': i,
                    'original': line
                }
                candidates.append(candidate)
                print(f"  → ADDED AS CANDIDATE!")
            else:
                print(f"  ⊗ All words too short")
        else:
            non_alpha = [w for w in words if not w.isalpha()]
            print(f"  ⊗ Non-alphabetic words: {non_alpha}")
    else:
        print(f"  ⊗ Word count out of range: {len(words)}")

print(f"\n\n{'='*80}")
print(f"Total candidates found: {len(candidates)}")
print(f"{'='*80}\n")

if not candidates:
    print("NO CANDIDATES - would return (None, None)")
else:
    print("\nScoring candidates:\n")
    
    best_candidate = None
    best_score = -1
    
    for idx, candidate in enumerate(candidates):
        print(f"Candidate {idx + 1}: '{candidate['line']}'")
        score = 0
        words = candidate['words']
        
        # Prefer names at the top
        position_score = max(0, 10 - candidate['position'])
        score += position_score
        print(f"  + Position score (10 - {candidate['position']}): {position_score}")
        
        # Prefer proper case
        proper_case = all(word[0].isupper() and word[1:].islower() for word in words if len(word) > 1)
        if proper_case:
            score += 5
            print(f"  + Proper case: 5")
        else:
            print(f"  - Not proper case: 0")
        
        # Prefer 2-3 words
        if len(words) in [2, 3]:
            score += 3
            print(f"  + Word count (2-3): 3")
        else:
            print(f"  - Word count ({len(words)}): 0")
        
        # Penalize very short names
        total_chars = sum(len(word) for word in words)
        if total_chars < 3:
            score -= 5
            print(f"  - Total chars < 3: -5")
        else:
            print(f"  + Total chars ({total_chars}): 0")
        
        # Bonus for "FirstName LastInitial"
        if len(words) == 2 and len(words[0]) >= 3 and len(words[1]) == 1:
            score += 3
            print(f"  + FirstName LastInitial pattern: 3")
        
        # Penalize very long names
        if len(' '.join(words)) > 30:
            score -= 3
            print(f"  - Name too long: -3")
        
        print(f"  TOTAL SCORE: {score}\n")
        
        if score > best_score:
            best_score = score
            best_candidate = candidate

    if best_candidate:
        print(f"{'='*80}")
        print(f"BEST CANDIDATE (score={best_score}):")
        print(f"  Line: '{best_candidate['line']}'")
        print(f"  Words: {best_candidate['words']}")
        words = best_candidate['words']
        first_name = words[0]
        last_name = ' '.join(words[1:]) if len(words) > 1 else ''
        print(f"\nWould return:")
        print(f"  First Name: {first_name}")
        print(f"  Last Name: {last_name}")
    else:
        print("NO BEST CANDIDATE - would return (None, None)")

import re
import os

# Try to import pdfminer and python-docx if available. If not, fall back to raw text read.
try:
    from pdfminer.high_level import extract_text as extract_text_from_pdf
except Exception:
    extract_text_from_pdf = None

try:
    import docx
except Exception:
    docx = None


def _extract_text(file_path):
    """Extract textual content from common resume formats.
    Supports: .pdf, .docx, plain text.
    Falls back to reading binary and decoding as utf-8 with errors ignored.
    """
    ext = os.path.splitext(file_path)[1].lower()
    text = ''
    if ext == '.pdf' and extract_text_from_pdf:
        try:
            text = extract_text_from_pdf(file_path)
        except Exception:
            text = ''
    elif ext in ('.docx',) and docx is not None:
        try:
            doc = docx.Document(file_path)
            paragraphs = [p.text for p in doc.paragraphs]
            text = '\n'.join(paragraphs)
        except Exception:
            text = ''
    else:
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read()
        except Exception:
            try:
                # last resort, binary read
                with open(file_path, 'rb') as f:
                    text = f.read().decode('utf-8', errors='ignore')
            except Exception:
                text = ''
    return text


def _extract_email(text):
    m = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    return m.group(0).strip() if m else None


def _extract_phone(text):
    # Very permissive phone regex
    m = re.search(r"(\+?\d[\d\s\-\(\)]{7,}\d)", text)
    if m:
        phone = re.sub(r"\s+", '', m.group(0))
        return phone
    return None


def _extract_name(text):
    """
    Improved name extraction with better heuristics
    """
    lines = text.splitlines()
    
    # If there's only one long line (PDF extraction issue), try to split on common patterns
    if len(lines) <= 2 and len(text) > 100:
        # Try to find name at the very beginning (first few words)
        first_part = text[:200]  # First 200 chars
        # Split on common delimiters that might separate name from rest
        for delimiter in [r'SUMMARY', r'OBJECTIVE', r'PROFILE', r'CONTACT', r'EMAIL', r'PHONE', r'ADDRESS']:
            match = re.search(f'^(.+?){delimiter}', first_part, re.IGNORECASE)
            if match:
                potential_name = match.group(1).strip()
                # Clean it up and add as a pseudo-line
                lines = [potential_name] + lines
                break
    
    # Clean and filter lines
    candidates = []
    for i, line in enumerate(lines[:10]):  # Check first 10 lines only
        line = line.strip()
        if not line:
            continue
            
        # Skip obvious non-name lines
        skip_patterns = [
            r"[\w\.-]+@[\w\.-]+\.\w+",  # email
            r"\d{3,}",  # phone numbers
            r"^(resume|cv|curriculum vitae)$",  # document headers
            r"^(summary|profile|objective|contact|experience|education|skills)$",  # section headers
            r"^(summary\.|profile\.|objective\.)$",  # section headers with punctuation
            r"^\d+",  # lines starting with numbers
            r"^(address|phone|email|mobile)",  # contact info labels
            r"^(linkedin|github|website)",  # social media
            r"^(department|position|designation|role)",  # job-related labels
            r"^staff member$",  # user type indicator (not a name!)
            r"^teaching staff$",  # user type indicator
            r"^non-teaching staff$",  # user type indicator
            r"^student$",  # user type indicator
            r"^faculty member$",  # user type indicator
            r"^employee$",  # user type indicator
        ]
        
        skip = False
        for pattern in skip_patterns:
            if re.search(pattern, line, re.IGNORECASE):
                skip = True
                break
        
        # Additional check: skip very long all-caps text (section headers)
        # Use a separate check without IGNORECASE to actually verify it's uppercase
        if not skip and len(line) >= 15:
            # Remove spaces, commas, dots and check if remaining chars are all uppercase
            letters_only = re.sub(r'[\s,\.]', '', line)
            if letters_only and letters_only.isupper():
                skip = True
        
        if skip:
            continue
            
        # Clean the line - but first handle titles
        cleaned_line = line
        
        # Remove common titles (Dr., Mr., Ms., Mrs., Prof., etc.)
        titles = [r'\bDr\.?\s+', r'\bMr\.?\s+', r'\bMs\.?\s+', r'\bMrs\.?\s+', 
                  r'\bProf\.?\s+', r'\bProfessor\s+', r'\bDr\b\s+']
        for title in titles:
            cleaned_line = re.sub(title, '', cleaned_line, flags=re.IGNORECASE)
        
        # Remove punctuation BUT keep apostrophes for names like O'Brien, Koriand'r
        cleaned = re.sub(r"[^\w\s']", '', cleaned_line)
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        
        if not cleaned:
            continue
            
        # Name should be 1-5 words (to accommodate single names like "Koriand'r")
        words = cleaned.split()
        if 1 <= len(words) <= 5:
            # All words should be alphabetic or contain apostrophe
            if all(len(word) >= 1 and re.match(r"^[a-zA-Z']+$", word) for word in words):
                # At least one word must be >= 2 chars (to avoid "S" or "K" single letter)
                # Special case: single word with apostrophe (e.g., "Koriand'r") is valid
                has_apostrophe = any("'" in word for word in words)
                if any(len(word) >= 2 for word in words) or (len(words) == 1 and has_apostrophe):
                    candidates.append({
                        'line': cleaned,
                        'words': words,
                        'position': i,
                        'original': line
                    })
    
    if not candidates:
        return None, None
    
    # Prefer candidates that appear early in the document
    # and have typical name characteristics
    best_candidate = None
    best_score = -1
    
    for candidate in candidates:
        score = 0
        words = candidate['words']
        
        # Prefer names at the top
        score += max(0, 10 - candidate['position'])
        
        # Prefer proper case (First Last vs FIRST LAST)
        if all(word[0].isupper() and word[1:].islower() for word in words):
            score += 5
        
        # Prefer 2-3 words over 4+ words
        if len(words) in [2, 3]:
            score += 3
        
        # Penalize very short names (but allow single letter initials)
        total_chars = sum(len(word) for word in words)
        if total_chars < 3:  # e.g., "A B" would be too short
            score -= 5
        
        # Bonus for names that look like "FirstName LastInitial" (e.g., "KANISHKA K")
        if len(words) == 2 and len(words[0]) >= 3 and len(words[1]) == 1:
            score += 3
            
        # Penalize very long names
        if len(' '.join(words)) > 30:
            score -= 3
            
        if score > best_score:
            best_score = score
            best_candidate = candidate
    
    if best_candidate:
        words = best_candidate['words']
        first_name = words[0]
        last_name = ' '.join(words[1:]) if len(words) > 1 else ''
        return first_name, last_name
    
    return None, None


def _extract_gender(text):
    """
    Try to extract gender from resume text.
    Returns 'M' (Male), 'F' (Female), or 'N' (Not specified) if cannot be determined.
    """
    text_lower = text.lower()
    
    # Look for explicit gender field patterns first (most reliable)
    # Added more patterns including typos like "genter", variations with/without spaces, colons, dashes
    gender_field_patterns = [
        r'gender\s*:\s*(male|female|m|f)\b',
        r'genter\s*:\s*(male|female|m|f)\b',  # Common typo
        r'sex\s*:\s*(male|female|m|f)\b',
        r'gender\s*-\s*(male|female|m|f)\b',
        r'genter\s*-\s*(male|female|m|f)\b',  # Common typo
        r'sex\s*-\s*(male|female|m|f)\b',
        r'gender\s*=\s*(male|female|m|f)\b',
        r'genter\s*=\s*(male|female|m|f)\b',  # Common typo
        r'gender\s+(male|female|m|f)\b',
        r'genter\s+(male|female|m|f)\b',  # Common typo
        r'sex\s+(male|female|m|f)\b',
        r'\bgender\s*[:=-]?\s*(male|female|m|f)\b',
        r'\bgenter\s*[:=-]?\s*(male|female|m|f)\b',  # Common typo
        r'\bsex\s*[:=-]?\s*(male|female|m|f)\b',
        # Handle cases where gender might be on separate lines or with line breaks
        r'gender\s*\n\s*(male|female|m|f)\b',
        r'genter\s*\n\s*(male|female|m|f)\b',  # Common typo
    ]
    
    for pattern in gender_field_patterns:
        match = re.search(pattern, text_lower, re.MULTILINE | re.IGNORECASE)
        if match:
            gender_value = match.group(1).lower()
            if gender_value in ['male', 'm']:
                return 'M'
            elif gender_value in ['female', 'f']:
                return 'F'
    
    # Look for name-based gender hints (common Indian names)
    name_match = re.search(r'^([A-Za-z]+)', text, re.MULTILINE)
    if name_match:
        first_name = name_match.group(1).lower()
        # Common female name endings in Indian names
        female_name_endings = ['a', 'i', 'ka', 'ika', 'ya', 'na', 'ni', 'ma', 'mi', 'sha', 'kshi', 'tha', 'thika', 'shmi']
        # Check if name ends with common female endings
        if any(first_name.endswith(ending) for ending in female_name_endings):
            # Additional check: if the name is clearly a female name pattern
            if len(first_name) > 3 and (first_name.endswith('a') or first_name.endswith('i') or first_name.endswith('ka')):
                # Confidence boost for female
                female_confidence = 1
            else:
                female_confidence = 0
        else:
            female_confidence = 0
    else:
        female_confidence = 0
    
    # Look for explicit gender mentions in text
    male_indicators = [
        r'\bmale\b', r'\bman\b', r'\bgentleman\b', r'\bboy\b',
        r'\bhe\b', r'\bhim\b', r'\bhis\b', r'\bmr\.\s', r'\bmr\s'
    ]
    
    female_indicators = [
        r'\bfemale\b', r'\bwoman\b', r'\blady\b', r'\bgirl\b',
        r'\bshe\b', r'\bher\b', r'\bhers\b', r'\bms\.\s', r'\bmrs\.\s', r'\bmiss\s'
    ]
    
    # Count indicators
    male_count = sum(1 for pattern in male_indicators if re.search(pattern, text_lower))
    female_count = sum(1 for pattern in female_indicators if re.search(pattern, text_lower))
    
    # Add name-based confidence
    female_count += female_confidence
    
    if male_count > female_count and male_count > 0:
        return 'M'
    elif female_count > male_count and female_count > 0:
        return 'F'
    
    # If no clear indicators, return 'N' (Not specified)
    return 'N'


def _extract_course(text):
    """
    Extract course/department from resume text.
    Looks for degree programs and maps them to course codes.
    Returns course code (e.g., 'CSE', 'CSBS', 'IT', 'ECE', 'EEE', 'MECH', 'CIVIL')
    """
    text_lower = text.lower()
    
    # Course mappings with multiple patterns
    course_patterns = {
        'CSBS': [
            r'computer science and business systems',
            r'computer science & business systems',
            r'cs and bs',
            r'cs & bs',
            r'csbs',
            r'computer science\s*\(business systems\)',
        ],
        'CSE': [
            r'computer science and engineering',
            r'computer science & engineering',
            r'computer engineering',
            r'computer science',
            r'cse\b',
            r'cs and engineering',
            r'cs & engineering',
            r'\bcs\b(?!.*business)',  # CS but not if followed by business
        ],
        'IT': [
            r'information technology',
            r'information tech',
            r'\bit\b',
        ],
        'ECE': [
            r'electronics and communication',
            r'electronics & communication',
            r'ece\b',
            r'electronics comm',
        ],
        'EEE': [
            r'electrical and electronics',
            r'electrical & electronics',
            r'eee\b',
        ],
        'MECH': [
            r'mechanical engineering',
            r'mechanical',
            r'mech\b',
        ],
        'CIVIL': [
            r'civil engineering',
            r'civil',
        ],
        'AIDS': [
            r'artificial intelligence and data science',
            r'ai and data science',
            r'ai & data science',
            r'aids\b',
        ],
    }
    
    # Search for course patterns
    for course_code, patterns in course_patterns.items():
        for pattern in patterns:
            if re.search(pattern, text_lower, re.IGNORECASE):
                print(f"[Course Detection] Found '{course_code}' using pattern: '{pattern}'")
                return course_code
    
    # If no course found, return None
    print("[Course Detection] No course found in resume")
    return None


def _guess_user_type(text):
    """
    Determine if resume belongs to a student or staff member.
    Returns: 2 for Staff, 3 for Student
    """
    lower = text.lower()
    
    # First, check for explicit student indicators (highest priority)
    # But exclude cases where "student" appears in staff role titles (e.g., "Student Affairs")
    strong_student_indicators = [
        r'\bundergraduate\b',
        r'\bpursuing\b.*\b(degree|bachelor|b\.tech|b\.e\.|bsc|b\.sc)\b',
        r'\bcurrently enrolled\b',
        r'\b(bachelor|b\.tech|b\.e\.|bsc|b\.sc).*\b(student|pursuing|enrolled)\b',
        r'\bintern\b.*\bstudent\b',
        r'\bclass of \d{4}\b',
    ]
    
    for pattern in strong_student_indicators:
        if re.search(pattern, lower):
            return 3  # Student
    
    # Check for standalone "student" but exclude staff roles mentioning students
    # (e.g., "Academic Advisor, Student Affairs" or "Dean of Student Affairs")
    if re.search(r'\bstudent\b', lower):
        # Exclude if it's part of a staff role description
        if not re.search(r'\b(advisor|coordinator|affairs|services|counselor|dean|head|director).*\bstudent\b|\bstudent\s+(affairs|services|counseling)\b', lower):
            return 3  # Student
    
    # Check for educational status indicators (still in education)
    education_indicators = [
        r'\bcgpa\s*[-:=]?\s*\d+\.\d+',  # CGPA indicates active student
        r'\b(sep|jan|aug|mar)\s+\d{4}\s*[-–]\s*(present|ongoing|current)',  # Sep 2023 - Present
        r'\bbachelor of\b.*\b(present|ongoing|current|pursuing)',
        r'\b(1st|2nd|3rd|4th)\s+(year|semester)\b',
    ]
    
    for pattern in education_indicators:
        if re.search(pattern, lower):
            return 3  # Student
    
    # Check for student-specific roles and positions
    # These indicate the person is currently a student, not staff
    student_role_patterns = [
        # Academic Roles
        r'\bclass\s+representative\b',
        r'\b\bcr\b\b',  # CR
        r'\bdepartment\s+topper\b',
        r'\brank\s+holder\b',
        r'\bsubject\s+mentor\b',
        r'\blab\s+assistant\s+\(student\)',
        r'\bstudent\s+lab\s+assistant\b',
        r'\btutorial\s+leader\b',
        
        # Technical & Project Roles (Student context)
        r'\bproject\s+leader\b(?!.*\bstaff\b)',  # Exclude staff project leaders
        r'\bproject\s+member\b',
        r'\bteam\s+member\b(?=.*\b(project|student|college)\b)',
        r'\bweb\s+developer\s+intern\b',
        r'\bsoftware\s+developer\s+\(student\)',
        r'\bstudent\s+developer\b',
        r'\bai/ml\s+research\s+intern\b',
        r'\bresearch\s+intern\b(?=.*\bstudent\b)',
        r'\bdatabase\s+manager\s+\(student\)',
        r'\btechnical\s+support\s+student\b',
        
        # Club / Association Roles
        r'\bclub\s+(president|vice\s+president|secretary|treasurer|member)\b',
        r'\bpresident.*\b(club|association|society)\b',
        r'\bsecretary.*\b(club|association)\b',
        r'\btreasurer.*\b(club|association)\b',
        r'\bevent\s+coordinator\b(?=.*\b(student|college|fest)\b)',
        r'\bcreative\s+head\b(?=.*\b(club|student)\b)',
        r'\bdesigner.*\b(club|student)\b',
        r'\btechnical\s+head.*\b(club|association)\b',
        r'\bpublic\s+relations\s+officer.*\b(club|student)\b',
        r'\bpro\b.*\b(club|association)\b',
        
        # Internship Roles (Student context)
        r'\bintern\b(?!ship\s+(coordinator|officer))',  # Intern but not Internship Coordinator
        r'\btrainee\b',
        r'\bsummer\s+intern\b',
        r'\bwinter\s+intern\b',
        
        # Cultural & Sports Roles
        r'\bcultural\s+coordinator\b(?=.*\bstudent\b)',
        r'\bsports\s+representative\b',
        r'\bsports\s+captain\b',
        r'\bteam\s+captain\b(?=.*\b(sports|college)\b)',
        r'\bmaster\s+of\s+ceremony\b',
        r'\bmc\b(?=.*\b(event|fest|college)\b)',
        r'\bvolunteer\b(?=.*\b(event|fest|symposium)\b)',
        r'\bevent\s+volunteer\b',
        r'\borganizer\b(?=.*\b(symposium|fest|student)\b)',
        
        # Student Council & Leadership
        r'\bstudent\s+council\s+member\b',
        r'\bdepartment\s+representative\b(?=.*\bstudent\b)',
        r'\bcollege\s+ambassador\b',
        r'\bplacement\s+cell\s+member\b(?=.*\bstudent\b)',
        r'\bplacement\s+representative\b',
        r'\bwomen\s+empowerment\s+cell\s+member\b',
        r'\binnovation.*\bcell\s+member\b',
        r'\bentrepreneurship\s+cell\s+member\b',
        r'\biic\s+member\b',
        r'\bindustry\s+connect\s+coordinator\b(?=.*\bstudent\b)',
    ]
    
    for pattern in student_role_patterns:
        if re.search(pattern, lower):
            return 3  # Student
    
    # Now check for staff indicators - these are strong indicators
    staff_job_patterns = [
        # Academic / Teaching Roles
        r'\bassistant\s+professor\b',
        r'\bassociate\s+professor\b',
        r'\bprofessor\b',
        r'\bhead\s+of\s+department\b',
        r'\bhod\b',
        r'\bsenior\s+lecturer\b',
        r'\blecturer\b',
        r'\bteaching\s+assistant\b',
        r'\bresearch\s+supervisor\b',
        r'\bacademic\s+coordinator\b',
        r'\bvisiting\s+faculty\b',
        r'\badjunct\s+(professor|faculty)\b',
        r'\binstructor\b',
        r'\bteacher\b',
        r'\bfaculty\s+member\b',
        
        # Research & Development Roles
        r'\bresearch\s+associate\b',
        r'\bresearch\s+fellow\b',
        r'\bproject\s+coordinator\b',
        r'\blab\s+in-charge\b',
        r'\blab\s+in\s+charge\b',
        r'\binnovation\s+and\s+research\s+cell\b',
        r'\br&d\s+coordinator\b',
        r'\br\s+&\s+d\s+coordinator\b',
        
        # Technical / Department Support Roles
        r'\bsystem\s+administrator\b',
        r'\blab\s+assistant\b',
        r'\btechnical\s+assistant\b',
        r'\bprogrammer\b(?!.*\b(intern|internship|trainee)\b)',
        r'\bdeveloper\b(?!.*\b(intern|internship|trainee)\b)',
        r'\bnetwork\s+engineer\b',
        r'\bit\s+support\s+staff\b',
        
        # Administrative & Academic Support Roles
        r'\bacademic\s+advisor\b',
        r'\bexamination\s+cell\s+coordinator\b',
        r'\bdepartment\s+coordinator\b',
        r'\bnaac\s+.*\s*coordinator\b',
        r'\bnba\s+.*\s*coordinator\b',
        r'\bplacement\s+officer\b',
        r'\btimetable\s+coordinator\b',
        r'\battendance\s+in-charge\b',
        r'\battendance\s+in\s+charge\b',
        r'\binternship\s+coordinator\b',
        r'\bproject\s+coordinator\b',
        
        # Leadership & Institutional Roles
        r'\bprincipal\b',
        r'\bvice\s+principal\b',
        r'\bdean\b',
        r'\bcontroller\s+of\s+examinations\b',
        r'\biqac\s+coordinator\b',
        r'\btraining\s+and\s+placement\s+head\b',
        r'\bplacement\s+head\b',
        
        # General Staff Indicators
        r'\bstaff\s+member\b',
        r'\bteaching\s+staff\b',
        r'\bnon-teaching\s+staff\b',
        r'\b(manager|supervisor|coordinator|director|head|advisor)\b',
        
        # Experience indicators
        r'\b\d+\s*years?\s*(of)?\s*experience\b',
        r'\b(experience|worked|working)\b.*\b\(\d{4}\s*[-–]\s*(present|\d{4})\)',  # e.g., (2016–Present)
        r'\bworking as\b.*\b(professor|lecturer|teacher|coordinator|manager|engineer|developer|staff)\b',
    ]
    
    for pattern in staff_job_patterns:
        if re.search(pattern, lower):
            # Double-check it's not a student intern/trainee (but allow staff roles like "Internship Coordinator")
            # Only exclude if it's "intern" or "trainee" not followed by "coordinator" or "in-charge"
            if re.search(r'\b(intern|internship|trainee)\b', lower):
                # Allow staff roles that contain these words
                if re.search(r'\b(internship|placement)\s+(coordinator|in-charge|officer|head)\b', lower):
                    return 2  # Staff (e.g., "Internship Coordinator")
                # Exclude actual interns/trainees
                continue
            return 2  # Staff
    
    # Additional student keywords (lower priority)
    student_keywords = ["bachelor", "bsc", "msc", "b.tech", "b.e.", "m.tech", "undergraduate", "graduate student"]
    student_count = sum(1 for kw in student_keywords if kw in lower)
    
    # If multiple student keywords found, likely a student
    if student_count >= 2:
        return 3
    
    return 3  # Default to student (safer assumption for college ERP)


def parse_resume(file_path):
    """Parse resume at `file_path` and return a dict with fields:
    first_name, last_name, email, phone, user_type, gender, course, address (best-effort)
    """
    text = _extract_text(file_path) or ''
    email = _extract_email(text)
    phone = _extract_phone(text)
    first_name, last_name = _extract_name(text)
    user_type = _guess_user_type(text)
    gender = _extract_gender(text)
    course = _extract_course(text)
    # address extraction is out-of-scope for robust parsing; leave blank
    address = None
    return {
        'first_name': first_name,
        'last_name': last_name,
        'email': email,
        'phone': phone,
        'user_type': user_type,
        'gender': gender,  # Can be 'M', 'F', or None
        'course': course,  # Course code like 'CSE', 'CSBS', 'IT', etc.
        'address': address,
        'raw_text': text[:2000],  # Keep first 2000 chars for debugging
        'debug_first_lines': text.splitlines()[:10] if text else []  # First 10 lines for debugging
    }


def debug_resume_parsing(file_path):
    """Debug function to see what the parser extracts step by step"""
    print(f"Parsing: {file_path}")
    print("=" * 50)
    
    text = _extract_text(file_path)
    print("Raw text (first 500 chars):")
    print(text[:500] if text else "No text extracted")
    print("=" * 50)
    
    print("First 10 lines:")
    lines = text.splitlines()[:10] if text else []
    for i, line in enumerate(lines):
        print(f"{i+1:2d}: '{line.strip()}'")
    print("=" * 50)
    
    email = _extract_email(text)
    print(f"Email: {email}")
    
    phone = _extract_phone(text)
    print(f"Phone: {phone}")
    
    first_name, last_name = _extract_name(text)
    print(f"Final result - Name: '{first_name}' '{last_name}'")
    
    gender = _extract_gender(text)
    print(f"Gender: {gender} ({'Male' if gender == 'M' else 'Female' if gender == 'F' else 'Not determined'})")
    
    user_type = _guess_user_type(text)
    print(f"User type: {user_type} ({'Admin' if user_type == 1 else 'Staff' if user_type == 2 else 'Student'})")
    
    return {
        'first_name': first_name,
        'last_name': last_name,
        'email': email,
        'phone': phone,
        'user_type': user_type,
        'gender': gender,
    }


def _extract_name_debug(text):
    """Debug version of name extraction"""
    lines = text.splitlines()
    
    # Clean and filter lines
    candidates = []
    print("Analyzing lines for name candidates:")
    
    for i, line in enumerate(lines[:10]):  # Check first 10 lines only
        line = line.strip()
        if not line:
            continue
            
        print(f"  Line {i+1}: '{line}' ", end="")
            
        # Skip obvious non-name lines
        skip_patterns = [
            r"[\w\.-]+@[\w\.-]+\.\w+",  # email
            r"\d{3,}",  # phone numbers
            r"^(resume|cv|curriculum vitae)$",  # document headers
            r"^(summary|profile|objective|contact|experience|education|skills)$",  # section headers
            r"^(summary\.|profile\.|objective\.)$",  # section headers with punctuation
            r"^\d+",  # lines starting with numbers
            r"^(address|phone|email|mobile)",  # contact info labels
            r"^(linkedin|github|website)",  # social media
        ]
        
        skip = False
        skip_reason = ""
        for pattern in skip_patterns:
            if re.search(pattern, line, re.IGNORECASE):
                skip = True
                skip_reason = f"matches pattern: {pattern}"
                break
        
        # Additional check: skip very long all-caps text (section headers)
        # Use a separate check without IGNORECASE to actually verify it's uppercase
        if not skip and len(line) >= 15:
            # Remove spaces, commas, dots and check if remaining chars are all uppercase
            letters_only = re.sub(r'[\s,\.]', '', line)
            if letters_only and letters_only.isupper():
                skip = True
                skip_reason = "all uppercase header"
        
        if skip:
            print(f"→ SKIP ({skip_reason})")
            continue
            
        # Clean the line
        cleaned = re.sub(r'[^\w\s]', '', line)  # Remove punctuation
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()  # Normalize spaces
        
        if not cleaned:
            print("→ SKIP (empty after cleaning)")
            continue
            
        # Name should be 2-4 words, each word 1+ characters (allow single letter last names)
        words = cleaned.split()
        if 2 <= len(words) <= 4:
            # First word must be at least 2 chars, other words can be 1+ chars (for initials)
            if len(words[0]) >= 2 and all(len(word) >= 1 and word.isalpha() for word in words):
                candidates.append({
                    'line': cleaned,
                    'words': words,
                    'position': i,
                    'original': line
                })
                print(f"→ CANDIDATE: '{cleaned}' (words: {words})")
            else:
                print(f"→ SKIP (word validation failed: {words})")
        else:
            print(f"→ SKIP (wrong word count: {len(words)})")
    
    if not candidates:
        print("No candidates found!")
        return None, None
    
    # Prefer candidates that appear early in the document
    # and have typical name characteristics
    best_candidate = None
    best_score = -1
    
    print("\nScoring candidates:")
    for candidate in candidates:
        score = 0
        words = candidate['words']
        
        # Prefer names at the top
        position_score = max(0, 10 - candidate['position'])
        score += position_score
        
        # Prefer proper case (First Last vs FIRST LAST)
        case_score = 0
        if all(word[0].isupper() and word[1:].islower() for word in words):
            case_score = 5
            score += case_score
        
        # Prefer 2-3 words over 4+ words
        word_count_score = 0
        if len(words) in [2, 3]:
            word_count_score = 3
            score += word_count_score
        
        # Penalize very short names (but allow single letter initials)
        total_chars = sum(len(word) for word in words)
        short_penalty = 0
        if total_chars < 3:  # e.g., "A B" would be too short
            short_penalty = -5
            score += short_penalty
        
        # Bonus for names that look like "FirstName LastInitial" (e.g., "KANISHKA K")
        initial_bonus = 0
        if len(words) == 2 and len(words[0]) >= 3 and len(words[1]) == 1:
            initial_bonus = 3
            score += initial_bonus
            
        # Penalize very long names
        long_penalty = 0
        if len(' '.join(words)) > 30:
            long_penalty = -3
            score += long_penalty
        
        print(f"  '{candidate['line']}' → Score: {score}")
        print(f"    Position: +{position_score}, Case: +{case_score}, WordCount: +{word_count_score}")
        print(f"    ShortPenalty: {short_penalty}, InitialBonus: +{initial_bonus}, LongPenalty: {long_penalty}")
            
        if score > best_score:
            best_score = score
            best_candidate = candidate
    
    if best_candidate:
        words = best_candidate['words']
        first_name = words[0]
        last_name = ' '.join(words[1:]) if len(words) > 1 else ''
        print(f"\nBest candidate: '{best_candidate['line']}' (score: {best_score})")
        return first_name, last_name
    
    return None, None

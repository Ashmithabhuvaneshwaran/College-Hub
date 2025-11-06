import sys
import os

# Add the current directory to path so we can import resume_parser
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main_app.resume_parser import debug_resume_parsing

# Test just the Kanishka resume
resume_file = "Resume1.docx"
file_path = os.path.join("media/resumes", resume_file)

if os.path.exists(file_path):
    print(f"TESTING: {resume_file}")
    try:
        result = debug_resume_parsing(file_path)
    except Exception as e:
        print(f"Error parsing {resume_file}: {e}")
else:
    print(f"File not found: {file_path}")
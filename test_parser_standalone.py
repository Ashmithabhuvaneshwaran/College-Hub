import sys
import os

# Add the current directory to path so we can import resume_parser
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main_app.resume_parser import debug_resume_parsing

# Test the parser on uploaded resumes
resume_dir = "media/resumes"
resumes = [
    "Text-to-PDF-qv2_yPJ1B4T.pdf",  # This is likely the kanishka resume
    "ASHMITHA_BHUVANESHWARAN_resume.docx",
    "Resume1.docx"
]

for resume_file in resumes:
    file_path = os.path.join(resume_dir, resume_file)
    if os.path.exists(file_path):
        print(f"\n{'='*60}")
        print(f"TESTING: {resume_file}")
        print(f"{'='*60}")
        try:
            result = debug_resume_parsing(file_path)
        except Exception as e:
            print(f"Error parsing {resume_file}: {e}")
    else:
        print(f"File not found: {file_path}")
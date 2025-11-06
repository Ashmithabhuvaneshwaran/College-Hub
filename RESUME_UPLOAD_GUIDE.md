# Resume Upload Feature - User Guide

## Overview
The Resume Upload feature uses AI to automatically parse uploaded resumes and create user accounts in the College ERP system.

## How It Works

### 1. Upload a Resume
- Navigate to **"Upload Resume"** in the admin sidebar
- Select a resume file (PDF, DOCX, DOC, or TXT format)
- Click **"Upload Resume"**

### 2. Automatic Processing
The system will automatically:
- Extract email address (required)
- Extract name (first name and last name)
- Extract phone number (if available)
- Detect user type (Student or Staff) based on keywords
- Generate a random 12-character password
- Create a CustomUser account
- Create associated Student or Staff profile

### 3. View Created User Credentials

After upload, go to **"Manage Resumes"** to see all uploads:

#### Status Indicators:
- 🟢 **Green "Success"** - User created successfully
- 🔴 **Red "Failed"** - Error occurred (shows error message)
- 🟡 **Yellow "Processing..."** - Still being processed

#### View User Credentials:
1. Click the **green user icon** (👤✓) button next to successful uploads
2. A modal will pop up showing:
   - **User ID**: The database ID
   - **Email (Username)**: Use this to login
   - **Generated Password**: Temporary password (copy and share securely)
   - **Full Name**: Extracted from resume
   - **User Type**: Student, Staff, or Admin
   - **Gender**: Default or extracted
   - **Created At**: Timestamp

3. Use the **"Copy"** buttons to copy email and password to clipboard

## Important Notes

### Password Security
⚠️ **The generated password is stored in plain text temporarily for admin access.**
- Share the password securely with the user (email, SMS, or in-person)
- Advise users to change their password after first login
- For production, consider implementing:
  - Automatic password reset email
  - One-time login links
  - Password encryption in database

### Login Instructions for New Users
```
URL: http://your-domain.com/
Username: [email from resume]
Password: [generated 12-char password]
```

### Required Resume Information
- ✅ **Email address** (REQUIRED - upload will fail without it)
- First name and last name (optional, but recommended)
- Phone number (optional)
- Keywords for role detection (optional):
  - **Staff**: professor, lecturer, instructor, teacher, manager, engineer, developer
  - **Student**: student, bachelor, bsc, msc, graduate, class of

### Common Issues

**"No email address found in resume"**
- Ensure the resume contains a visible email address
- For scanned PDFs, use OCR or convert to text first

**"User with email already exists"**
- A user with this email is already registered
- Check existing users in CustomUser admin panel

**"Table 'main_app_resumeupload' doesn't exist"**
- Run migrations: `python manage.py migrate`

## Files Uploaded
- Resumes are stored in: `media/resumes/`
- Can be downloaded from the "Manage Resumes" page

## URLs
- **Upload Resume**: `/admin/upload-resume/`
- **Manage Resumes**: `/admin/manage-resume-uploads/`
- **Django Admin**: `/admin/main_app/resumeupload/`

## Technical Details

### Dependencies
- `pdfminer.six` - PDF text extraction
- `python-docx` - DOCX file parsing

### Models
- `ResumeUpload` - Stores uploaded files and processing status
- `CustomUser` - User accounts created from resumes
- `Student` / `Staff` - Profiles auto-created via signals

### Parser Logic
- Extracts email using regex: `[\w\.-]+@[\w\.-]+\.\w+`
- Extracts phone using regex: `\+?\d[\d\s\-\(\)]{7,}\d`
- Name extraction: First non-empty line with 2+ words
- User type detection: Keyword matching (default: Student)

## Improvements for Production

1. **Email Integration**
   - Send welcome email with password reset link
   - Use Django's password reset flow

2. **Enhanced Parsing**
   - Use spaCy NER for better name/address extraction
   - Add OCR support for scanned PDFs (Tesseract)
   - Extract education, skills, experience

3. **Security**
   - Encrypt stored passwords
   - Implement two-factor authentication
   - Add admin approval workflow

4. **User Experience**
   - Preview parsed data before user creation
   - Bulk upload support
   - Email templates customization
   - Dashboard with statistics

## Support
For issues or questions, contact your system administrator.

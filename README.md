# 🎓 College ERP - Enterprise Resource Planning System

<div align="center">

![Django](https://img.shields.io/badge/Django-3.1.1-green.svg)
![Python](https://img.shields.io/badge/Python-3.13.7-blue.svg)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**A comprehensive College Management System built with Django Framework**

[Features](#features) • [Installation](#installation) • [Usage](#usage) • [Documentation](#documentation) • [Contributing](#contributing)

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Installation Guide](#installation-guide)
- [Configuration](#configuration)
- [Usage](#usage)
- [Admin Credentials](#admin-credentials)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)
- [Support](#support)

---

## 🌟 Overview

**College ERP** is a comprehensive Enterprise Resource Planning system designed specifically for educational institutions. It streamlines administrative tasks, attendance management, academic records, timetable scheduling, and communication between students, staff, and administration.

### 🎯 Project Goals

- Automate college administrative tasks
- Centralize student and staff information
- Enable real-time attendance tracking
- Facilitate seamless communication
- Generate comprehensive reports and analytics
- Support resume-based automated user creation

---

## 📸 Screenshots

### Login Page
User authentication with email and password, reCAPTCHA integration, and password reset functionality.

![Login Page](screenshots/login-page.png)

---

### Admin Dashboard
Overview dashboard with key statistics, AI-Powered Student Regularity Analysis, and At-Risk Students monitoring.

![Admin Dashboard](screenshots/admin-dashboard.png)

---

### Course Management
Add, edit, and delete courses with a structured table view.

![Course Management](screenshots/course-management.png)

---

### Subject Management
Assign subjects to staff members, link subjects to courses, and manage associations.

![Subject Management](screenshots/subject-management.png)

---

### Staff Management
View and manage staff members with profiles, photos, and detailed information.

![Staff Management](screenshots/staff-management.png)

---

### Upload Resume (AI Resume Parser)
Upload resume files for automated user creation with intelligent name, course, and gender extraction.

![Upload Resume](screenshots/upload-resume.png)

---

### Manage Resume Uploads
Track resume processing status, view parsing results, and handle any extraction errors.

![Manage Resume Uploads](screenshots/manage-resume-uploads.png)

---

### Attendance & Analytics
Student attendance tracking charts, leave overview with visual representation, and real-time attendance marking.

![Attendance & Analytics](screenshots/attendance-analytics.png)

---

### AI Chatbot Assistant
Intelligent chatbot for leave applications, announcements, and student support.

![AI Chatbot Assistant](screenshots/ai-chatbot-assistant.png)

---

### Apply for Leave
Students and staff can apply for leave with automated chatbot assistance.

![Apply for Leave](screenshots/apply-for-leave.png)

---

### User Profile
Edit personal information, update password securely, and upload profile pictures.

![User Profile](screenshots/user-profile.png)

---

## ✨ Key Features

### 🎓 Core Modules

#### 1. **User Management**
- Three-tier user system (Admin/HOD, Staff, Students)
- Role-based access control (RBAC)
- Profile management with photo upload
- Email-based authentication
- Password reset via email
- Secure password encryption

#### 2. **Resume Parser & Auto-User Creation** 🆕
- **Automated user creation from resumes** (PDF, DOCX, TXT)
- **Intelligent name extraction** (handles titles, initials, single words, apostrophes)
- **Course/Department detection** (extracts degree program automatically)
- **Gender detection** (from explicit fields and name patterns)
- **User type classification** (84 role patterns: 43 staff + 41 student)
- **Email domain fallback** (@ksrct.ac.in → Staff, @gmail.com → Student)
- **Automatic profile creation** with extracted data

#### 3. **Academic Management**
- **Course Management** (Add, Edit, Delete courses)
- **Subject Management** (Assign subjects to staff and courses)
- **Session Management** (Academic year tracking)
- **Timetable System** (Weekly schedule with color-coded periods)
- **Result Management** (Test and exam scores)
- **Class scheduling** (7 periods × 6 days with lab/break/activity support)

#### 4. **Attendance System**
- **Real-time attendance marking** by staff
- **Subject-wise attendance tracking**
- **Date-based attendance reports**
- **Update/Edit attendance records**
- **Attendance analytics and charts**
- **Student attendance history**

#### 5. **Leave Management**
- **Leave application submission** (Students & Staff)
- **Leave approval workflow** (HOD review)
- **Leave status tracking** (Pending/Approved/Rejected)
- **Leave history for all users**
- **Email notifications** for leave decisions

#### 6. **Communication System**
- **Feedback mechanism** (Students/Staff to HOD)
- **Reply functionality** for feedback
- **Notification system** (Leave status, feedback replies)
- **In-app messaging**

#### 7. **Reports & Analytics**
- **Dashboard with charts** (Performance, attendance, leave statistics)
- **Student performance reports**
- **Staff workload analysis**
- **Attendance percentage calculations**
- **Visual data representation** (Charts.js integration)

#### 8. **Library Management** 🆕
- **Book inventory management**
- **Book issue/return system**
- **Fine calculation** (₹5/day after 14 days)
- **Student borrowing history**

---

## 👥 User Roles & Permissions

### 🔴 Admin/HOD (Head of Department)

**Dashboard:**
- Overall summary charts (students, staff, courses, attendance, leave)
- Real-time statistics and analytics
- Department-wide overview

**User Management:**
- ✅ Add, Edit, Delete Staff members
- ✅ Add, Edit, Delete Students
- ✅ Upload resumes for auto-user creation
- ✅ Assign staff to departments
- ✅ Assign students to courses/sessions
- ✅ Manage user profiles and photos

**Academic Management:**
- ✅ Create and manage Courses (CSE, CSBS, IT, ECE, etc.)
- ✅ Create and manage Subjects
- ✅ Assign subjects to staff and courses
- ✅ Create and manage Academic Sessions
- ✅ View and manage Timetables

**Attendance:**
- ✅ View all student attendance records
- ✅ View subject-wise attendance reports
- ✅ Generate attendance analytics

**Leave Management:**
- ✅ Review student leave applications
- ✅ Review staff leave applications
- ✅ Approve/Reject leave requests
- ✅ View leave history

**Communication:**
- ✅ View student feedback
- ✅ View staff feedback
- ✅ Reply to feedback submissions
- ✅ Send notifications

---

### 🔵 Staff/Teachers

**Dashboard:**
- Personal statistics (subjects, students, attendance, leave)
- Subject-wise performance charts
- Leave balance and status

**Teaching:**
- ✅ View assigned subjects (distributed workload)
- ✅ View students enrolled in subjects
- ✅ Access course materials

**Attendance Management:**
- ✅ Take attendance for assigned subjects
- ✅ Update/Edit attendance records
- ✅ View attendance history
- ✅ Filter by date and session

**Result Management:**
- ✅ Add student test scores
- ✅ Add student exam scores
- ✅ Update result records
- ✅ View student performance

**Leave System:**
- ✅ Apply for leave with reason
- ✅ View leave application status
- ✅ View leave history

**Communication:**
- ✅ Send feedback to HOD
- ✅ View feedback replies
- ✅ Receive notifications

**Library Access:**
- ✅ Add new books to library
- ✅ Issue books to students
- ✅ View issued books and due dates

---

### 🟢 Students

**Dashboard:**
- Personal statistics (attendance percentage, results, leave status)
- Subject-wise attendance charts
- Performance graphs

**Academic:**
- ✅ View enrolled courses
- ✅ View subjects and syllabus
- ✅ View class timetable
- ✅ View academic calendar

**Attendance:**
- ✅ View personal attendance records
- ✅ Subject-wise attendance percentage
- ✅ Date-wise attendance history
- ✅ Download attendance reports

**Results:**
- ✅ View test scores
- ✅ View exam scores
- ✅ Subject-wise performance
- ✅ Download result reports

**Leave System:**
- ✅ Apply for leave with dates and reason
- ✅ View leave application status
- ✅ View leave history
- ✅ Receive leave approval/rejection notifications

**Communication:**
- ✅ Send feedback to HOD
- ✅ View feedback replies
- ✅ Receive notifications
- ✅ View announcements

**Library:**
- ✅ View issued books
- ✅ Check due dates and fines
- ✅ View borrowing history

---


## 🛠️ Technology Stack

### Backend
- **Framework:** Django 3.1.1
- **Language:** Python 3.13.7
- **Database:** MySQL / SQLite
- **Authentication:** Django Auth System
- **File Processing:** pdfminer, python-docx

### Frontend
- **Template Engine:** Django Templates
- **CSS Framework:** Bootstrap 4
- **JavaScript:** jQuery, Chart.js
- **Icons:** Font Awesome

### Additional Libraries
- **Resume Parsing:** pdfminer.six, python-docx
- **Date Handling:** python-dateutil
- **Image Processing:** Pillow
- **Email:** Django Email Backend

---

## �️ System Architecture

```
College-ERP/
│
├── college_management_system/      # Project settings
│   ├── settings.py                 # Configuration
│   ├── urls.py                     # URL routing
│   ├── wsgi.py                     # WSGI config
│   └── asgi.py                     # ASGI config
│
├── main_app/                       # Core application
│   ├── models.py                   # Database models
│   ├── views.py                    # View controllers
│   ├── hod_views.py                # Admin/HOD views
│   ├── staff_views.py              # Staff views
│   ├── student_views.py            # Student views
│   ├── forms.py                    # Django forms
│   ├── resume_parser.py            # Resume parsing logic
│   ├── middleware.py               # Custom middleware
│   ├── urls.py                     # App URL routing
│   │
│   ├── templates/                  # HTML templates
│   │   ├── hod_template/           # Admin templates
│   │   ├── staff_template/         # Staff templates
│   │   ├── student_template/       # Student templates
│   │   └── main_app/               # Common templates
│   │
│   ├── static/                     # Static files
│   │   ├── css/                    # Stylesheets
│   │   ├── js/                     # JavaScript
│   │   └── plugins/                # Bootstrap, jQuery, etc.
│   │
│   └── migrations/                 # Database migrations
│
├── media/                          # Uploaded files
│   └── resumes/                    # Resume uploads
│
├── manage.py                       # Django management
├── requirements.txt                # Python dependencies
├── db.sqlite3                      # SQLite database
└── README.md                       # Documentation
```

---

## 📦 Installation Guide

### Pre-Requisites:
1. Install Git Version Control
[ https://git-scm.com/ ]

2. Install Python Latest Version
[ https://www.python.org/downloads/ ]

3. Install Pip (Package Manager)
[ https://pip.pypa.io/en/stable/installing/ ]

*Alternative to Pip is Homebrew*

### Installation
**1. Create a Folder where you want to save the project**

**2. Create a Virtual Environment and Activate**

If you have conda installed in your system
```
$  conda env create -f college-erp.yml
```

Activate created conda environment
```
$  conda activate Django-env
```

Else Install Virtual Environment First
```
$  pip install virtualenv
```

Create Virtual Environment

For Windows
```
$  python -m venv venv
```
For Mac
```
$  python3 -m venv venv
```
For Linux
```
$  virtualenv .
```

Activate Virtual Environment

For Windows
```
$  source venv/scripts/activate
```

For Mac
```
$  source venv/bin/activate
```

For Linux
```
$  source bin/activate
```

**3. Clone this project**
```
$  git clone https://github.com/Ansarimajid/College-ERP.git
```

Then, Enter the project
```
$  cd College-ERP
```

**4. Install Requirements from 'requirements.txt'**
```python
$  pip3 install -r requirements.txt
```

**5. Add the hosts**

- Got to settings.py file 
- Then, On allowed hosts, Use **[]** as your host. 
```python
ALLOWED_HOSTS = []
```
*Do not use the fault allowed settings in this repo. It has security risk!*


**6. Now Run Server**

Command for PC:
```python
$ python manage.py runserver
```

Command for Mac:
```python
$ python3 manage.py runserver
```

Command for Linux:
```python
$ python3 manage.py runserver
```

**7. Run Migrations**

```bash
# Create database tables
$ python manage.py makemigrations
$ python manage.py migrate
```

**8. Create Superuser (Admin/HOD)**

Command for PC:
```bash
$ python manage.py createsuperuser
```

Command for Mac:
```bash
$ python3 manage.py createsuperuser
```

Command for Linux:
```bash
$ python3 manage.py createsuperuser
```

Enter:
- Email address
- First name
- Last name
- Password (minimum 8 characters)

**9. Load Initial Data (Optional)**

```bash
# Create default session
$ python manage.py shell
>>> from main_app.models import Session, Course
>>> from datetime import date
>>> Session.objects.create(start_year=date(2025, 6, 1), end_year=date(2026, 5, 31))
>>> Course.objects.create(name="CSBS")
>>> Course.objects.create(name="CSE")
>>> Course.objects.create(name="IT")
>>> exit()
```

Or use the management scripts:
```bash
$ python manage_sessions.py        # Create/manage sessions
$ python verify_csbs_department.py # Verify department setup
```

---

## ⚙️ Configuration

### Database Configuration

**For MySQL:**
Edit `college_management_system/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_erp_db',
        'USER': 'your_mysql_user',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

**For SQLite (Default):**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### Email Configuration

For password reset functionality, configure email in `settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### Media Files

Ensure media directory exists for file uploads:

```bash
$ mkdir -p media/resumes
```

---

## 🚀 Usage

### Starting the Development Server

```bash
$ python manage.py runserver
```

Access the application at: `http://127.0.0.1:8000/`

### Admin Panel

Access Django admin at: `http://127.0.0.1:8000/admin/`

Login with superuser credentials created earlier.

---

## 🔐 Admin Credentials

### Creating Additional Users

#### Via Admin Panel:
1. Login to admin panel
2. Navigate to "Custom Users"
3. Click "Add Custom User"
4. Fill in required fields
5. Save

#### Via Resume Upload (Automated):
1. Login as Admin/HOD
2. Navigate to "Upload Resume"
3. Upload PDF/DOCX/TXT resume
4. System automatically:
   - Extracts name, email, phone, gender
   - Detects user type (Staff/Student)
   - Extracts course/department
   - Creates user account
   - Assigns to appropriate role

### Default Test Credentials

After creating users, you can test with:

**Student Login:**
- Email: `student@example.com`
- Password: (set during creation)

**Staff Login:**
- Email: `staff@example.com`
- Password: (set during creation)

**Admin/HOD Login:**
- Email: (superuser email)
- Password: (superuser password)

---



## 📚 API Documentation

### Resume Parser API

The resume parser extracts information from uploaded resumes:

**Supported Formats:**
- PDF (.pdf)
- Microsoft Word (.docx)
- Plain Text (.txt)

**Extracted Fields:**
```python
{
    'first_name': 'John',
    'last_name': 'Doe',
    'email': 'john.doe@email.com',
    'phone': '+91-9876543210',
    'gender': 'M',  # M/F/N
    'user_type': 3,  # 1=HOD, 2=Staff, 3=Student
    'course': 'CSBS',  # Auto-detected from degree
}
```

**Supported Courses:**
- CSBS - Computer Science and Business Systems
- CSE - Computer Science and Engineering
- IT - Information Technology
- ECE - Electronics and Communication
- EEE - Electrical and Electronics
- MECH - Mechanical Engineering
- CIVIL - Civil Engineering
- AIDS - Artificial Intelligence and Data Science

**User Type Detection:**
- 43 Staff role patterns (Professor, Lecturer, Teacher, etc.)
- 41 Student role patterns (Undergraduate, Graduate, etc.)
- Email domain fallback (@college.edu → Staff, @gmail.com → Student)

---

## 🧪 Testing

### Run Tests

```bash
# Run all tests
$ python manage.py test

# Run specific app tests
$ python manage.py test main_app

# Run with verbosity
$ python manage.py test --verbosity=2
```

### Manual Testing Scripts

Test resume parser:
```bash
$ python test_parser.py
$ python test_kanishka.py
$ python test_parser_standalone.py
```

Test course extraction:
```bash
$ python test_course_extraction.py
```

Verify system setup:
```bash
$ python verify_session.py
$ python verify_csbs_department.py
$ python verify_staff_assignments.py
```

---

## 🌐 Deployment

### Production Checklist

1. **Update Settings:**
```python
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com', 'www.your-domain.com']
SECRET_KEY = 'your-secure-secret-key'
```

2. **Collect Static Files:**
```bash
$ python manage.py collectstatic
```

3. **Run Security Check:**
```bash
$ python manage.py check --deploy
```

4. **Setup HTTPS:**
   - Obtain SSL certificate
   - Configure web server (Nginx/Apache)
   - Update SECURE_SSL_REDIRECT = True

5. **Database Backup:**
```bash
$ python manage.py dumpdata > backup.json
```

### Deployment Options

**1. PythonAnywhere:**
- Upload project files
- Setup virtual environment
- Configure WSGI
- Set static files path

**2. Heroku:**
```bash
$ heroku create college-erp-app
$ git push heroku main
$ heroku run python manage.py migrate
```

**3. AWS/DigitalOcean:**
- Setup Ubuntu server
- Install Nginx + Gunicorn
- Configure domain and SSL
- Setup supervisor for process management

---

## 📖 Documentation

### Key Modules Documentation

#### 1. **Resume Parser** (`resume_parser.py`)
- `parse_resume(file_path)` - Main parsing function
- `_extract_name(text)` - Name extraction with title/initial support
- `_extract_email(text)` - Email extraction
- `_extract_gender(text)` - Gender detection
- `_extract_course(text)` - Course/department extraction
- `_guess_user_type(text)` - User type classification

#### 2. **Models** (`models.py`)
- `CustomUser` - Extended user model with user_type
- `Student` - Student profile with course and session
- `Staff` - Staff profile with course assignment
- `Course` - Department/course management
- `Subject` - Subject with staff and course linking
- `Session` - Academic year management
- `Attendance` - Attendance tracking
- `Timetable` - Weekly schedule management
- `ResumeUpload` - Resume processing records

#### 3. **Views**
- `hod_views.py` - Admin/HOD functionality
- `staff_views.py` - Staff/teacher functionality
- `student_views.py` - Student functionality
- `views.py` - Common views (login, logout, etc.)

#### 4. **Management Scripts**
- `manage_sessions.py` - Session creation and cleanup
- `fix_course_connection.py` - Course alignment fixes
- `reassign_staff.py` - Staff workload distribution
- `create_csbs_timetable.py` - Timetable population

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

### 1. Fork the Repository
```bash
$ git clone https://github.com/yourusername/College-ERP.git
$ cd College-ERP
```

### 2. Create a Branch
```bash
$ git checkout -b feature/your-feature-name
```

### 3. Make Changes
- Write clean, documented code
- Follow PEP 8 style guide
- Add tests for new features
- Update documentation

### 4. Commit Changes
```bash
$ git add .
$ git commit -m "Add: your feature description"
```

### 5. Push to GitHub
```bash
$ git push origin feature/your-feature-name
```

### 6. Create Pull Request
- Describe your changes
- Reference any related issues
- Wait for review

### Code Style Guidelines
- Use meaningful variable names
- Add docstrings to functions
- Comment complex logic
- Keep functions focused and small
- Follow Django best practices

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🆘 Support

### Getting Help

**Documentation:**
- Check this README
- Review inline code comments
- Read markdown documentation files

**Common Issues:**
- See `ISSUE_RESOLUTION.md` for resolved issues
- Check `STAFF_NOREVERSMATCH_FIX.md` for URL fixes
- Review `GENDER_ETHICS_FIX.md` for gender handling

**Contact:**
- Create an issue on GitHub
- Email: support@collegeerp.com (if applicable)

### Known Issues

1. **Django 3.1.1 + Python 3.13.7:**
   - `cgi` module removed in Python 3.13
   - Workaround: Use Python 3.9-3.11 or upgrade Django

2. **Resume Parsing:**
   - Complex PDF formats may not parse correctly
   - Use standard resume templates for best results

3. **Email Configuration:**
   - Gmail requires "App Passwords" for SMTP
   - 2FA must be enabled for app passwords

---

## 🎉 Acknowledgments

- Django Framework team
- Bootstrap team
- All contributors
- Educational institutions using this system

---

## 📊 Project Statistics

### Current Features: 50+
- ✅ User Management (3 roles)
- ✅ Resume Parser (84 role patterns)
- ✅ Course Extraction (8+ courses)
- ✅ Attendance System
- ✅ Timetable Management
- ✅ Leave Management
- ✅ Result Management
- ✅ Library System
- ✅ Session Management
- ✅ Dashboard Analytics

### Lines of Code: 10,000+
- Python: ~7,000 lines
- HTML/Templates: ~2,500 lines
- JavaScript: ~500 lines

### Database Models: 15+
- Users, Students, Staff, Courses, Subjects
- Sessions, Attendance, Timetable, Results
- Feedback, Leave, Notifications, Library

---

## 🚀 Roadmap

### Upcoming Features
- [ ] Mobile app (React Native)
- [ ] SMS notifications
- [ ] Online exams module
- [ ] Video lecture integration
- [ ] Parent portal
- [ ] Fee management
- [ ] Transport management
- [ ] Hostel management
- [ ] Alumni portal
- [ ] Job placement module

---

## 💬 Support the Project

If you find this project useful:

1. ⭐ **Star this repository**
2. 🐛 **Report bugs** via GitHub issues
3. 💡 **Suggest features** via discussions
4. 🔧 **Contribute code** via pull requests
5. 📢 **Share** with others

---

<div align="center">

**Made with ❤️ for Educational Institutions**

**Version:** 2.0.0  
**Last Updated:** November 2025

</div>

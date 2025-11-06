# Database Schema - Resume Upload Feature

## 📊 Tables and Data Stored

### 1. **main_app_resumeupload** (Resume Upload Records)

| Field Name | Data Type | Description | Example |
|------------|-----------|-------------|---------|
| **id** | int (PK) | Unique upload ID | 1, 2, 3... |
| **resume** | varchar(100) | File path to uploaded resume | `resumes/john_doe_resume.pdf` |
| **created_at** | datetime | When resume was uploaded | `2025-10-29 20:15:30` |
| **processed** | boolean | Processing status (0=pending, 1=done) | `1` (True) |
| **processed_at** | datetime | When processing completed | `2025-10-29 20:15:32` |
| **processing_error** | text | Error message if failed | `"No email address found in resume"` or empty |
| **uploaded_by_id** | int (FK) | Admin who uploaded (CustomUser ID) | `5` |
| **created_user_id** | int (FK) | User created from resume (CustomUser ID) | `42` |
| **generated_password** | varchar(100) | **Plain text password** generated | `a3f8d9e2c4b1` |

**Key Points:**
- ⚠️ `generated_password` is stored in **plain text** (visible to admins)
- Links to `main_app_customuser` table twice (uploader and created user)
- File stored in `media/resumes/` directory

---

### 2. **main_app_customuser** (User Accounts Created)

| Field Name | Data Type | Description | Example |
|------------|-----------|-------------|---------|
| **id** | int (PK) | User ID | `42` |
| **email** | varchar(254) | Email (username for login) | `john.doe@example.com` |
| **password** | varchar(128) | **Hashed password** (Django hash) | `pbkdf2_sha256$260000$...` |
| **first_name** | varchar(150) | First name from resume | `John` |
| **last_name** | varchar(150) | Last name from resume | `Doe` |
| **user_type** | varchar(1) | User role (1=Admin, 2=Staff, 3=Student) | `'3'` (Student) |
| **gender** | varchar(1) | Gender (M=Male, F=Female) | `'M'` |
| **address** | text | Address or default text | `"Imported from resume"` |
| **profile_pic** | varchar(100) | Profile picture path (usually empty) | `''` (empty) |
| **is_active** | boolean | Account active status | `1` (True) |
| **is_staff** | boolean | Django admin access | `0` (False) |
| **is_superuser** | boolean | Superuser privileges | `0` (False) |
| **fcm_token** | text | Firebase notification token | `''` (empty) |
| **created_at** | datetime | Account creation timestamp | `2025-10-29 20:15:32` |
| **updated_at** | datetime | Last update timestamp | `2025-10-29 20:15:32` |
| **last_login** | datetime | Last successful login | `NULL` or `2025-10-30 08:00:00` |
| **date_joined** | datetime | Django default join date | `2025-10-29 20:15:32` |

**Key Points:**
- Password is **hashed** (secure, cannot be read)
- Original plain password stored in `main_app_resumeupload.generated_password`
- Email is unique (cannot have duplicates)

---

### 3. **main_app_student** or **main_app_staff** (Profile Tables)

Automatically created via Django signals when user is created.

#### main_app_student (if user_type = '3')
| Field | Type | Description |
|-------|------|-------------|
| id | int (PK) | Student profile ID |
| admin_id | int (FK) | Links to CustomUser |
| course_id | int (FK) | Course enrolled (NULL initially) |
| session_id | int (FK) | Academic session (NULL initially) |

#### main_app_staff (if user_type = '2')
| Field | Type | Description |
|-------|------|-------------|
| id | int (PK) | Staff profile ID |
| admin_id | int (FK) | Links to CustomUser |
| course_id | int (FK) | Course taught (NULL initially) |

---

## 🔄 Data Flow Diagram

```
Resume File Upload
        ↓
main_app_resumeupload
├─ resume: "resumes/john_doe.pdf"
├─ uploaded_by_id: 5 (Admin)
├─ processed: 0 → 1
├─ created_user_id: NULL → 42
└─ generated_password: "a3f8d9e2c4b1" ← PLAIN TEXT!
        ↓
    AI Parser Extracts:
    - email: john.doe@example.com
    - name: John Doe
    - user_type: Student (3)
        ↓
main_app_customuser (ID: 42)
├─ email: "john.doe@example.com" ← LOGIN USERNAME
├─ password: "pbkdf2_sha256$..." ← HASHED (secure)
├─ first_name: "John"
├─ last_name: "Doe"
├─ user_type: '3'
├─ gender: 'M'
└─ address: "Imported from resume"
        ↓
main_app_student (auto-created)
├─ admin_id: 42
├─ course_id: NULL
└─ session_id: NULL
```

---

## 🔐 Security Notes

### What's Stored Securely:
✅ **User password in `main_app_customuser.password`**
- Hashed using Django's PBKDF2 algorithm
- Cannot be reversed or read
- Safe to store in database

### ⚠️ What's Stored in Plain Text:
❌ **Generated password in `main_app_resumeupload.generated_password`**
- Stored as plain text: `"a3f8d9e2c4b1"`
- Visible to admins with database access
- Used to share initial login credentials
- **Should be changed by user after first login**

### Recommendation:
After the user logs in for the first time, they should:
1. Change their password immediately
2. Admin can then delete/clear the `generated_password` field

---

## 📋 Data Retrieved on "Manage Resumes" Page

When you click the green user icon (👤✓), the modal shows:

```python
# From main_app_resumeupload table:
resume.id                    # Upload ID
resume.created_user.id       # User ID
resume.generated_password    # Plain text password ⚠️

# From main_app_customuser table (via created_user):
resume.created_user.email           # Login username
resume.created_user.first_name      # First name
resume.created_user.last_name       # Last name  
resume.created_user.user_type       # '1', '2', or '3'
resume.created_user.gender          # 'M' or 'F'
resume.created_user.created_at      # Timestamp
```

---

## 🗄️ Files Stored on Disk

| Location | Content | Example |
|----------|---------|---------|
| `media/resumes/` | Uploaded resume files | `john_doe_resume.pdf` |
| Database | File path reference | `resumes/john_doe_resume.pdf` |

---

## 📊 Sample Data

### Example Record After Upload:

**main_app_resumeupload:**
```
id: 1
resume: "resumes/john_doe_resume_2025.pdf"
created_at: 2025-10-29 20:15:30
processed: 1
processed_at: 2025-10-29 20:15:32
processing_error: ""
uploaded_by_id: 5
created_user_id: 42
generated_password: "a3f8d9e2c4b1"
```

**main_app_customuser (ID: 42):**
```
id: 42
email: "john.doe@example.com"
password: "pbkdf2_sha256$260000$randomsalt$hashedvalue..."
first_name: "John"
last_name: "Doe"
user_type: "3"
gender: "M"
address: "Imported from resume"
profile_pic: ""
is_active: 1
created_at: 2025-10-29 20:15:32
```

**Login Credentials Shared with User:**
```
Username: john.doe@example.com
Password: a3f8d9e2c4b1
URL: http://your-domain.com/
```

---

## 🔍 SQL Queries to View Data

### View all resume uploads:
```sql
SELECT id, resume, processed, created_user_id, generated_password 
FROM main_app_resumeupload 
ORDER BY created_at DESC;
```

### View created users with their passwords:
```sql
SELECT 
    ru.id AS upload_id,
    ru.generated_password AS plain_password,
    cu.id AS user_id,
    cu.email,
    cu.first_name,
    cu.last_name,
    cu.user_type
FROM main_app_resumeupload ru
LEFT JOIN main_app_customuser cu ON ru.created_user_id = cu.id
WHERE ru.processed = 1 AND ru.processing_error = '';
```

### Find user by upload ID:
```sql
SELECT * FROM main_app_customuser 
WHERE id = (
    SELECT created_user_id 
    FROM main_app_resumeupload 
    WHERE id = 1
);
```

---

## 📞 Support

For questions about the database schema or data storage, contact your system administrator.

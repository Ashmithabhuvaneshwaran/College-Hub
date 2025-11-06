from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import UserManager
from django.dispatch import receiver
from django.db.models.signals import post_save
from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import datetime,timedelta
import os
import re
import uuid
from django.utils import timezone
from .resume_parser import parse_resume




class CustomUserManager(UserManager):
    def _create_user(self, email, password, **extra_fields):
        email = self.normalize_email(email)
        user = CustomUser(email=email, **extra_fields)
        user.password = make_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        assert extra_fields["is_staff"]
        assert extra_fields["is_superuser"]
        return self._create_user(email, password, **extra_fields)


class Session(models.Model):
    start_year = models.DateField()
    end_year = models.DateField()

    def __str__(self):
        return "From " + str(self.start_year) + " to " + str(self.end_year)


class CustomUser(AbstractUser):
    USER_TYPE = ((1, "HOD"), (2, "Staff"), (3, "Student"))
    GENDER = [("M", "Male"), ("F", "Female"), ("N", "Not specified")]
    
    
    username = None  # Removed username, using email instead
    email = models.EmailField(unique=True)
    user_type = models.CharField(default=1, choices=USER_TYPE, max_length=1)
    gender = models.CharField(max_length=1, choices=GENDER, default="N")
    profile_pic = models.ImageField()
    address = models.TextField()
    fcm_token = models.TextField(default="")  # For firebase notifications
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    objects = CustomUserManager()

    def __str__(self):
        return  self.first_name + " " + self.last_name


class Admin(models.Model):
    admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE)



class Course(models.Model):
    name = models.CharField(max_length=120)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    name = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.PositiveIntegerField()
    category = models.CharField(max_length=50)

    def __str__(self):
        return str(self.name) + " ["+str(self.isbn)+']'


class Student(models.Model):
    admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.DO_NOTHING, null=True, blank=False)
    session = models.ForeignKey(Session, on_delete=models.DO_NOTHING, null=True)
    name = models.CharField(max_length=255, blank=True)  # Match database schema

    def __str__(self):
        if self.admin.last_name:
            return self.admin.first_name + " " + self.admin.last_name
        return self.admin.first_name

class Library(models.Model):
    student = models.ForeignKey(Student,  on_delete=models.CASCADE, null=True, blank=False)
    book = models.ForeignKey(Book,  on_delete=models.CASCADE, null=True, blank=False)
    def __str__(self):
        return str(self.student)

def expiry():
    return datetime.today() + timedelta(days=14)
class IssuedBook(models.Model):
    student_id = models.CharField(max_length=100, blank=True) 
    isbn = models.CharField(max_length=13)
    issued_date = models.DateField(auto_now=True)
    expiry_date = models.DateField(default=expiry)



class Staff(models.Model):
    course = models.ForeignKey(Course, on_delete=models.DO_NOTHING, null=True, blank=False)
    admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        if self.admin.last_name:
            return self.admin.first_name + " " + self.admin.last_name
        return self.admin.first_name


class Subject(models.Model):
    name = models.CharField(max_length=120)
    staff = models.ForeignKey(Staff,on_delete=models.CASCADE,)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Attendance(models.Model):
    session = models.ForeignKey(Session, on_delete=models.DO_NOTHING)
    subject = models.ForeignKey(Subject, on_delete=models.DO_NOTHING)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class AttendanceReport(models.Model):
    student = models.ForeignKey(Student, on_delete=models.DO_NOTHING)
    attendance = models.ForeignKey(Attendance, on_delete=models.CASCADE)
    status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class LeaveReportStudent(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.CharField(max_length=60)
    message = models.TextField()
    status = models.SmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class LeaveReportStaff(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    date = models.CharField(max_length=60)
    message = models.TextField()
    status = models.SmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FeedbackStudent(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    feedback = models.TextField()
    reply = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FeedbackStaff(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    feedback = models.TextField()
    reply = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class NotificationStaff(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class NotificationStudent(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class StudentResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    test = models.FloatField(default=0)
    exam = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


@receiver(post_save, sender=CustomUser)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        # user_type is a CharField, so compare with strings
        if instance.user_type == '1' or instance.user_type == 1:
            Admin.objects.create(admin=instance)
        if instance.user_type == '2' or instance.user_type == 2:
            # Create Staff profile with default course
            default_course = Course.objects.first()
            Staff.objects.create(admin=instance, course=default_course)
        if instance.user_type == '3' or instance.user_type == 3:
            # Create Student profile with name
            student_name = f"{instance.first_name} {instance.last_name}".strip() or instance.email
            Student.objects.create(admin=instance, name=student_name)


@receiver(post_save, sender=CustomUser)
def save_user_profile(sender, instance, **kwargs):
    # user_type is a CharField, so compare with strings
    if instance.user_type == '1' or instance.user_type == 1:
        if hasattr(instance, 'admin'):
            instance.admin.save()
    if instance.user_type == '2' or instance.user_type == 2:
        if hasattr(instance, 'staff'):
            instance.staff.save()
    if instance.user_type == '3' or instance.user_type == 3:
        if hasattr(instance, 'student'):
            instance.student.save()


class ResumeUpload(models.Model):
    """Model for admin to upload resumes. A post-save handler will parse
    the uploaded file and attempt to create a CustomUser (and Student/Staff)
    automatically.
    """
    uploaded_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='uploaded_resumes')
    resume = models.FileField(upload_to='resumes/')
    created_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)
    processed_at = models.DateTimeField(null=True, blank=True)
    processing_error = models.TextField(blank=True)
    created_user = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='created_from_resume')
    generated_password = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"ResumeUpload(id={self.id}, file={os.path.basename(self.resume.name)})"


@receiver(post_save, sender=ResumeUpload)
def handle_resume_upload(sender, instance, created, **kwargs):
    """When a resume is uploaded, parse it and create a user.

    This implementation is intentionally conservative and fault tolerant:
    - If email cannot be extracted, it marks processing_error and returns.
    - It fills missing required CustomUser fields with reasonable defaults.
    """
    if not created:
        return

    try:
        # Ensure the file is saved and accessible on disk
        file_path = instance.resume.path
    except Exception as e:
        instance.processing_error = f"Could not access uploaded file: {e}"
        instance.processed = True
        instance.processed_at = timezone.now()
        instance.save()
        return

    try:
        data = parse_resume(file_path)
    except Exception as e:
        instance.processing_error = f"Parsing error: {e}"
        instance.processed = True
        instance.processed_at = timezone.now()
        instance.save()
        return

    email = data.get('email')
    if not email:
        instance.processing_error = "No email address found in resume; cannot create user."
        instance.processed = True
        instance.processed_at = timezone.now()
        instance.save()
        return

    # Build user data with defaults for required fields
    first_name = data.get('first_name') or ''
    last_name = data.get('last_name') or ''
    
    # Handle missing name - use email username as fallback
    if not first_name and not last_name:
        # Extract username from email (part before @)
        email_username = email.split('@')[0]
        # Clean and capitalize
        first_name = email_username.replace('.', ' ').replace('_', ' ').title()
        instance.processing_error = f"Name could not be extracted from resume. Using email username: {first_name}"
    
    gender = data.get('gender')
    
    # Handle gender - if not detected, set as "Not specified"
    if not gender:
        gender = 'N'  # Not specified
        if instance.processing_error:
            instance.processing_error += " | Gender could not be determined."
        else:
            instance.processing_error = "Gender could not be determined from resume. Set as 'Not specified'."
    
    address = data.get('address') or 'Imported from resume'
    # profile_pic is an ImageField but storing empty string is acceptable for DB field
    profile_pic = ''

    # Avoid creating duplicate users
    User = CustomUser
    if User.objects.filter(email=email).exists():
        instance.processing_error = f"User with email {email} already exists."
        instance.processed = True
        instance.processed_at = timezone.now()
        instance.save()
        return

    # Decide user_type heuristically
    user_type = data.get('user_type')
    
    # If parser couldn't determine type, check email domain as backup
    if not user_type:
        email_lower = email.lower()
        # Check for institutional email domains (staff indicators)
        if any(domain in email_lower for domain in ['@ksrct.ac.in', '@college.edu', '@university.edu', '@institute.ac.in']):
            user_type = 2  # Staff
        else:
            user_type = 3  # Student (default for personal emails like Gmail, Yahoo, etc.)

    # Create user with a random password (admin should reset or send email)
    random_password = uuid.uuid4().hex[:12]
    user = User.objects.create(
        email=email,
        first_name=first_name,
        last_name=last_name,
        user_type=str(user_type),
        gender=gender,
        profile_pic=profile_pic,
        address=address,
    )
    user.set_password(random_password)
    user.save()

    # The create_user_profile signal should have created Student/Staff profile
    # But we need to update it with course/session for Students
    if user_type == 3:  # Student
        try:
            student = Student.objects.get(admin=user)
            
            # Get course from resume extraction
            course_code = data.get('course')
            course = None
            
            if course_code:
                # Try to find course by name (exact match or contains)
                try:
                    course = Course.objects.get(name__iexact=course_code)
                except Course.DoesNotExist:
                    # Try case-insensitive contains
                    try:
                        course = Course.objects.filter(name__icontains=course_code).first()
                    except:
                        pass
            
            # If course not found from resume, don't assign a default - leave it null
            # HOD can assign manually later
            if not course:
                if instance.processing_error:
                    instance.processing_error += f" | Course '{course_code}' not found in database or could not be extracted from resume. Please assign course manually."
                else:
                    instance.processing_error = f"Course '{course_code}' not found in database or could not be extracted from resume. Please assign course manually."
            
            # Get current session
            session = Session.objects.first()
            
            if session:
                student.session = session
            
            if course:
                student.course = course
            
            student.save()
            
        except Student.DoesNotExist:
            # If signal failed, mark error
            instance.processing_error = "CustomUser created but Student profile was not created automatically."
    
    elif user_type == 2:  # Staff
        try:
            staff = Staff.objects.get(admin=user)
            
            # Get course from resume extraction for staff too
            course_code = data.get('course')
            course = None
            
            if course_code:
                # Try to find course by name (exact match or contains)
                try:
                    course = Course.objects.get(name__iexact=course_code)
                except Course.DoesNotExist:
                    # Try case-insensitive contains
                    try:
                        course = Course.objects.filter(name__icontains=course_code).first()
                    except:
                        pass
            
            if course:
                staff.course = course
            elif course_code:
                if instance.processing_error:
                    instance.processing_error += f" | Staff course '{course_code}' not found in database. Please assign department manually."
                else:
                    instance.processing_error = f"Staff course '{course_code}' not found in database. Please assign department manually."
            
            staff.save()
            
        except Staff.DoesNotExist:
            instance.processing_error = "CustomUser created but Staff profile was not created automatically."

    instance.created_user = user
    instance.generated_password = random_password
    instance.processed = True
    instance.processed_at = timezone.now()
    instance.processing_error = ''
    instance.save()


class Timetable(models.Model):
    """Timetable model to store class schedules"""
    DAYS_OF_WEEK = [
        ('MONDAY', 'Monday'),
        ('TUESDAY', 'Tuesday'),
        ('WEDNESDAY', 'Wednesday'),
        ('THURSDAY', 'Thursday'),
        ('FRIDAY', 'Friday'),
        ('SATURDAY', 'Saturday'),
    ]
    
    PERIODS = [
        ('I', 'Period I (09:00AM - 09:50AM)'),
        ('II', 'Period II (09:50AM - 10:40AM)'),
        ('III', 'Period III (10:40AM - 11:30AM)'),
        ('IV', 'Period IV (11:40AM - 12:30PM)'),
        ('V', 'Period V (01:30PM - 02:20PM)'),
        ('VI', 'Period VI (02:20PM - 03:10PM)'),
        ('VII', 'Period VII (03:10PM - 04:00PM)'),
    ]
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    day = models.CharField(max_length=20, choices=DAYS_OF_WEEK)
    period = models.CharField(max_length=10, choices=PERIODS)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    room_number = models.CharField(max_length=50, blank=True, null=True)
    is_lab = models.BooleanField(default=False)
    is_break = models.BooleanField(default=False)
    is_activity = models.BooleanField(default=False)
    notes = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('course', 'day', 'period')
        ordering = ['day', 'period']
    
    def __str__(self):
        if self.is_break:
            return f"{self.course.name} - {self.day} - {self.period} - BREAK"
        elif self.is_activity:
            return f"{self.course.name} - {self.day} - {self.period} - ACTIVITY"
        elif self.subject:
            return f"{self.course.name} - {self.day} - {self.period} - {self.subject.name}"
        return f"{self.course.name} - {self.day} - {self.period}"

# todos

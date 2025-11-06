import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import _guess_user_type

print("="*80)
print("COMPREHENSIVE STUDENT ROLE DETECTION TEST")
print("="*80)

student_test_roles = [
    # Academic Roles
    ("Class Representative (CR)", "Class Representative (CR), Computer Science Department"),
    ("Department Topper", "Department Topper, CGPA: 9.5"),
    ("Rank Holder", "Rank Holder, Third Semester"),
    ("Subject Mentor", "Subject Mentor for Data Structures, 2023-2024"),
    ("Lab Assistant (Student)", "Lab Assistant (Student), Computer Networks Lab"),
    ("Tutorial Leader", "Tutorial Leader, Mathematics Department"),
    
    # Technical & Project Roles
    ("Project Leader", "Project Leader, Final Year Project - AI Chatbot"),
    ("Project Member", "Project Member, Web Development Team"),
    ("Team Member", "Team Member, Student Project on IoT"),
    ("Web Developer Intern", "Web Developer Intern, College Website Team"),
    ("Software Developer (Student)", "Software Developer (Student), Android App Development"),
    ("AI/ML Research Intern", "AI/ML Research Intern under Dr. Kumar"),
    ("Database Manager (Student)", "Database Manager (Student), Lab Project"),
    ("Technical Support Student", "Technical Support Student during Tech Fest 2024"),
    
    # Club / Association Roles
    ("Club President", "President, Computer Science Club"),
    ("Club Vice President", "Vice President, Coding Club"),
    ("Club Secretary", "Secretary, Robotics Association"),
    ("Club Treasurer", "Treasurer, Tech Society"),
    ("Event Coordinator", "Event Coordinator, College Tech Fest 2024"),
    ("Creative Head", "Creative Head, Student Design Club"),
    ("Technical Head", "Technical Head, Innovation Club"),
    ("Public Relations Officer", "Public Relations Officer (PRO), Student Council"),
    
    # Internship Roles
    ("Intern - Web Development", "Intern, Web Development at Tech Startup"),
    ("Intern - Data Science", "Intern, Data Science Team, Summer 2024"),
    ("Trainee", "Trainee, Software Engineering Program"),
    ("Summer Intern", "Summer Intern, AI Research Lab"),
    
    # Cultural & Sports Roles
    ("Cultural Coordinator", "Cultural Coordinator, Student Cultural Committee"),
    ("Sports Representative", "Sports Representative, Department Cricket Team"),
    ("Sports Captain", "Sports Captain, College Football Team"),
    ("Team Captain", "Team Captain, College Basketball"),
    ("Master of Ceremony", "Master of Ceremony (MC), Annual Tech Symposium"),
    ("Volunteer", "Volunteer, National Level Symposium 2024"),
    ("Event Organizer", "Event Organizer, College Fest"),
    
    # Student Council & Leadership
    ("Student Council Member", "Student Council Member, 2023-2024"),
    ("Department Representative", "Department Representative, Student Body"),
    ("College Ambassador", "College Ambassador, Outreach Program"),
    ("Placement Cell Member", "Placement Cell Member, Student Representative"),
    ("Placement Representative", "Placement Representative for B.Tech CSE"),
    ("Women Empowerment Cell Member", "Women Empowerment Cell Member"),
    ("IIC Member", "IIC Member, Innovation and Entrepreneurship Cell"),
    ("Industry Connect Coordinator", "Industry Connect Coordinator, Student Affairs"),
]

print(f"\nTesting {len(student_test_roles)} different student roles...\n")

passed = 0
failed = 0
failed_roles = []

for role_name, role_text in student_test_roles:
    # Create a sample resume with this role
    resume_text = f"""Alice Johnson
Email: alice@student.com

{role_text}
Bachelor of Technology in Computer Science
Currently Enrolled - 3rd Year
CGPA: 8.5
"""
    
    result = _guess_user_type(resume_text)
    
    if result == 3:  # Student
        passed += 1
        status = "✅"
    else:
        failed += 1
        status = "❌"
        failed_roles.append(role_name)
    
    print(f"{status} {role_name:<40} → {result} ({'Student' if result == 3 else 'Staff'})")

print("\n" + "="*80)
print("TEST SUMMARY")
print("="*80)
print(f"\nTotal Student Roles Tested: {len(student_test_roles)}")
print(f"✅ Correctly Detected as Student: {passed}")
print(f"❌ Incorrectly Detected as Staff: {failed}")
print(f"Success Rate: {(passed / len(student_test_roles) * 100):.1f}%")

if failed > 0:
    print(f"\n⚠️  Failed Roles:")
    for role in failed_roles:
        print(f"   - {role}")
else:
    print("\n🎉 ALL STUDENT ROLES CORRECTLY DETECTED!")

# Control test - Staff member
print("\n" + "="*80)
print("STAFF TEST (Control)")
print("="*80)

staff_text = """Dr. John Smith
Email: john.smith@college.edu

Associate Professor
Department of Computer Science
10 years of experience
"""

staff_result = _guess_user_type(staff_text)
if staff_result == 2:
    print("✅ Staff correctly detected as Staff (Type 2)")
else:
    print(f"❌ Staff incorrectly detected as Type {staff_result}")

print("\n" + "="*80)
print("✅ COMPREHENSIVE STUDENT ROLE TEST COMPLETE!")
print("="*80)

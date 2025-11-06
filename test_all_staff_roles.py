import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import _guess_user_type

print("="*80)
print("COMPREHENSIVE STAFF ROLE DETECTION TEST")
print("="*80)

test_roles = [
    # Academic / Teaching Roles
    ("Assistant Professor", "Assistant Professor, Department of Computer Science"),
    ("Associate Professor", "Associate Professor, Mathematics Department"),
    ("Professor", "Professor of Physics"),
    ("Head of Department", "Head of Department (HoD), Computer Science"),
    ("HoD", "HoD - Electronics Department"),
    ("Senior Lecturer", "Senior Lecturer in Chemistry"),
    ("Lecturer", "Lecturer, Department of Biology"),
    ("Teaching Assistant", "Teaching Assistant for Data Structures"),
    ("Research Supervisor", "Research Supervisor, Ph.D. Programs"),
    ("Academic Coordinator", "Academic Coordinator for B.Tech"),
    ("Visiting Faculty", "Visiting Faculty Member"),
    ("Adjunct Professor", "Adjunct Professor of Mathematics"),
    
    # Research & Development Roles
    ("Research Associate", "Research Associate, AI Lab"),
    ("Research Fellow", "Research Fellow, Funded Project"),
    ("Project Coordinator", "Project Coordinator, Research Wing"),
    ("Lab In-Charge", "Lab In-Charge, Computer Networks Lab"),
    ("R&D Coordinator", "R&D Coordinator, Innovation Cell"),
    
    # Technical / Department Support Roles
    ("System Administrator", "System Administrator, IT Department"),
    ("Lab Assistant", "Lab Assistant, Physics Laboratory"),
    ("Technical Assistant", "Technical Assistant, Electronics Lab"),
    ("Programmer", "Programmer, Department of IT"),
    ("Developer", "Developer, Web Applications"),
    ("Network Engineer", "Network Engineer, Campus Network"),
    ("IT Support Staff", "IT Support Staff, Helpdesk"),
    
    # Administrative & Academic Support Roles
    ("Academic Advisor", "Academic Advisor, Student Affairs"),
    ("Examination Cell Coordinator", "Examination Cell Coordinator"),
    ("Department Coordinator", "Department Coordinator, CSE"),
    ("NAAC Coordinator", "NAAC Documentation Coordinator"),
    ("NBA Coordinator", "NBA Accreditation Coordinator"),
    ("Placement Officer", "Placement Officer, Training & Placement"),
    ("Timetable Coordinator", "Timetable Coordinator, Academic Section"),
    ("Attendance In-Charge", "Attendance In-Charge, First Year"),
    ("Internship Coordinator", "Internship Coordinator, Industrial Relations"),
    
    # Leadership & Institutional Roles
    ("Principal", "Principal, K.S. Rangasamy College"),
    ("Vice Principal", "Vice Principal, Administration"),
    ("Dean", "Dean of Academics"),
    ("Controller of Examinations", "Controller of Examinations"),
    ("IQAC Coordinator", "IQAC Coordinator, Quality Assurance"),
    ("Training and Placement Head", "Training and Placement Head"),
    ("Placement Head", "Placement Head, Career Services"),
    
    # General Staff Indicators
    ("Staff Member", "Staff Member, Computer Science Department"),
    ("Teaching Staff", "Teaching Staff, Mathematics"),
    ("Non-Teaching Staff", "Non-Teaching Staff, Administration"),
]

print(f"\nTesting {len(test_roles)} different staff roles...\n")

passed = 0
failed = 0
failed_roles = []

for role_name, role_text in test_roles:
    # Create a sample resume with this role
    resume_text = f"""John Doe
Email: john@college.edu

{role_text}
K.S. Rangasamy College of Technology
Experience: 5 years
"""
    
    result = _guess_user_type(resume_text)
    
    if result == 2:  # Staff
        passed += 1
        status = "✅"
    else:
        failed += 1
        status = "❌"
        failed_roles.append(role_name)
    
    print(f"{status} {role_name:<35} → {result} ({'Staff' if result == 2 else 'Student'})")

print("\n" + "="*80)
print("TEST SUMMARY")
print("="*80)
print(f"\nTotal Roles Tested: {len(test_roles)}")
print(f"✅ Correctly Detected as Staff: {passed}")
print(f"❌ Incorrectly Detected as Student: {failed}")
print(f"Success Rate: {(passed / len(test_roles) * 100):.1f}%")

if failed > 0:
    print(f"\n⚠️  Failed Roles:")
    for role in failed_roles:
        print(f"   - {role}")
else:
    print("\n🎉 ALL STAFF ROLES CORRECTLY DETECTED!")

print("\n" + "="*80)
print("STUDENT TEST (Control)")
print("="*80)

student_text = """Alice Johnson
Email: alice@example.com

Student
Bachelor of Technology in Computer Science
Currently Enrolled
Sep 2023 - Present
CGPA: 8.5
"""

student_result = _guess_user_type(student_text)
if student_result == 3:
    print("✅ Student correctly detected as Student (Type 3)")
else:
    print(f"❌ Student incorrectly detected as Type {student_result}")

print("\n" + "="*80)
print("✅ COMPREHENSIVE TEST COMPLETE!")
print("="*80)

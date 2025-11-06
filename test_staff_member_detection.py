import os
import sys

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import _guess_user_type

print("Testing User Type Detection for 'staff member'")
print("="*80)

test_cases = [
    {
        'description': 'Resume with "staff member"',
        'text': """John Doe
Email: john.doe@email.com
Gender: Male

Staff Member
K.S. Rangasamy College of Technology

Education:
Bachelor of Technology
""",
        'expected': 2  # Staff
    },
    {
        'description': 'Resume with "teaching staff"',
        'text': """Jane Smith
Email: jane@example.com

Teaching Staff
Computer Science Department
Experience: 5 years
""",
        'expected': 2  # Staff
    },
    {
        'description': 'Resume with "non-teaching staff"',
        'text': """Michael Brown
Email: michael@example.com

Non-Teaching Staff
Administrative Department
""",
        'expected': 2  # Staff
    },
    {
        'description': 'Student resume (should still detect as student)',
        'text': """Alice Johnson
Email: alice@example.com

Student
Bachelor of Technology in Computer Science
Sep 2023 - Present
CGPA: 8.5
""",
        'expected': 3  # Student
    },
    {
        'description': 'Assistant Professor (already working)',
        'text': """Dr. S. Ramkumar
Email: ramkumar.cs@ksrct.ac.in

Assistant Professor
K.S. Rangasamy College of Technology (2016–Present)
""",
        'expected': 2  # Staff
    }
]

passed = 0
failed = 0

for test in test_cases:
    print(f"\n{test['description']}")
    print("-" * 60)
    
    result = _guess_user_type(test['text'])
    expected = test['expected']
    
    result_name = {1: 'HOD', 2: 'Staff', 3: 'Student'}.get(result, 'Unknown')
    expected_name = {1: 'HOD', 2: 'Staff', 3: 'Student'}.get(expected, 'Unknown')
    
    if result == expected:
        print(f"✅ PASS")
        passed += 1
    else:
        print(f"❌ FAIL")
        failed += 1
    
    print(f"  Result: {result} ({result_name})")
    print(f"  Expected: {expected} ({expected_name})")

print(f"\n{'='*80}")
print(f"Test Summary")
print(f"{'='*80}")
print(f"Total: {passed + failed}")
print(f"✅ Passed: {passed}")
print(f"❌ Failed: {failed}")
print(f"Success Rate: {(passed / (passed + failed) * 100):.1f}%")

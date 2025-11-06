import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from main_app.resume_parser import _guess_user_type, _extract_name, _extract_gender

print("="*80)
print("Testing Associate Professor Detection")
print("="*80)

test_cases = [
    {
        'name': 'Associate Professor',
        'text': """Meena Krishnan
Email: meena.k@ksrct.ac.in
Gender: Female

Associate Professor
Department of Computer Science
K.S. Rangasamy College of Technology
Experience: 10 years
""",
        'expected_type': 2,  # Staff
        'expected_first': 'Meena',
        'expected_last': 'Krishnan',
        'expected_gender': 'F'
    },
    {
        'name': 'Assistant Professor (already tested)',
        'text': """Dr. S. Ramkumar
Email: ramkumar.cs@ksrct.ac.in

Assistant Professor
K.S. Rangasamy College of Technology (2016–Present)
""",
        'expected_type': 2,  # Staff
        'expected_first': 'S',
        'expected_last': 'Ramkumar',
        'expected_gender': 'N'
    },
    {
        'name': 'Adjunct Professor',
        'text': """Dr. Rajesh Kumar
Email: rajesh@university.edu

Adjunct Professor
Mathematics Department
""",
        'expected_type': 2,  # Staff
        'expected_first': 'Rajesh',
        'expected_last': 'Kumar',
        'expected_gender': 'N'
    },
    {
        'name': 'Professor (full title)',
        'text': """Prof. Anitha Devi
Email: anitha@college.edu
Gender: Female

Professor
Department of Physics
15 years of experience
""",
        'expected_type': 2,  # Staff
        'expected_first': 'Anitha',
        'expected_last': 'Devi',
        'expected_gender': 'F'
    }
]

passed = 0
failed = 0

for test in test_cases:
    print(f"\n{'='*80}")
    print(f"Test: {test['name']}")
    print("="*80)
    
    # Extract values
    first_name, last_name = _extract_name(test['text'])
    user_type = _guess_user_type(test['text'])
    gender = _extract_gender(test['text'])
    
    # Check results
    name_pass = (first_name == test['expected_first'] and last_name == test['expected_last'])
    type_pass = (user_type == test['expected_type'])
    gender_pass = (gender == test['expected_gender'])
    
    all_pass = name_pass and type_pass and gender_pass
    
    # Print results
    if all_pass:
        print("✅ PASS - All checks passed")
        passed += 1
    else:
        print("❌ FAIL - Some checks failed")
        failed += 1
    
    print(f"\nName Extraction:")
    print(f"  Result: {first_name} {last_name}")
    print(f"  Expected: {test['expected_first']} {test['expected_last']}")
    print(f"  Status: {'✅' if name_pass else '❌'}")
    
    type_name = {1: 'HOD', 2: 'Staff', 3: 'Student'}.get(user_type, 'Unknown')
    expected_type_name = {1: 'HOD', 2: 'Staff', 3: 'Student'}.get(test['expected_type'], 'Unknown')
    print(f"\nUser Type:")
    print(f"  Result: {user_type} ({type_name})")
    print(f"  Expected: {test['expected_type']} ({expected_type_name})")
    print(f"  Status: {'✅' if type_pass else '❌'}")
    
    gender_name = {'M': 'Male', 'F': 'Female', 'N': 'Not specified'}.get(gender, 'Unknown')
    expected_gender_name = {'M': 'Male', 'F': 'Female', 'N': 'Not specified'}.get(test['expected_gender'], 'Unknown')
    print(f"\nGender:")
    print(f"  Result: {gender} ({gender_name})")
    print(f"  Expected: {test['expected_gender']} ({expected_gender_name})")
    print(f"  Status: {'✅' if gender_pass else '❌'}")

print(f"\n{'='*80}")
print("SUMMARY")
print("="*80)
print(f"Total Tests: {passed + failed}")
print(f"✅ Passed: {passed}")
print(f"❌ Failed: {failed}")
print(f"Success Rate: {(passed / (passed + failed) * 100):.1f}%")

if failed == 0:
    print("\n🎉 All professor types are correctly detected as Staff!")

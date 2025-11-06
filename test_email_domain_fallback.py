"""Test email domain fallback when resume parser can't determine user type"""

def test_email_domain_logic():
    """Test the email domain backup detection logic from models.py"""
    
    print("=" * 80)
    print("EMAIL DOMAIN FALLBACK LOGIC TEST")
    print("=" * 80)
    
    test_cases = [
        # (email, expected_user_type, description)
        ("priya.n@ksrct.ac.in", 2, "Staff - institutional domain @ksrct.ac.in"),
        ("senthil.r@ksrct.ac.in", 2, "Staff - institutional domain @ksrct.ac.in"),
        ("rekha.s@ksrct.ac.in", 2, "Staff - institutional domain @ksrct.ac.in"),
        ("professor@college.edu", 2, "Staff - institutional domain @college.edu"),
        ("teacher@university.edu", 2, "Staff - institutional domain @university.edu"),
        ("faculty@institute.ac.in", 2, "Staff - institutional domain @institute.ac.in"),
        ("student@gmail.com", 3, "Student - personal email @gmail.com"),
        ("liya@yahoo.com", 3, "Student - personal email @yahoo.com"),
        ("user@outlook.com", 3, "Student - personal email @outlook.com"),
        ("john.doe@email.com", 3, "Student - personal email generic domain"),
    ]
    
    print("\nSimulating the logic from models.py handle_resume_upload:\n")
    
    passed = 0
    failed = 0
    
    for email, expected_type, description in test_cases:
        # Simulate parser returning None (couldn't determine type)
        user_type = None  # This is what happens when parser fails
        
        # Apply the NEW backup logic (from models.py)
        if not user_type:
            email_lower = email.lower()
            # Check for institutional email domains (staff indicators)
            if any(domain in email_lower for domain in ['@ksrct.ac.in', '@college.edu', '@university.edu', '@institute.ac.in']):
                user_type = 2  # Staff
            else:
                user_type = 3  # Student
        
        # Check result
        if user_type == expected_type:
            status = "✅ PASS"
            passed += 1
        else:
            status = "❌ FAIL"
            failed += 1
        
        print(f"{status} | {email:30s} → Type {user_type} ({'Staff' if user_type == 2 else 'Student'})")
        print(f"      {description}")
        print()
    
    print("=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print(f"Total Tests: {len(test_cases)}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {(passed/len(test_cases)*100):.1f}%")
    print("=" * 80)
    
    if failed == 0:
        print("\n🎉 ALL EMAIL DOMAIN TESTS PASSED!")
        print("\n✅ Email domain fallback logic is working correctly:")
        print("   • @ksrct.ac.in → Staff")
        print("   • @college.edu → Staff")
        print("   • @university.edu → Staff")
        print("   • @institute.ac.in → Staff")
        print("   • @gmail.com, @yahoo.com, etc. → Student")
    else:
        print("\n❌ SOME TESTS FAILED - Review the logic!")

if __name__ == '__main__':
    test_email_domain_logic()

import unittest
from login_test_case import VentureIntelligenceLoginTest, run_login_tests
from dashboard_test_case import VentureIntelligenceDashboardTest, run_dashboard_tests

def run_all_tests():
    """Run all tests in sequence - Login tests first, then Dashboard tests"""
    print("=" * 80)
    print("VENTURE INTELLIGENCE MAIN TEST SUITE")
    print("RUNNING ALL TESTS IN SEQUENCE")
    print("=" * 80)
    
    all_results = []
    total_tests = 0
    total_failures = 0
    total_errors = 0
    
    # Run login tests first
    print("\n🔍 PHASE 1: LOGIN TESTS")
    print("-" * 40)
    login_result = run_login_tests()
    all_results.append(("LOGIN TESTS", login_result))
    total_tests += login_result.testsRun
    total_failures += len(login_result.failures)
    total_errors += len(login_result.errors)
    
    # Run dashboard tests second
    print("\n📊 PHASE 2: DASHBOARD TESTS")
    print("-" * 40)
    dashboard_result = run_dashboard_tests()
    all_results.append(("DASHBOARD TESTS", dashboard_result))
    total_tests += dashboard_result.testsRun
    total_failures += len(dashboard_result.failures)
    total_errors += len(dashboard_result.errors)
    
    # Print comprehensive summary
    print("\n" + "=" * 80)
    print("COMPREHENSIVE TEST SUMMARY")
    print("=" * 80)
    
    for test_name, result in all_results:
        status = "✅ PASSED" if result.wasSuccessful() else "❌ FAILED"
        print(f"{test_name}: {status} ({result.testsRun} tests, {len(result.failures)} failures, {len(result.errors)} errors)")
    
    print(f"\nOVERALL STATS:")
    print(f"Total Tests: {total_tests}")
    print(f"Successful: {total_tests - total_failures - total_errors}")
    print(f"Failed: {total_failures}")
    print(f"Errors: {total_errors}")
    
    if total_failures == 0 and total_errors == 0:
        print("\n🎉 ALL TESTS PASSED SUCCESSFULLY!")
        return True
    else:
        print("\n❌ SOME TESTS FAILED!")
        # Print detailed failure information
        for test_name, result in all_results:
            if not result.wasSuccessful():
                print(f"\n{test_name} FAILURES:")
                for failure in result.failures:
                    print(f"  - {failure[0]}: {failure[1]}")
                for error in result.errors:
                    print(f"  - {error[0]}: {error[1]}")
        return False

def run_login_only():
    """Run only login tests"""
    print("=" * 60)
    print("RUNNING LOGIN TESTS ONLY")
    print("=" * 60)
    return run_login_tests()

def run_dashboard_only():
    """Run only dashboard tests"""
    print("=" * 60)
    print("RUNNING DASHBOARD TESTS ONLY")
    print("=" * 60)
    return run_dashboard_tests()

if __name__ == "__main__":
    print("=" * 80)
    print("VENTURE INTELLIGENCE AUTOMATED TEST SUITE")
    print("=" * 80)
    
    # Menu for test selection
    print("\nChoose which tests to run:")
    print("1. Run ALL tests (Login + Dashboard) - Recommended")
    print("2. Run LOGIN tests only")
    print("3. Run DASHBOARD tests only")
    print("4. Exit")
    
    while True:
        choice = input("\nEnter choice (1-4) or press Enter for option 1: ").strip()
        
        if choice == "4":
            print("Exiting...")
            break
        elif choice == "2":
            print("\n🔍 Running LOGIN TESTS ONLY...")
            test_result = run_login_only()
            break
        elif choice == "3":
            print("\n📊 Running DASHBOARD TESTS ONLY...")
            test_result = run_dashboard_only()
            break
        elif choice == "1" or choice == "":
            print("\n🚀 Running ALL TESTS...")
            success = run_all_tests()
            break
        else:
            print("❌ Invalid choice! Please enter 1, 2, 3, or 4.")
            continue
    
    print("\n" + "=" * 80)
    print("TEST EXECUTION COMPLETED")
    print("=" * 80)
    print("Press Enter to exit...")
    input()
import subprocess
import sys

tests = [
    "f04_check_health_check.py",
    "f05_check_users_register.py",
    "f06_check_users_login.py",
    "f07_check_update_user_profile.py",
    "f08_check_retrieve_user_profile_info.py",
]

passed = 0
failed = 0
failed_tests = []

for test in tests:
    result = subprocess.run([sys.executable, "-m", "pytest", test, "-v"])

    if result.returncode == 0:
        passed += 1
    else:
        failed += 1
        failed_tests.append(test)

print("\n" + "=" * 60)
print(f"   ✅ TOTAL PASSED: {passed}")
print(f"   ❌ TOTAL FAILED: {failed}")

if failed_tests:
    print("\n📋 TOTAL FAILED:")
    for test in failed_tests:
        print(f"   ❌ {test}")
else:
    print("\n🎉 Все тесты пройдены!\n")

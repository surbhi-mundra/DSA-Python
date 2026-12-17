
class Solution:
    def isArmstrong(self, n: int) -> bool:
        num = n
        result = 0
        count = 0
        while num > 0:
            count += 1
            num = num // 10

        num = n
        while num > 0:
            x = num % 10
            result += x ** count
            num = num // 10

        return n == result
        


# =================================
# Automated Test Cases
# =================================

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        (153, True),
        (370, True),
        (371, True),
        (407, True),
        (123, False),
        (0, True),
        (1, True),
        (7, True),
        (9, True),
        (10, False),
        (11, False),
        (100, False),
        (999, False),
        (1634, True),
        (8208, True),
        (9474, True),
        (9475, False),
        (54748, True),
        (92727, True),
        (93084, True),
        (548834, True),
        (1741725, True),
        (9926315, True),
        (24678050, True),
        (24678051, True),
        (88593477, True),
        (912985153, True),
        (123456789, False),
        (10**18, False),
        (999999999999999999, False),
    ]

    passed = 0

    for i, (n, expected) in enumerate(test_cases, 1):
        actual = sol.isArmstrong(n)

        if actual is expected:
            print(f"Test {i}: PASSED | n = {n}")
            passed += 1
        else:
            print(f"Test {i}: FAILED | n = {n}")
            print(f"  Expected: {expected}")
            print(f"  Actual:   {actual}")

    print("-" * 45)
    print(f"Passed: {passed}/{len(test_cases)}")
    print("-" * 45)

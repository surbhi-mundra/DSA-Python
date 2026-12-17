class Solution:
    def isPalindrome(self, n: int) -> bool:

        num = n
        if n <= -1:
            return False
        elif n <= 9:
            return True
        result_1 = 0
        while num > 0:
            
            x = num % 10
            result_1 = result_1 * 10 + x
            num = num // 10

        return n == result_1
            
            
            

    


# =====================================
# Automated Test Cases
# =====================================

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        # Standard cases
        (121, True),
        (123, False),
        (1221, True),
        (12321, True),
        (12345, False),

        # Single-digit cases
        (0, True),
        (1, True),
        (7, True),
        (9, True),

        # Negative numbers
        (-121, False),
        (-1, False),
        (-1221, False),

        # Numbers containing zeros
        (10, False),
        (100, False),
        (101, True),
        (1001, True),
        (10001, True),
        (1010, False),
        (100001, True),

        # Repeated digits
        (11, True),
        (11111, True),
        (999999999, True),

        # Large numbers and boundaries
        (123454321, True),
        (123456789, False),
        (2147447412, True),
        (2147483647, False),
        (-2147483648, False),
        (1000000001, True),
        (1000000000, False),
        (12344321, True),
    ]

    passed = 0

    for i, (n, expected) in enumerate(test_cases, 1):
        actual = sol.isPalindrome(n)

        if type(actual) is bool and actual == expected:
            print(f"Test {i}: PASSED | n = {n}")
            passed += 1
        else:
            print(f"Test {i}: FAILED | n = {n}")
            print(f"  Expected: {expected}")
            print(f"  Actual:   {actual}")

    print("-" * 45)
    print(f"Passed: {passed}/{len(test_cases)}")
    print("-" * 45)

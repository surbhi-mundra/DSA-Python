class Solution:
    def factorial(self, n: int) -> int:
        fact = 1
        num = n
        while num > 0:
            fact = fact * num
            num -= 1
        return fact

            
# =================================
# Automated Test Cases
# =================================

if __name__ == "__main__":
    import math

    sol = Solution()

    test_cases = [
        (5, 120),
        (4, 24),
        (3, 6),
        (2, 2),
        (1, 1),
        (0, 1),
        (6, 720),
        (7, 5040),
        (8, 40320),
        (9, 362880),
        (10, 3628800),
        (11, 39916800),
        (12, 479001600),
        (15, 1307674368000),
        (20, 2432902008176640000),
        (25, math.factorial(25)),
        (50, math.factorial(50)),
        (100, math.factorial(100)),
        (500, math.factorial(500)),
        (1000, math.factorial(1000)),
    ]

    passed = 0

    for i, (n, expected) in enumerate(test_cases, 1):
        actual = sol.factorial(n)

        if actual == expected:
            print(f"Test {i}: PASSED | n = {n}")
            passed += 1
        else:
            print(f"Test {i}: FAILED | n = {n}")
            print(f"  Expected: {expected}")
            print(f"  Actual:   {actual}")

    print("-" * 50)
    print(f"Passed: {passed}/{len(test_cases)}")
    print("-" * 50)
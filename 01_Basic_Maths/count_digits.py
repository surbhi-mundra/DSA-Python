class Solution:
    def countDigits(self, n: int) -> int:
        count = 0
        if n == 0:
            count = 1
        while n > 0:
            # n % 10
            count += 1
            n = n // 10

        return count

        


# =====================================
# Automated Test Cases
# =====================================

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        (5873, 4),
        (7, 1),
        (0, 1),
        (1200, 4),
        (1001, 4),
        (9999, 4),
        (123456789, 9),
        (1000000000, 10),
        (10, 2),
        (101010, 6),
        (9, 1),
        (99, 2),
        (100, 3),
        (999999999999999999, 18),
        (1000000000000000000, 19),
    ]

    passed = 0

    for i, (n, expected) in enumerate(test_cases, 1):
        actual = sol.countDigits(n)

        if actual == expected:
            print(f"Test {i}: PASSED | n = {n}")
            passed += 1
        else:
            print(f"Test {i}: FAILED | n = {n}")
            print(f"  Expected: {expected}")
            print(f"  Actual:   {actual}")

    print("-" * 45)
    print(f"Passed: {passed}/{len(test_cases)}")
    print("-" * 45)

class Solution:
    def isPrime(self, n: int) -> bool:
        if n <= 1:
            return False
        
        divisor = 2
        while divisor <= n // 2:
            if n % divisor == 0:
                return False

            divisor += 1
        return True
        

            

# =================================
# Automated Test Cases
# =================================

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        (7, True),
        (12, False),
        (0, False),
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (5, True),
        (9, False),
        (11, True),
        (25, False),
        (49, False),
        (97, True),
        (100, False),
        (121, False),
        (169, False),
        (997, True),
        (1024, False),
        (99991, True),
        (999983, True),
        (-1, False),
        (-7, False),
        (-97, False),
        (999999937, True),
        (1000000000, False),
    ]

    passed = 0

    for i, (n, expected) in enumerate(test_cases, 1):
        actual = sol.isPrime(n)

        if actual is expected:
            print(f"Test {i}: PASSED | n = {n}")
            passed += 1
        else:
            print(f"Test {i}: FAILED | n = {n}")
            print(f"  Expected: {expected}")
            print(f"  Actual:   {actual}")

    print("-" * 50)
    print(f"Passed: {passed}/{len(test_cases)}")
    print("-" * 50)

class Solution:
    def divisors(self, n: int) -> list[int]:
        divisor = 1
        result = []
        while divisor <= n//2:
            if n % divisor == 0:
                result.append(divisor)
            divisor += 1
            
        result.append(n)
        return result



# =================================
# Automated Test Cases
# =================================

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        (12, [1, 2, 3, 4, 6, 12]),
        (1, [1]),
        (2, [1, 2]),
        (7, [1, 7]),
        (10, [1, 2, 5, 10]),
        (16, [1, 2, 4, 8, 16]),
        (25, [1, 5, 25]),
        (36, [1, 2, 3, 4, 6, 9, 12, 18, 36]),
        (49, [1, 7, 49]),
        (64, [1, 2, 4, 8, 16, 32, 64]),
        (97, [1, 97]),
        (100, [1, 2, 4, 5, 10, 20, 25, 50, 100]),
        (81, [1, 3, 9, 27, 81]),
        (45, [1, 3, 5, 9, 15, 45]),
        (121, [1, 11, 121]),
        (143, [1, 11, 13, 143]),
        (169, [1, 13, 169]),
        (1024, [1, 2, 4, 8, 16, 32, 64,
                128, 256, 512, 1024]),
        (99991, [1, 99991]),
        (999983, [1, 999983]),
    ]

    passed = 0

    for i, (n, expected) in enumerate(test_cases, 1):
        actual = sol.divisors(n)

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

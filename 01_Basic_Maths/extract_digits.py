from io import StringIO
from contextlib import redirect_stdout


class Solution:
    def extractDigits(self, n: int) -> None:

        if n == 0:
            print (n)
        
        while n > 0:
            m = n % 10
            print (m)
            n = n // 10

            
            

# ==============================
# Automated Test Cases
# ==============================

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        (5873, [3, 7, 8, 5]),
        (7, [7]),
        (0, [0]),
        (1200, [0, 0, 2, 1]),
        (1001, [1, 0, 0, 1]),
        (9999, [9, 9, 9, 9]),
        (123456789, [9, 8, 7, 6, 5, 4, 3, 2, 1]),
        (1000000000, [0] * 9 + [1]),
        (10, [0, 1]),
        (101010, [0, 1, 0, 1, 0, 1]),
    ]

    passed = 0

    for i, (n, expected) in enumerate(test_cases, 1):
        try:
            buffer = StringIO()

            with redirect_stdout(buffer):
                sol.extractDigits(n)

            actual = buffer.getvalue().strip().splitlines()
            expected_output = [str(d) for d in expected]

            if actual == expected_output:
                print(f"Test {i}: PASSED | n = {n}")
                passed += 1
            else:
                print(f"Test {i}: FAILED | n = {n}")
                print(f"  Expected: {expected_output}")
                print(f"  Actual:   {actual}")

        except Exception as e:
            print(f"Test {i}: ERROR | n = {n}")
            print(f"  {type(e).__name__}: {e}")

    print("-" * 45)
    print(f"Passed: {passed}/{len(test_cases)}")
    print("-" * 45)

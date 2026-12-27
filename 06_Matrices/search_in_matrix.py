class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        row = len(matrix)
        if len(matrix) == 0:
            return False 

        col = len(matrix[0])
        for i in range(0, row):
            for j in range(0, col):
                if target == matrix[i][j]:
                    return True

        return False


# ================= TEST CASES =================

tests = [
    ([[1, 2], [3, 4]], 3, True),
    ([[1, 2], [3, 4]], 5, False),
    ([[1]], 1, True),
    ([[1]], 0, False),
    ([[0]], 0, True),
    ([[-5]], -5, True),
    ([[1, 2, 3]], 3, True),
    ([[1, 2, 3]], 4, False),
    ([[1], [2], [3]], 2, True),
    ([[1], [2], [3]], 5, False),

    ([[1, 4, 7], [3, 8, 2], [9, 5, 6]], 8, True),
    ([[1, 4, 7], [3, 8, 2], [9, 5, 6]], 10, False),
    ([[0, 0], [0, 0]], 0, True),
    ([[0, 0], [0, 0]], 1, False),
    ([[-1, -2], [-3, -4]], -3, True),
    ([], 1, False),
    ([[]], 0, False),
    ([[], []], 2, False),
    ([[-1, -2], [-3, -4]], 3, False),
    ([[5, 5], [5, 5]], 5, True),

    ([[5, 5], [5, 5]], 6, False),
    ([[9, 8], [7, 6]], 9, True),
    ([[9, 8], [7, 6]], 6, True),
    ([[1, 2, 3], [4, 5, 6]], 5, True),
    ([[1, 2, 3], [4, 5, 6]], 7, False),
    ([[1, 2], [3, 4], [5, 6]], 6, True),
    ([[1, 2], [3, 4], [5, 6]], -1, False),
    ([[0, -1], [2, -3]], -1, True),
    ([[0, -1], [2, -3]], 0, True),
    ([[1000000, -1000000]], -1000000, True),

    ([[1000000, -1000000]], 999999, False),
    ([[3, 1, 4, 2]], 4, True),
    ([[3], [1], [4], [2]], 4, True),
    ([[2, 4], [6, 8]], 7, False),
    ([[7, 2], [3, 7]], 7, True),
    ([[1, 0], [0, 1]], 0, True),
    ([[1, 0], [0, 1]], 2, False),
    ([[0] * 100 for _ in range(100)], 1, False),
    ([[7] * 100 for _ in range(100)], 7, True),
    ([[0] * 100 for _ in range(99)] + [[0] * 99 + [9]], 9, True),
]


solution = Solution()
passed = 0

for index, (matrix, target, expected) in enumerate(tests, 1):
    try:
        actual = solution.searchMatrix(matrix, target)

        if type(actual) is bool and actual == expected:
            print(f"Test {index}: PASS")
            passed += 1
        else:
            print(f"Test {index}: FAIL")
            print(f"  Matrix: {matrix}")
            print(f"  Target: {target}")
            print(f"  Expected: {expected}")
            print(f"  Actual: {actual}")

    except Exception as e:
        print(f"Test {index}: ERROR")
        print(f"  {type(e).__name__}: {e}")

print("=" * 45)
print(f"RESULT: {passed}/{len(tests)} tests passed")
print("=" * 45)

class Solution:
    def columnWiseSum(self, matrix: list[list[int]]) -> list[int]:
        row = len(matrix)
        if row == 0:
            return []
        col = len(matrix[0])
        result = []
        for j in range(0, col):
            summ = 0
            for i in range(0, row):
                summ += matrix[i][j]
            result.append(summ)

        return result


# ================= TEST CASES =================

tests = [
    # Basic cases
    ([[1, 2], [3, 4]], [4, 6]),
    ([[1]], [1]),
    ([[0]], [0]),
    ([[-5]], [-5]),
    ([[1, 2, 3]], [1, 2, 3]),
    ([[1], [2], [3]], [6]),
    ([[1, 2, 3], [4, 5, 6]], [5, 7, 9]),
    ([[1, 2], [3, 4], [5, 6]], [9, 12]),
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [12, 15, 18]),
    ([[10, 20], [30, 40]], [40, 60]),

    # Negative numbers and zeros
    ([[-1, -2], [-3, -4]], [-4, -6]),
    ([[1, -2], [-3, 4]], [-2, 2]),
    ([[0, 0], [0, 0]], [0, 0]),
    ([[0, 1], [2, 0]], [2, 1]),
    ([[5, -5], [-5, 5]], [0, 0]),
    ([], []),
    ([[]], []),
    ([[], [], []], []),
    ([[0, 0, 0]], [0, 0, 0]),
    ([[-1], [-2], [-3]], [-6]),

    # Rectangular matrices
    ([[1, 2, 3, 4], [5, 6, 7, 8]], [6, 8, 10, 12]),
    ([[1, 2], [3, 4], [5, 6], [7, 8]], [16, 20]),
    ([[2, 2, 2], [2, 2, 2]], [4, 4, 4]),
    ([[1, 0, 1], [0, 1, 0]], [1, 1, 1]),
    ([[10, 0, -10], [-10, 0, 10]], [0, 0, 0]),
    ([[100, 200], [300, 400]], [400, 600]),
    ([[7, 8, 9], [1, 2, 3]], [8, 10, 12]),
    ([[1, 1], [1, 1], [1, 1]], [3, 3]),
    ([[9], [8], [7], [6]], [30]),
    ([[5, 4, 3, 2, 1]], [5, 4, 3, 2, 1]),

    # Additional edge cases
    ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [1, 1, 1]),
    ([[0, 0], [0, 5], [0, 0]], [0, 5]),
    ([[1000000, -1000000], [1000000, -1000000]],
     [2000000, -2000000]),
    ([[-10, 20, -30], [40, -50, 60]], [30, -30, 30]),
    ([[3, 7], [8, 2], [4, 6]], [15, 15]),

    # Stress tests
    ([[1] * 100 for _ in range(100)], [100] * 100),
    ([[0] * 100 for _ in range(100)], [0] * 100),
    ([[2] * 50 for _ in range(200)], [400] * 50),
    ([[-3] * 200 for _ in range(50)], [-150] * 200),
    ([[1, -1] for _ in range(1000)], [1000, -1000]),
]


# ================= TEST RUNNER =================

solution = Solution()
passed = 0

for test_no, (matrix, expected) in enumerate(tests, 1):
    try:
        actual = solution.columnWiseSum(matrix)

        if actual == expected:
            passed += 1
            print(f"Test {test_no}: PASS")
        else:
            print(f"Test {test_no}: FAIL")
            print(f"  Matrix: {str(matrix)[:150]}")
            print(f"  Expected: {str(expected)[:150]}")
            print(f"  Actual: {str(actual)[:150]}")

    except Exception as e:
        print(f"Test {test_no}: ERROR")
        print(f"  {type(e).__name__}: {e}")

print("=" * 45)
print(f"RESULT: {passed}/{len(tests)} tests passed")
print("=" * 45)

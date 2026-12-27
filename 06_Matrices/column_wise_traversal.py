
class Solution:
    def columnWiseTraversal(self, matrix: list[list[int]]) -> list[int]:
        row = len(matrix)
        result = []
        if row == 0:
            return []
        col = len(matrix[0])
        for j in range(0, col):
            for i in range(0, row):
                result.append(matrix[i] [j])

        return result


# ==================== TEST CASES ====================

tests = [
    ([[1, 2], [3, 4]], [1, 3, 2, 4]),
    ([[1]], [1]),
    ([[0]], [0]),
    ([[-5]], [-5]),
    ([[1, 2, 3]], [1, 2, 3]),
    ([[1], [2], [3]], [1, 2, 3]),
    ([[1, 2, 3], [4, 5, 6]], [1, 4, 2, 5, 3, 6]),
    ([[1, 2], [3, 4], [5, 6]], [1, 3, 5, 2, 4, 6]),
    ([[0, 0], [0, 0]], [0, 0, 0, 0]),
    ([[-1, -2], [-3, -4]], [-1, -3, -2, -4]),

    ([[1, -1], [2, -2]], [1, 2, -1, -2]),
    ([[5, 5], [5, 5]], [5, 5, 5, 5]),
    ([[9, 8], [7, 6]], [9, 7, 8, 6]),
    ([[10, 20, 30, 40]], [10, 20, 30, 40]),
    ([[10], [20], [30], [40]], [10, 20, 30, 40]),
    ([], []),
    ([[]], []),
    ([[], []], []),
    ([[1000000, -1000000]], [1000000, -1000000]),
    ([[0, 1], [1, 0]], [0, 1, 1, 0]),

    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]],
     [1, 4, 7, 2, 5, 8, 3, 6, 9]),

    ([[9, 8, 7], [6, 5, 4], [3, 2, 1]],
     [9, 6, 3, 8, 5, 2, 7, 4, 1]),

    ([[1, 0, 1], [0, 1, 0]], [1, 0, 0, 1, 1, 0]),
    ([[2, 4], [6, 8], [10, 12]], [2, 6, 10, 4, 8, 12]),
    ([[3, 1], [4, 2]], [3, 4, 1, 2]),
    ([[11, 22], [33, 44]], [11, 33, 22, 44]),
    ([[0, -1, 2], [-3, 4, 0]], [0, -3, -1, 4, 2, 0]),
    ([[7, 7, 7]], [7, 7, 7]),
    ([[7], [7], [7]], [7, 7, 7]),
    ([[1, 2, 3, 4], [5, 6, 7, 8]],
     [1, 5, 2, 6, 3, 7, 4, 8]),

    ([[1, 2], [3, 4], [5, 6], [7, 8]],
     [1, 3, 5, 7, 2, 4, 6, 8]),

    ([[99, 0], [-99, 50]], [99, -99, 0, 50]),
    ([[3, 2, 1]], [3, 2, 1]),
    ([[3], [2], [1]], [3, 2, 1]),
    ([[1, 1, 2], [2, 3, 3]], [1, 2, 1, 3, 2, 3]),

    # Stress tests
    ([[0] * 100], [0] * 100),
    ([[1] for _ in range(100)], [1] * 100),
    ([[5] * 20 for _ in range(20)], [5] * 400),
    ([[-3] * 50 for _ in range(50)], [-3] * 2500),
    ([[8] * 100 for _ in range(100)], [8] * 10000),
]


# ==================== TEST RUNNER ====================

solution = Solution()
passed = 0

for index, (matrix, expected) in enumerate(tests, 1):
    original = [row.copy() for row in matrix]

    try:
        actual = solution.columnWiseTraversal(matrix)

        if actual == expected and matrix == original:
            passed += 1
            print(f"Test {index}: PASS")
        else:
            print(f"Test {index}: FAIL")
            print(f"  Input:    {str(original)[:150]}")
            print(f"  Expected: {str(expected)[:150]}")
            print(f"  Actual:   {str(actual)[:150]}")

            if matrix != original:
                print("  Error: Original matrix modified")

    except Exception as error:
        print(f"Test {index}: ERROR - {error}")

print("=" * 45)
print(f"RESULT: {passed}/{len(tests)} tests passed")
print("=" * 45)

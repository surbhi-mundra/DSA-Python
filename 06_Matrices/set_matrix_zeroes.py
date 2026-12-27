class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        row = len(matrix)
        col = len(matrix[0])

        for i in range(0, row):
            for j in range(0, col):
                if matrix[i][j] == 0:
                    self.markInf(matrix, i, j) 


        for i in range(0, row):
            for j in range(0, col):
                if matrix[i][j] == float('inf'):
                    matrix[i][j] = 0
                            
        
    def markInf (self, matrix, r, c):
        # r = len(matrix)
        # c = len(matrix[0])

        for i in range(0, len(matrix)):
            if matrix [i][c] != 0:
                matrix [i][c] = float('inf')

        for j in range(0, len(matrix[0])):
                    if matrix [r][j] != 0:
                        matrix [r][j] = float('inf')



# ================= TEST CASES =================

tests = [
    # Basic cases
    ([[1, 1, 1], [1, 0, 1], [1, 1, 1]],
     [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),

    ([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]],
     [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]),

    ([[1]], [[1]]),
    ([[0]], [[0]]),
    ([[-5]], [[-5]]),
    ([[1, 2], [3, 4]], [[1, 2], [3, 4]]),
    ([[0, 0], [0, 0]], [[0, 0], [0, 0]]),
    ([[0, 2], [3, 4]], [[0, 0], [0, 4]]),
    ([[1, 0], [3, 4]], [[0, 0], [3, 0]]),
    ([[1, 2], [0, 4]], [[0, 2], [0, 0]]),

    # Single rows and columns
    ([[1, 2, 0, 4]], [[0, 0, 0, 0]]),
    ([[1, 2, 3, 4]], [[1, 2, 3, 4]]),
    ([[1], [0], [3]], [[0], [0], [0]]),
    ([[1], [2], [3]], [[1], [2], [3]]),
    ([[0, 1]], [[0, 0]]),
    ([[1], [0]], [[0], [0]]),

    # Rectangular matrices
    ([[1, 2, 3], [4, 0, 6]],
     [[1, 0, 3], [0, 0, 0]]),

    ([[1, 0, 3], [4, 5, 6]],
     [[0, 0, 0], [4, 0, 6]]),

    ([[1, 2], [3, 0], [5, 6]],
     [[1, 0], [0, 0], [5, 0]]),

    ([[0, 2], [3, 4], [5, 6]],
     [[0, 0], [0, 4], [0, 6]]),

    ([[1, 2, 3, 4], [5, 6, 0, 8]],
     [[1, 2, 0, 4], [0, 0, 0, 0]]),

    ([[1, 2], [3, 4], [5, 6], [0, 8]],
     [[0, 2], [0, 4], [0, 6], [0, 0]]),

    # Multiple zeros
    ([[0, 2], [3, 0]],
     [[0, 0], [0, 0]]),

    ([[1, 0, 3], [4, 5, 6], [7, 0, 9]],
     [[0, 0, 0], [4, 0, 6], [0, 0, 0]]),

    ([[1, 2, 3], [0, 5, 0], [7, 8, 9]],
     [[0, 2, 0], [0, 0, 0], [0, 8, 0]]),

    ([[0, 2, 3], [4, 5, 6], [7, 8, 0]],
     [[0, 0, 0], [0, 5, 0], [0, 0, 0]]),

    ([[1, 0, 3], [4, 5, 6], [0, 8, 9]],
     [[0, 0, 0], [0, 0, 6], [0, 0, 0]]),

    ([[0, 0, 0], [4, 5, 6], [7, 8, 9]],
     [[0, 0, 0], [0, 0, 0], [0, 0, 0]]),

    ([[0, 2, 3], [0, 5, 6], [0, 8, 9]],
     [[0, 0, 0], [0, 0, 0], [0, 0, 0]]),

    ([[1, 2, 3], [4, 5, 6], [7, 8, 0]],
     [[1, 2, 0], [4, 5, 0], [0, 0, 0]]),

    # Negative numbers and extreme values
    ([[-1, -2], [-3, -4]],
     [[-1, -2], [-3, -4]]),

    ([[-1, 0], [-3, -4]],
     [[0, 0], [-3, 0]]),

    ([[0, -2, 3], [4, -5, 6]],
     [[0, 0, 0], [0, -5, 6]]),

    ([[-2147483648, 0], [2147483647, -1]],
     [[0, 0], [2147483647, 0]]),

    ([[1, -1, 2], [-1, 3, -1]],
     [[1, -1, 2], [-1, 3, -1]]),

    # Stress tests
    ([[1] * 100 for _ in range(100)],
     [[1] * 100 for _ in range(100)]),

    ([[0] * 100 for _ in range(100)],
     [[0] * 100 for _ in range(100)]),

    ([[0] + [1] * 99],
     [[0] * 100]),

    ([[0]] + [[1] for _ in range(199)],
     [[0] for _ in range(200)]),

    ([[0] * 100] + [[1] * 100 for _ in range(99)],
     [[0] * 100 for _ in range(100)]),
]


# ================= TEST RUNNER =================

solution = Solution()
passed = 0

for test_no, (original, expected) in enumerate(tests, 1):
    matrix = [row[:] for row in original]

    try:
        returned = solution.setZeroes(matrix)

        if matrix == expected and returned is None:
            passed += 1
            print(f"Test {test_no}: PASS")
        else:
            print(f"Test {test_no}: FAIL")
            print(f"  Input:    {str(original)[:200]}")
            print(f"  Expected: {str(expected)[:200]}")
            print(f"  Actual:   {str(matrix)[:200]}")
            print(f"  Returned: {str(returned)[:100]}")

    except Exception as e:
        print(f"Test {test_no}: ERROR")
        print(f"  {type(e).__name__}: {e}")

print("=" * 45)
print(f"RESULT: {passed}/{len(tests)} tests passed")
print("=" * 45)

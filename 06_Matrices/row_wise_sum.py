class Solution:
    def rowWiseSum(self, matrix: list[list[int]]) -> list[int]:
        row = len(matrix)

        if row == 0:
            return []
        
        col = len(matrix[0])
        sum_arr = []

        for i in range(0, row):
            summ = 0    
            for j in range(0, col):
                summ += matrix[i][j]
            sum_arr.append(summ)
                
        return sum_arr

            


# ================= TEST CASES =================

tests = [
    ([[1, 2], [3, 4]], [3, 7]),
    ([[1]], [1]),
    ([[0]], [0]),
    ([[-5]], [-5]),
    ([[1, 2, 3]], [6]),
    ([[1], [2], [3]], [1, 2, 3]),
    ([[1, 2, 3], [4, 5, 6]], [6, 15]),
    ([[1, 2], [3, 4], [5, 6]], [3, 7, 11]),
    ([[0, 0], [0, 0]], [0, 0]),
    ([[-1, -2], [-3, -4]], [-3, -7]),

    ([[1, -1], [2, -2]], [0, 0]),
    ([[5, 5], [5, 5]], [10, 10]),
    ([[10, 20], [30, 40]], [30, 70]),
    ([[1, 0, 1], [0, 1, 0]], [2, 1]),
    ([[100, -100, 50]], [50]),
    ([], []),
    ([[]], [0]),
    ([[], []], [0, 0]),
    ([[9, 8, 7], [6, 5, 4]], [24, 15]),
    ([[2, 4, 6], [1, 3, 5]], [12, 9]),

    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [6, 15, 24]),
    ([[-10, 5], [10, -5]], [-5, 5]),
    ([[1000000, 1000000]], [2000000]),
    ([[-1000000, -1000000]], [-2000000]),
    ([[1, 2, 3, 4, 5]], [15]),
    ([[1], [0], [-1], [5]], [1, 0, -1, 5]),
    ([[7, 7, 7], [3, 3, 3]], [21, 9]),
    ([[0, 0, 5], [0, 0, -5]], [5, -5]),
    ([[2, -3, 4], [-5, 6, -7]], [3, -6]),
    ([[10, 0], [0, 20], [30, 0]], [10, 20, 30]),

    ([[4, 3, 2, 1], [1, 2, 3, 4]], [10, 10]),
    ([[8, -8, 8, -8]], [0]),
    ([[3, 6, 9], [2, 4, 6]], [18, 12]),
    ([[11, 22], [33, 44]], [33, 77]),
    ([[0], [0], [0]], [0, 0, 0]),
    ([[1, -2, 3, -4]], [-2]),
    ([[9, 9, 9], [-9, -9, -9]], [27, -27]),
    ([[1] * 100], [100]),
    ([[2] * 100 for _ in range(100)], [200] * 100),
    ([[0] * 100 for _ in range(100)], [0] * 100),
]


solution = Solution()
passed = 0

for index, (matrix, expected) in enumerate(tests, 1):
    try:
        actual = solution.rowWiseSum(matrix)

        if actual == expected:
            print(f"Test {index}: PASS")
            passed += 1
        else:
            print(f"Test {index}: FAIL")
            print(f"  Matrix: {matrix}")
            print(f"  Expected: {expected}")
            print(f"  Actual: {actual}")

    except Exception as e:
        print(f"Test {index}: ERROR")
        print(f"  {type(e).__name__}: {e}")

print("=" * 45)
print(f"RESULT: {passed}/{len(tests)} tests passed")
print("=" * 45)
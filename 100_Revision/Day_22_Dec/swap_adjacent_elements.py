
class Solution:
    def swapAdjacent(self, nums: list[int]) -> None:
        i = 0
        j = 1
        while i < len(nums) and j < len(nums):
            nums[i], nums[j] = nums[j], nums[i]
            i += 2
            j += 2


# ==========================================
# TEST CASES — DO NOT MODIFY
# ==========================================

test_cases = [
    # Basic cases
    ([1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5]),
    ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
    ([7], [7]),
    ([1, 2], [2, 1]),
    ([2, 1], [1, 2]),
    ([1, 2, 3], [2, 1, 3]),
    ([1, 2, 3, 4], [2, 1, 4, 3]),
    ([4, 3, 2, 1], [3, 4, 1, 2]),
    ([10, 20, 30], [20, 10, 30]),
    ([10, 20, 30, 40], [20, 10, 40, 30]),

    # Edge cases
    ([], []),
    ([0], [0]),
    ([-1], [-1]),
    ([0, 0], [0, 0]),
    ([0, 1], [1, 0]),
    ([1, 0], [0, 1]),
    ([-1, -2], [-2, -1]),
    ([-1, 1], [1, -1]),
    ([-100000, 100000], [100000, -100000]),
    ([0, 1, 0], [1, 0, 0]),

    # Repeated elements
    ([5, 5, 5, 5], [5, 5, 5, 5]),
    ([1, 1, 2, 2], [1, 1, 2, 2]),
    ([1, 2, 1, 2], [2, 1, 2, 1]),
    ([1, 1, 2], [1, 1, 2]),
    ([1, 2, 2], [2, 1, 2]),
    ([0, 0, 1, 1, 0], [0, 0, 1, 1, 0]),
    ([3, 3, 4, 5], [3, 3, 5, 4]),
    ([7, 8, 7, 8, 7], [8, 7, 8, 7, 7]),

    # Mixed values and boundary conditions
    ([-5, -4, -3, -2, -1], [-4, -5, -2, -3, -1]),
    ([-1, 0, 1, 2], [0, -1, 2, 1]),
    ([10, -10, 20, -20], [-10, 10, -20, 20]),
    ([100, 0, -100], [0, 100, -100]),
    ([9, 1, 8, 2, 7, 3], [1, 9, 2, 8, 3, 7]),
    ([5, 1, 9, 3, 7], [1, 5, 3, 9, 7]),
    ([0, 0, 0, 1], [0, 0, 1, 0]),

    # Larger cases
    ([1, 2] * 50, [2, 1] * 50),
    ([1, 2] * 50 + [3], [2, 1] * 50 + [3]),
    ([5] * 1000, [5] * 1000),
    ([0, 1] * 500, [1, 0] * 500),
    ([10, -10] * 500 + [7], [-10, 10] * 500 + [7]),
]


solution = Solution()
passed = 0

for index, (case, expected) in enumerate(test_cases, 1):
    nums = case.copy()

    try:
        result = solution.swapAdjacent(nums)

        if nums == expected and result is None:
            print(f"Test {index:02}: PASS")
            passed += 1
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Original: {case}")
            print(f"  Expected: {expected}")
            print(f"  Modified: {nums}")
            print(f"  Returned: {result}")
            print("  Expected return: None")

    except Exception as error:
        print(f"Test {index:02}: ERROR")
        print(f"  {type(error).__name__}: {error}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} passed")
print("=" * 40)

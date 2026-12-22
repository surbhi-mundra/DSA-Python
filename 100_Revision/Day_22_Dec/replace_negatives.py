
class Solution:
    def replaceNegatives(self, nums: list[int]) -> None:
        i = 0
        while i < len(nums):
            if nums[i] < 0:
                nums[i] = 0
                i += 1
            else:
                i += 1


# ==========================================
# TEST CASES — DO NOT MODIFY
# ==========================================

test_cases = [
    # Basic cases
    ([-1, 2, -3, 4, -5], [0, 2, 0, 4, 0]),
    ([-5, -4, -3], [0, 0, 0]),
    ([1, 2, 0, 3], [1, 2, 0, 3]),
    ([-1, 1], [0, 1]),
    ([1, -1], [1, 0]),
    ([-1, -2], [0, 0]),
    ([1, 2], [1, 2]),
    ([-10, 20, -30], [0, 20, 0]),
    ([10, -20, 30], [10, 0, 30]),
    ([-1, 0, 1], [0, 0, 1]),

    # Edge cases
    ([], []),
    ([0], [0]),
    ([-1], [0]),
    ([1], [1]),
    ([-100000], [0]),
    ([100000], [100000]),
    ([0, 0], [0, 0]),
    ([-1, 0], [0, 0]),
    ([0, -1], [0, 0]),
    ([-100000, 100000], [0, 100000]),

    # Repeated elements
    ([-5, -5, -5], [0, 0, 0]),
    ([5, 5, 5], [5, 5, 5]),
    ([-1, 1, -1, 1], [0, 1, 0, 1]),
    ([0, -1, 0, -1], [0, 0, 0, 0]),
    ([-2, -2, 2, 2], [0, 0, 2, 2]),
    ([3, 3, -3, -3], [3, 3, 0, 0]),
    ([0, 0, 0, 0], [0, 0, 0, 0]),
    ([-7, 7, -7, 7, -7], [0, 7, 0, 7, 0]),

    # Traversal and boundary cases
    ([-1, 2, 3, 4], [0, 2, 3, 4]),
    ([1, 2, 3, -4], [1, 2, 3, 0]),
    ([1, -2, 3, 4], [1, 0, 3, 4]),
    ([-1, 2, 3, -4], [0, 2, 3, 0]),
    ([10, -10, 20, -20], [10, 0, 20, 0]),
    ([-9, -8, 7, 6, -5], [0, 0, 7, 6, 0]),
    ([0, -100, 100, 0], [0, 0, 100, 0]),

    # Larger cases
    ([-1] * 100, [0] * 100),
    ([1] * 100, [1] * 100),
    ([-1, 1] * 500, [0, 1] * 500),
    (list(range(-100, 0)), [0] * 100),
    (list(range(-50, 51)), [0] * 50 + list(range(51))),
]


solution = Solution()
passed = 0

for index, (case, expected) in enumerate(test_cases, 1):
    nums = case.copy()

    try:
        result = solution.replaceNegatives(nums)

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

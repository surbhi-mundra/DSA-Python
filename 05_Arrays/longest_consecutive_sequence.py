
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        sett = set(nums)
        max_count = 0
        for i in sett:
            if i - 1 not in sett:
                count = 0
                while i + count in sett:
                    count += 1
                max_count = max(max_count, count)

        return max_count

        




# ==========================================
# AUTOMATED TEST CASES
# ==========================================

test_cases = [
    # Basic cases
    ([100, 4, 200, 1, 3, 2], 4),
    ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
    ([1, 0, 1, 2], 3),
    ([1, 2, 3, 4, 5], 5),
    ([5, 4, 3, 2, 1], 5),

    # Empty and single-element arrays
    ([], 0),
    ([1], 1),
    ([0], 1),
    ([-5], 1),
    ([1000000000], 1),

    # Duplicates
    ([1, 1, 1, 1], 1),
    ([1, 2, 2, 3], 3),
    ([4, 4, 5, 5, 6, 6], 3),
    ([0, 0, 0, 0], 1),
    ([1, 1, 2, 2, 3, 3, 4, 4], 4),

    # Negative integers
    ([-1, -2, -3, -4], 4),
    ([-5, -3, -4, -1], 3),
    ([-10, -9, -8, -2, -1], 3),
    ([-3, -3, -2, -1], 3),
    ([-100, -50, -1], 1),

    # Sequences crossing zero
    ([-2, -1, 0, 1, 2], 5),
    ([3, -1, 0, 2, -2, 1], 6),
    ([-1, 1], 1),
    ([0, -1, 1, -2, 2, 0], 5),
    ([-5, -4, 0, 1, 2], 3),

    # Disconnected sequences
    ([10, 20, 30, 40], 1),
    ([1, 2, 10, 11, 12], 3),
    ([100, 101, 1, 2, 3, 4], 4),
    ([1, 2, 3, 7, 8, 9], 3),
    ([50, 51, 52, 53, 1, 2], 4),

    # Unsorted and tricky cases
    ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),
    ([2, 6, 1, 9, 4, 5, 3], 6),
    ([8, 2, 4, 6, 1, 3, 5, 7], 8),
    ([10, 5, 12, 3, 55, 11, 4], 3),
    ([1, 3, 5, 7, 9, 2, 4, 6, 8], 9),

    # Boundary and stress cases
    ([-1000000000, -999999999, 1000000000], 2),
    ([999999998, 1000000000, 999999999], 3),
    (list(range(10000)), 10000),
    ([7] * 100000, 1),
    (list(range(99999, -1, -1)), 100000),
]


if __name__ == "__main__":
    solution = Solution()
    passed = 0

    for index, (nums, expected) in enumerate(test_cases, 1):
        try:
            result = solution.longestConsecutive(nums.copy())

            if result == expected:
                print(f"Test {index}: PASS")
                passed += 1
            else:
                print(f"Test {index}: FAIL")
                print(f"  Input:    {nums[:20]}")
                print(f"  Expected: {expected}")
                print(f"  Got:      {result}")

        except Exception as error:
            print(f"Test {index}: ERROR")
            print(f"  {type(error).__name__}: {error}")

    print("\n" + "=" * 45)
    print(f"RESULT: {passed}/{len(test_cases)} tests passed")
    print("=" * 45)

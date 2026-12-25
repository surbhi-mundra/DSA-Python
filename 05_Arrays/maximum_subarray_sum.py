
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        max_i = float('-inf')
        total = 0
        i = 0
        while i < n:
            total += nums[i]
            max_i = max(total, max_i)
            if total < 0:
                total = 0
            i += 1

        return max_i




# ==================== TEST CASES ====================

test_cases = [
    ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
    ([1], 1),
    ([5, 4, -1, 7, 8], 23),
    ([-5, -2, -8, -3], -2),
    ([-1], -1),
    ([0], 0),
    ([1, 2, 3, 4], 10),
    ([-1, -2, -3, -4], -1),
    ([0, 0, 0], 0),
    ([2, -1, 2], 3),

    ([-2, 1], 1),
    ([1, -2], 1),
    ([-2, -1], -1),
    ([4, -1, 2, 1], 6),
    ([1, -3, 5, -2, 9, -8], 12),
    ([10, -20, 30], 30),
    ([3, -2, 5, -1], 6),
    ([-10, 2, 3, -1, 4, -20], 8),
    ([1, -1, 1, -1, 1], 1),
    ([0, -1, 0, -2, 0], 0),

    ([8, -19, 5, -4, 20], 21),
    ([2, 3, -10, 4, 5], 9),
    ([4, 5, -10, 2, 3], 9),
    ([-3, 4, -1, 2, -6, 3], 5),
    ([6, -2, -3, 7, -1], 8),
    ([1, 2, -1, 2, 3], 7),
    ([-5, 10, -3, 4, -20], 11),
    ([100, -1, -1, -1, 100], 197),
    ([-100, 1, 2, 3, -100], 6),
    ([7, -7, 7, -7, 7], 7),

    ([1] * 100, 100),
    ([-1] * 100, -1),
    ([0] * 100, 0),
    ([1, -1] * 100, 1),
    ([-100] * 100 + [50], 50),
    ([50] + [-100] * 100, 50),
    ([10000] * 100000, 1000000000),
    ([-10000] * 100000, -10000),
    ([0] * 100000, 0),
    ([1] * 49999 + [-10000] + [1] * 50000, 89999),
]


# ==================== TEST RUNNER ====================

solution = Solution()
passed = 0

for i, (nums, expected) in enumerate(test_cases, 1):
    try:
        result = solution.maxSubArray(nums.copy())

        if result == expected:
            passed += 1
            print(f"Test {i}: PASS")
        else:
            print(f"Test {i}: FAIL")
            print(f"  Input: {nums[:30]}")
            print(f"  Expected: {expected}")
            print(f"  Got: {result}")

    except Exception as e:
        print(f"Test {i}: ERROR - {e}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} tests passed")
print("=" * 40)


class Solution:
    def largestElement(self, nums: list[int]) -> int:
        k = float('-inf')
        i = 0

        while i < len(nums):
            if k < nums[i]:
                k = nums[i]

            # elif k > nums[i]:
            #     i += 1

            i += 1

        return k


# ========================================
# AUTOMATED TEST CASES
# ========================================

test_cases = [
    ([3, 5, 1, 8, 2], 8),
    ([1, 2, 3, 4, 5], 5),
    ([5, 4, 3, 2, 1], 5),
    ([7], 7),
    ([0], 0),
    ([-7], -7),
    ([4, 4, 4, 4], 4),
    ([0, 0, 0], 0),
    ([-10, -3, -7], -3),
    ([-1, -2, -3, -4], -1),

    ([-5, 0, 5], 5),
    ([-5, -2, 0], 0),
    ([100, 1, 2, 3], 100),
    ([1, 2, 3, 100], 100),
    ([1, 100, 2, 3], 100),
    ([10, 10, 5, 10], 10),
    ([2, 1], 2),
    ([1, 2], 2),
    ([-2, -1], -1),
    ([-1, -2], -1),

    ([0, -1], 0),
    ([-1, 0], 0),
    ([100000, -100000], 100000),
    ([-100000, -99999], -99999),
    ([8, 3, 9, 2, 7, 6], 9),
    ([2, 4, 6, 8, 10], 10),
    ([11, 9, 7, 5, 3], 11),
    ([1, 9, 1, 9, 1], 9),
    ([-8, -4, -6, -2, -9], -2),
    ([0, 0, 1, 0, 0], 1),

    ([50, -50, 50, -50], 50),
    ([3, 3, 3, 4, 3], 4),
    ([-100, -100, -100], -100),
    ([999999, 1000000, -1000000], 1000000),
    ([10, 20, 30, 25, 15], 30),
    (list(range(1000)), 999),
    (list(range(1000, 0, -1)), 1000),
    ([-5] * 1000, -5),
    ([1] * 999 + [100], 100),
    ([-10] * 500 + [-1] + [-10] * 499, -1),
]


solution = Solution()
passed = 0

for i, (nums, expected) in enumerate(test_cases, 1):
    original = nums.copy()
    result = solution.largestElement(nums)

    if result == expected and nums == original:
        print(f"Test {i:02}: PASS")
        passed += 1
    else:
        print(f"Test {i:02}: FAIL")
        print(f"  Input:    {original}")
        print(f"  Expected: {expected}")
        print(f"  Received: {result}")

        if nums != original:
            print("  Error: Original array was modified.")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} passed")
print("=" * 40)

class Solution:
        


    def secondLargest(self, nums: list[int]) -> int:
        k = float('-inf')
        k_before = float('-inf')
        i = 0
        if len(nums) <= 1:
            return -1
        
        while i < len(nums):
            if nums[i] > k:
                
                k_before = k
                k = nums[i]

            elif nums[i] < k and nums[i] > k_before:
                k_before = nums[i]

            i += 1

        if k_before == float ('-inf'):
            k_before = -1


        return k_before




# ========================================
# AUTOMATED TEST CASES
# ========================================

test_cases = [
    ([3, 5, 1, 8, 2], 5),
    ([1, 2, 3, 4, 5], 4),
    ([5, 4, 3, 2, 1], 4),
    ([10, 10, 8, 5], 8),
    ([7, 7, 7], -1),
    ([5], -1),
    ([0], -1),
    ([-5], -1),
    ([1, 2], 1),
    ([2, 1], 1),

    ([2, 2], -1),
    ([0, 0, 0], -1),
    ([-10, -3, -7], -7),
    ([-1, -2, -3, -4], -2),
    ([-5, 0, 5], 0),
    ([-5, -2, 0], -2),
    ([100, 1, 2, 3], 3),
    ([1, 2, 3, 100], 3),
    ([1, 100, 2, 3], 3),
    ([10, 10, 5, 10], 5),

    ([0, -2], -2),
    ([-2, 0], -2),
    ([100000, -100000], -100000),
    ([-100000, -99999], -100000),
    ([8, 3, 9, 2, 7, 6], 8),
    ([2, 4, 6, 8, 10], 8),
    ([11, 9, 7, 5, 3], 9),
    ([1, 9, 1, 9, 1], 1),
    ([-8, -4, -6, -2, -9], -4),
    ([0, 0, 1, 0, 0], 0),

    ([50, -50, 50, -50], -50),
    ([3, 3, 3, 4, 3], 3),
    ([-100, -100, -100], -1),
    ([999999, 1000000, -1000000], 999999),
    ([10, 20, 30, 25, 15], 25),
    (list(range(1000)), 998),
    (list(range(1000, 0, -1)), 999),
    ([-5] * 1000, -1),
    ([1] * 999 + [100], 1),
    ([-10] * 500 + [-1] + [-10] * 499, -10),
]

solution = Solution()
passed = 0

for i, (nums, expected) in enumerate(test_cases, 1):
    original = nums.copy()
    result = solution.secondLargest(nums)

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

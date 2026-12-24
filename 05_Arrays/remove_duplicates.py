
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 0
        j = 1
        while j < len(nums):
            if nums[i] != nums[j]:
                
                i += 1
                nums[i], nums[j] = nums[j], nums[i]
            
            j += 1


        return i + 1















# approach 2

        # freq={}
        # i = 0

        # while i < len(nums):
        #     if nums[i] in freq:
        #         nums.remove(nums[i])
        #     else:
        #         freq[nums[i]] = 1

        #         i += 1

        # return len(nums)    

# ========================================
# AUTOMATED TEST CASES
# ========================================

test_cases = [
    ([1, 1, 2], [1, 2]),
    ([0, 0, 1, 1, 2, 2, 3], [0, 1, 2, 3]),
    ([5, 5, 5], [5]),
    ([1, 2, 3], [1, 2, 3]),
    ([7], [7]),
    ([0], [0]),
    ([-5], [-5]),
    ([1, 1], [1]),
    ([1, 2], [1, 2]),
    ([0, 0, 0], [0]),

    ([-3, -3, -1, 0, 0], [-3, -1, 0]),
    ([-5, -4, -3, -2, -1], [-5, -4, -3, -2, -1]),
    ([-2, -2, -1, -1], [-2, -1]),
    ([-1, 0, 0, 1], [-1, 0, 1]),
    ([1, 1, 1, 2], [1, 2]),
    ([1, 2, 2, 2], [1, 2]),
    ([1, 1, 2, 3, 3], [1, 2, 3]),
    ([1, 2, 2, 3], [1, 2, 3]),
    ([1, 1, 2, 2, 3, 3], [1, 2, 3]),
    ([2, 2, 2, 3, 3, 4], [2, 3, 4]),

    ([-100, -100, 100, 100], [-100, 100]),
    ([-100, 100], [-100, 100]),
    ([-1, -1, 0, 0, 1, 1], [-1, 0, 1]),
    ([0, 1, 1, 1, 2, 3, 3], [0, 1, 2, 3]),
    ([2, 4, 6, 8, 10], [2, 4, 6, 8, 10]),
    ([2, 2, 4, 4, 6, 6], [2, 4, 6]),
    ([1, 1, 1, 1, 1, 2], [1, 2]),
    ([1, 2, 2, 2, 2, 2], [1, 2]),
    ([-10, -10, -10], [-10]),
    ([0, 0, 0, 1, 1, 1], [0, 1]),

    ([1, 1, 3, 3, 5, 5, 7, 7], [1, 3, 5, 7]),
    ([-5, -5, -3, -3, -1, -1], [-5, -3, -1]),
    ([1, 2, 3, 4, 4, 4], [1, 2, 3, 4]),
    ([1, 1, 1, 2, 3, 4], [1, 2, 3, 4]),
    ([1, 1, 2, 2, 2, 3, 4, 4], [1, 2, 3, 4]),
    ([5] * 1000, [5]),
    (list(range(-100, 101)), list(range(-100, 101))),
    ([1] * 500 + [2] * 500, [1, 2]),
    ([0] * 999 + [1], [0, 1]),
    ([-1] * 300 + [0] * 400 + [1] * 300, [-1, 0, 1]),
]


solution = Solution()
passed = 0

for i, (nums, expected) in enumerate(test_cases, 1):
    original = nums.copy()
    expected_k = len(expected)

    result = solution.removeDuplicates(nums)

    if (
        type(result) is int
        and result == expected_k
        and nums[:expected_k] == expected
    ):
        print(f"Test {i:02}: PASS")
        passed += 1
    else:
        print(f"Test {i:02}: FAIL")
        print(f"  Input:      {original}")
        print(f"  Expected k: {expected_k}")
        print(f"  Returned k: {result}")
        print(f"  Expected:   {expected}")
        print(f"  Modified:   {nums[:expected_k]}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} passed")
print("=" * 40)


class Solution:
    def linearSearch(self, nums: list[int], target: int) -> int:
        i = 0
        
        while i < len(nums):
            if nums[i] == target:
                return i
            
            i += 1
        
        return -1
            


# ================= TEST CASES =================

test_cases = [
    ([], 5, -1),
    ([1], 1, 0),
    ([1], 2, -1),
    ([0], 0, 0),
    ([-1], -1, 0),
    ([1, 2], 1, 0),
    ([1, 2], 2, 1),
    ([1, 2], 3, -1),
    ([5, 3, 7, 2, 9], 7, 2),
    ([1, 2, 3, 2], 2, 1),
    ([4, 5, 6], 9, -1),
    ([2, 2, 2], 2, 0),
    ([0, 0, 0], 0, 0),
    ([1, 1, 1], 0, -1),
    ([-5, -3, -1], -3, 1),
    ([-5, -3, -1], 3, -1),
    ([0, -1, 2, -3], -3, 3),
    ([9, 8, 7, 6, 5], 5, 4),
    ([9, 8, 7, 6, 5], 9, 0),
    ([9, 8, 7, 6, 5], 7, 2),
    ([3, 1, 3, 2, 3], 3, 0),
    ([4, 2, 4, 2], 2, 1),
    ([1, 0, 2, 0], 0, 1),
    ([1, 2, 3, 4], -1, -1),
    ([-1, 0, 1], 0, 1),
    ([100000, -100000], -100000, 1),
    ([100000, -100000], 100000, 0),
    ([5, 4, 3, 2, 1], 10, -1),
    ([8, 6, 4, 2], 4, 2),
    ([7, 7, 7, 8], 8, 3),
    (list(range(100)), 50, 50),
    (list(range(100)), 99, 99),
    (list(range(100)), 100, -1),
    (list(range(1000)), 0, 0),
    (list(range(1000)), 999, 999),
    (list(range(1000)), -1, -1),
    ([0] * 1000, 0, 0),
    ([0] * 1000 + [1], 1, 1000),
    ([5] * 1000, 6, -1),
    (list(range(100000)), 99999, 99999)
]

passed = 0

for index, (case, target, expected) in enumerate(test_cases, 1):
    nums = case.copy()

    try:
        result = Solution().linearSearch(nums, target)

        if result == expected and nums == case:
            passed += 1
            print(f"Test {index}: PASSED")
        else:
            print(f"Test {index}: FAILED")
            print(f"  Input:    {case[:20]}")
            print(f"  Target:   {target}")
            print(f"  Expected: {expected}")
            print(f"  Got:      {result}")

    except Exception as e:
        print(f"Test {index}: ERROR - {e}")

print(f"\nTotal: {passed}/{len(test_cases)} passed")

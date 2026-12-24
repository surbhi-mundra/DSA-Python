
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        if len(nums) <= 0:
            return
        n = len(nums)
        k = k % n
        self.reverse(nums, n-k, n-1 )
        self.reverse(nums, 0, n-k-1 )
        self.reverse(nums, 0, n-1)
        

    def reverse(self, nums: list[int], left: int, right: int) -> None:
        n = len(nums)
        
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1


        


# ================= TEST CASES =================

test_cases = [
    ([], 0),
    ([], 5),
    ([1], 0),
    ([1], 1),
    ([1], 100000),
    ([0], 10),
    ([-1], 3),
    ([1, 2], 0),
    ([1, 2], 1),
    ([1, 2], 2),
    ([1, 2], 3),
    ([1, 2, 3], 1),
    ([1, 2, 3], 2),
    ([1, 2, 3], 3),
    ([1, 2, 3], 7),
    ([1, 2, 3], 100000),
    ([1, 2, 3, 4, 5, 6, 7], 3),
    ([-1, -100, 3, 99], 2),
    ([1, 2, 3, 4, 5], 4),
    ([1, 2, 3, 4, 5], 5),
    ([1, 2, 3, 4, 5], 6),
    ([5, 4, 3, 2, 1], 2),
    ([0, 0, 0], 2),
    ([2, 2, 2, 2], 3),
    ([1, 1, 2, 2, 3], 2),
    ([0, 1, 0, 2, 0], 3),
    ([-1, -2, -3, -4], 1),
    ([-5, 0, 5], 2),
    ([100000, -100000, 0], 4),
    ([1, -1, 1, -1], 3),
    ([10, 20, 30, 40], 100),
    ([9, 8, 7, 6, 5], 99),
    (list(range(10)), 0),
    (list(range(10)), 1),
    (list(range(10)), 9),
    (list(range(10)), 10),
    (list(range(10)), 11),
    (list(range(100)), 50),
    (list(range(100)), 999),
    (list(range(1000)), 500),
    (list(range(1000)), 100000),
    (list(range(1000)), 100001),
    (list(range(-50, 51)), 27),
    ([7] * 100, 47),
    ([0] * 1000, 999),
    ([1, 2] * 100, 101),
    (list(range(10000)), 9999),
    (list(range(10000)), 100000),
    (list(range(100000)), 99999),
    (list(range(100000)), 100000)
]

passed = 0

for index, (case, k) in enumerate(test_cases, 1):
    nums = case.copy()

    if case:
        r = k % len(case)
        expected = case[len(case)-r:] + case[:len(case)-r]
    else:
        expected = []

    try:
        result = Solution().rotate(nums, k)

        if nums == expected and result is None:
            passed += 1
            print(f"Test {index}: PASSED")
        else:
            print(f"Test {index}: FAILED")
            print(f"  Input:    {case[:20]}")
            print(f"  k:        {k}")
            print(f"  Expected: {expected[:20]}")
            print(f"  Got:      {nums[:20]}")
            print(f"  Returned: {result}")

    except Exception as e:
        print(f"Test {index}: ERROR - {e}")

print(f"\nTotal: {passed}/{len(test_cases)} passed")

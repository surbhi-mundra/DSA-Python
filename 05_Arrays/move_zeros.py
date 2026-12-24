
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        i = 0
        j = i + 1
        while j < len(nums):
            if nums[i] != 0:
                i += 1
            if nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]

            j += 1




# ================= TEST CASES =================

test_cases = [
    [],
    [0],
    [1],
    [-1],
    [0, 1],
    [1, 0],
    [0, 0],
    [1, 2],
    [0, 1, 0, 3, 12],
    [0, 0, 1],
    [1, 0, 0],
    [0, 1, 0],
    [1, 2, 3],
    [0, 0, 0],
    [0, -1, 0, -2],
    [-1, -2, -3],
    [1, 0, 2, 0, 3],
    [0, 0, 0, 5],
    [5, 0, 0, 0],
    [0, 5, 0, 0],
    [3, 0, 3, 0, 3],
    [0, -5, 5, 0],
    [100000, 0, -100000],
    [0, 2, 1, 0, 3],
    [4, 3, 0, 2, 1],
    [0, 0, 1, 1, 0, 2],
    [1, 1, 0, 0, 2, 2],
    [0, 9, 8, 7, 0, 6],
    [1, -1, 0, 1, -1],
    [0, 0, 0, 0, 1, 0],
    [9, 8, 7, 0, 6, 5, 0],
    [1, 0, 1],
    list(range(-10, 11)),
    [0] * 100,
    [1] * 100,
    [0, 1] * 100,
    [1, 0] * 100,
    [0] * 500 + [1],
    [1] + [0] * 500,
    list(range(1000))
]

passed = 0

for index, case in enumerate(test_cases, 1):
    nums = case.copy()
    expected = (
        [x for x in case if x != 0]
        + [0] * case.count(0)
    )

    try:
        result = Solution().moveZeroes(nums)

        if nums == expected and result is None:
            passed += 1
            print(f"Test {index}: PASSED")
        else:
            print(f"Test {index}: FAILED")
            print(f"  Input:    {case}")
            print(f"  Expected: {expected}")
            print(f"  Got:      {nums}")
            print(f"  Returned: {result}")

    except Exception as e:
        print(f"Test {index}: ERROR - {e}")

print(f"\nTotal: {passed}/{len(test_cases)} passed")


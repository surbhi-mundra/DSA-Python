
class Solution:
    def rotateArray(self, nums: list[int]) -> None:
        if len(nums) <= 0:
            return
        
        n = len(nums)
        temp = nums[n-1]

        for i in range (n-2, -1, -1):
            nums[i+1] = nums[i]
        nums[0] = temp

         


# ================= TEST CASES =================

test_cases = [
    [],
    [1],
    [0],
    [-1],
    [1, 2],
    [2, 1],
    [1, 1],
    [1, 2, 3],
    [3, 2, 1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [0, 0, 0],
    [2, 2, 2, 2],
    [-1, -2, -3],
    [-5, 0, 5],
    [0, 1, 0, 1],
    [1, 2, 1, 2],
    [10, 20, 30, 40],
    [100, -100],
    [1, 1, 2, 2, 3],
    [3, 3, 2, 2, 1],
    [0, 0, 1],
    [1, 0, 0],
    [-10, -20, -30, -40],
    [100000, -100000, 0],
    [7, 8, 9, 10, 11, 12],
    [5, 1, 8, 2, 9],
    [4, 4, 4, 5],
    [5, 4, 4, 4],
    [1, -1, 1, -1],
    [9, 8, 7, 6, 5, 4, 3, 2, 1],
    list(range(10)),
    list(range(100)),
    list(range(1000)),
    list(range(50, 0, -1)),
    [7] * 100,
    [0] * 1000,
    list(range(-50, 51)),
    [1, 2] * 50,
    [100, 200, 300, 400, 500]
]

passed = 0

for index, case in enumerate(test_cases, 1):
    nums = case.copy()
    expected = case[-1:] + case[:-1]

    try:
        result = Solution().rotateArray(nums)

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

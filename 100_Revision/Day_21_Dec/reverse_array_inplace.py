
class Solution:
    def reverseArray(self, nums: list[int]) -> None:
        i = 0
        j = len(nums) - 1
        while i < j:
            nums[i], nums[j] = nums[j], nums[i]

            j -= 1
            i +=1




# ==========================================
# TEST CASES — DO NOT MODIFY
# ==========================================

test_cases = [
    # Basic cases
    [1, 2, 3, 4, 5],
    [10, 20, 30, 40],
    [7],
    [1, 2],
    [2, 1],
    [1, 2, 3],
    [3, 2, 1],
    [1, 2, 3, 4],
    [4, 3, 2, 1],
    [5, 4, 3, 2, 1],

    # Edge cases
    [],
    [0],
    [-1],
    [0, 0],
    [1, 1],
    [-1, -2],
    [-100000, 100000],
    [0, 1],
    [1, 0],
    [0, -1, 1],

    # Repeated elements
    [5, 5, 5, 5],
    [1, 2, 1],
    [1, 1, 2, 2],
    [1, 2, 1, 2],
    [1, 1, 1, 2],
    [2, 1, 1, 1],
    [0, 0, 1, 0, 0],
    [3, 3, 2, 2, 1, 1],

    # Mixed values
    [-5, -4, -3, -2, -1],
    [-1, 0, 1, 2, -3],
    [10, -10, 20, -20],
    [100, 0, -100, 50],
    [9, 1, 8, 2, 7, 3],
    [5, 1, 9, 3, 7],
    [0, 0, 0, 1],

    # Larger cases
    list(range(100)),
    list(range(101)),
    list(range(1000)),
    [1, 2] * 500,
    list(range(-500, 501)),
]


solution = Solution()
passed = 0

for index, case in enumerate(test_cases, 1):
    nums = case.copy()
    expected = case[::-1]

    try:
        result = solution.reverseArray(nums)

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

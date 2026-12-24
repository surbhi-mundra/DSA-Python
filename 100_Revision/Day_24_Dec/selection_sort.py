import random


class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        i = 0
        j = i + 1
        min_index = 0

         
        while i < len(nums):
            while j < len(nums):
                if nums[min_index] > nums[j]:
                    min_index = j
                
                j += 1

            nums[i], nums[min_index] = nums[min_index], nums[i]
            i += 1
            min_index = i
            j = i + 1

        return nums
                

 


# ==========================================
# AUTOMATED TEST CASES — DO NOT MODIFY
# ==========================================

test_cases = [
    # Basic cases
    [5, 7, 8, 4, 1, 6, 9, 2],
    [64, 25, 12, 22, 11],
    [3, 1, 2],
    [2, 1],
    [1, 2],
    [9, 5, 7, 3, 1],
    [4, 2, 8, 6],
    [10, 30, 20],
    [5, 1, 4, 2, 8],
    [8, 3, 9, 2, 7, 6],

    # Edge cases
    [],
    [1],
    [0],
    [-5],
    [2, 2],
    [7, 7, 7, 7],
    [0, 0, 0],
    [1, 1, 2, 2],
    [3, 1, 3, 2, 1],
    [5, 5, 1, 5, 1],

    # Negative numbers
    [-1, -2, -3, -4],
    [-4, -3, -2, -1],
    [-5, 0, 5],
    [4, -2, 0, -5, 3],
    [-10, -3, -7],
    [0, -1, 1, -2, 2],
    [-100, 100, -50, 50],
    [-5, -5, -2, -2],
    [10, -10, 10, -10],
    [0, -100000, 100000],

    # Sorted and reverse-sorted arrays
    list(range(10)),
    list(range(10, 0, -1)),
    list(range(100)),
    list(range(100, 0, -1)),
    [1] * 100,
    [-5] * 100,
    [2, 1] * 50,
    [0, 1, -1] * 30,
    list(range(-50, 50)),
    list(range(50, -50, -1)),
]

# 10 reproducible random test cases
rng = random.Random(42)

for size in [5, 10, 15, 20, 30, 50, 75, 100, 200, 500]:
    test_cases.append(
        [rng.randint(-1000, 1000) for _ in range(size)]
    )


solution = Solution()
passed = 0

for index, test in enumerate(test_cases, 1):
    nums = test.copy()
    expected = sorted(test)

    try:
        result = solution.sortArray(nums)

        if result == expected and nums == expected:
            print(f"Test {index:02}: PASS")
            passed += 1
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Input:    {test}")
            print(f"  Expected: {expected}")
            print(f"  Returned: {result}")
            print(f"  Modified: {nums}")

    except Exception as error:
        print(f"Test {index:02}: ERROR")
        print(f"  {type(error).__name__}: {error}")


print("\n" + "=" * 45)
print(f"Total tests : {len(test_cases)}")
print(f"Passed      : {passed}")
print(f"Failed      : {len(test_cases) - passed}")
print(f"Accuracy    : {passed / len(test_cases) * 100:.2f}%")
print("=" * 45)

if passed == len(test_cases):
    print("ALL TEST CASES PASSED!")
else:
    print("KEEP DEBUGGING. YOU'VE GOT THIS!")
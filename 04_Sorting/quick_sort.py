import random
class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        self.quickSort(nums, 0, len(nums) - 1)
        return nums

    def quickSort(self, nums, low, high):
        if low < high:
            p_index = self.partition(nums, low, high)
            self.quickSort(nums, low, p_index - 1)
            self.quickSort(nums, p_index + 1, high)

    
    def partition(self, nums, low, high):
        i = low
        j = high
        pivot = nums[low]
        while i < j:
            while nums[i] <= pivot and i <= high - 1:
                i += 1
            while nums[j] > pivot and j >= low + 1:
                j -= 1

            if i < j:
                nums[i], nums[j] = nums[j], nums[i]

        nums[j], nums[low] = nums[low], nums[j]

        return j

            




# ================= TEST CASES =================

test_cases = [
    # Basic cases
    [5, 2, 3, 1],
    [5, 1, 1, 2, 0, 0],
    [4, 6, 2, 5, 7, 9, 1, 3],
    [10, 7, 8, 9, 1, 5],
    [3, 5, 6, 4, 8, 9, 10, 7, 1],

    # Edge cases
    [],
    [1],
    [0],
    [-1],
    [2, 1],
    [1, 2],
    [1, 1],

    # Already sorted arrays
    [1, 2, 3, 4, 5],
    [-5, -4, -3, -2, -1],
    [-3, -2, -1, 0, 1, 2, 3],

    # Reverse-sorted arrays
    [5, 4, 3, 2, 1],
    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    [-1, -2, -3, -4, -5],

    # Duplicate elements
    [4, 4, 4, 4, 4],
    [2, 1, 2, 1, 2, 1],
    [3, 3, 1, 1, 2, 2],
    [5, 5, 5, 1, 5, 5],
    [0, 0, 0, 0],
    [1, 0, 1, 0, 1, 0],

    # Negative numbers
    [-5, -2, -8, -1, -3],
    [-10, 5, -3, 0, 8, -1],
    [0, -1, 1, -2, 2],
    [-3, -3, -1, -2, -2],

    # Pivot and partition challenges
    [1, 5, 4, 3, 2],
    [9, 1, 2, 3, 4],
    [5, 2, 8, 1, 9, 5, 3],
    [3, 1, 3, 2, 3, 4, 3],
    [2, 2, 2, 1, 3, 2, 2],
    [1, 9, 2, 8, 3, 7, 4, 6, 5],

    # Large values
    [50000, -50000, 0, 49999, -49999],
    [50000, 50000, -50000, -50000],

    # Larger arrays
    list(range(100)),
    list(range(100, 0, -1)),
    [7] * 100,
    [0, 1] * 50,
]

# Reproducible randomized test cases
rng = random.Random(42)

for size in [5, 10, 20, 50, 100,
             150, 200, 250, 300, 500]:
    test_cases.append([
        rng.randint(-50000, 50000)
        for _ in range(size)
    ])


# ================= TEST RUNNER =================

passed = 0
failed = 0

print("=" * 60)
print("              QUICK SORT TEST SUITE")
print("=" * 60)

for index, nums in enumerate(test_cases, start=1):

    original = nums.copy()
    expected = sorted(original)

    try:
        actual = Solution().sortArray(nums.copy())

        if actual == expected:
            passed += 1
            print(f"Test {index:02d}: PASSED")

        else:
            failed += 1
            print(f"Test {index:02d}: FAILED")
            print(f"  Input:    {original}")
            print(f"  Expected: {expected}")
            print(f"  Actual:   {actual}")

    except Exception as error:
        failed += 1
        print(f"Test {index:02d}: ERROR")
        print(f"  Input: {original}")
        print(f"  Error: {type(error).__name__}: {error}")

print("=" * 60)
print(f"Total tests : {len(test_cases)}")
print(f"Passed      : {passed}")
print(f"Failed      : {failed}")
print(f"Accuracy    : {passed / len(test_cases) * 100:.2f}%")
print("=" * 60)

if failed == 0:
    print("ALL TEST CASES PASSED!")
else:
    print("KEEP DEBUGGING. YOU'VE GOT THIS!")

class Solution:
    def isEven(self, n: int) -> bool:
        if n % 2 == 0:
            return True
        else:
            return False

    def sumEven(self, nums: list[int]) -> int:
        i = 0
        addition = 0
        while i < len(nums):
            if self.isEven(nums[i]) == True:
                addition += nums[i]

            i += 1

        return addition




# ==========================================
# TEST CASES — DO NOT MODIFY
# ==========================================

# Part A: 20 helper function tests

even_tests = [
    (0, True),
    (1, False),
    (2, True),
    (3, False),
    (4, True),
    (5, False),
    (10, True),
    (11, False),
    (-1, False),
    (-2, True),
    (-3, False),
    (-4, True),
    (-10, True),
    (-11, False),
    (100, True),
    (101, False),
    (100000, True),
    (99999, False),
    (-100000, True),
    (-99999, False),
]


# Part B: 40 array tests

array_tests = [
    # Basic cases
    ([1, 2, 3, 4, 5, 6], 12),
    ([1, 3, 5, 7], 0),
    ([-4, -3, 2, 5, 8], 6),
    ([2, 4, 6, 8], 20),
    ([1, 2], 2),
    ([2, 1], 2),
    ([10, 20, 30], 60),
    ([11, 22, 33], 22),
    ([2, 3, 4], 6),
    ([5, 6, 7], 6),

    # Edge cases
    ([], 0),
    ([0], 0),
    ([1], 0),
    ([2], 2),
    ([-1], 0),
    ([-2], -2),
    ([100000], 100000),
    ([-100000], -100000),
    ([0, 0], 0),
    ([-2, 2], 0),

    # Repeated elements
    ([2, 2, 2], 6),
    ([3, 3, 3], 0),
    ([4, 4, 4, 4], 16),
    ([-2, -2, -2], -6),
    ([1, 2, 1, 2], 4),
    ([0, 2, 0, 2], 4),
    ([6, 6, 7, 7], 12),
    ([8, 8, -8, -8], 0),

    # Mixed and boundary cases
    ([-5, -4, -3, -2, -1], -6),
    ([-10, 5, 20, -3], 10),
    ([2, 1, 1, 1], 2),
    ([1, 1, 1, 2], 2),
    ([2, 1, 1, 4], 6),
    ([-100, 0, 100], 0),
    ([10, -20, 30, -40], -20),

    # Larger cases
    (list(range(11)), 30),
    (list(range(101)), 2550),
    ([2] * 1000, 2000),
    ([3] * 1000, 0),
    ([-2, 4] * 500, 1000),
]


solution = Solution()
even_passed = 0
array_passed = 0

print("=" * 40)
print("PART A: isEven()")
print("=" * 40)

for index, (n, expected) in enumerate(even_tests, 1):
    try:
        result = solution.isEven(n)

        if type(result) is bool and result == expected:
            print(f"Test {index:02}: PASS")
            even_passed += 1
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Input:    {n}")
            print(f"  Expected: {expected}")
            print(f"  Received: {result}")

    except Exception as error:
        print(f"Test {index:02}: ERROR")
        print(f"  {type(error).__name__}: {error}")


print("\n" + "=" * 40)
print("PART B: sumEven()")
print("=" * 40)

for index, (case, expected) in enumerate(array_tests, 1):
    nums = case.copy()

    try:
        result = solution.sumEven(nums)

        if (
            type(result) is int
            and result == expected
            and nums == case
        ):
            print(f"Test {index:02}: PASS")
            array_passed += 1
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Input:    {case}")
            print(f"  Expected: {expected}")
            print(f"  Received: {result}")

            if nums != case:
                print("  ERROR: Original array modified")

    except Exception as error:
        print(f"Test {index:02}: ERROR")
        print(f"  {type(error).__name__}: {error}")


print("\n" + "=" * 40)
print(f"Helper function: {even_passed}/20")
print(f"Array function:  {array_passed}/40")
print(f"TOTAL RESULT: {even_passed + array_passed}/60")
print("=" * 40)


class Solution:
    def isSorted(self, nums: list[int]) -> bool:
        i = 0
        j = i + 1
        while j < len(nums):
            if nums[j] < nums[i]:
                return False
             
            i += 1
            j += 1
        return True

# ==========================================
# AUTOMATED TEST CASES — DO NOT MODIFY
# ==========================================

test_cases = [
    ([1, 2, 3, 4, 5], True),
    ([5, 4, 3, 2, 1], False),
    ([1, 3, 2, 4], False),
    ([1, 1, 2, 2], True),
    ([7], True),
    ([], True),
    ([2, 1], False),
    ([1, 2], True),
    ([2, 2], True),
    ([0, 0, 0], True),
    ([-5, -3, -1, 0], True),
    ([-1, -2, -3], False),
    ([-3, -2, -1], True),
    ([-2, -1, -3], False),
    ([1, 2, 3, 0], False),
    ([5, 1, 2, 3], False),
    ([1, 2, 2, 3, 3], True),
    ([1, 2, 2, 1], False),
    ([10, 20, 30, 40], True),
    ([10, 20, 15, 40], False),
    ([100, 100, 100], True),
    ([-100, 0, 100], True),
    ([100, 0, -100], False),
    ([0, 1, 0, 1], False),
    ([0, 0, 1, 1], True),
    ([-1, -1, 0, 0, 1], True),
    ([-1, 0, -1, 1], False),
    ([3, 3, 3, 2], False),
    ([2, 3, 3, 3], True),
    ([1, 4, 7, 10], True),
    ([1, 4, 10, 7], False),
    ([-100000, 100000], True),
    ([100000, -100000], False),
    (list(range(100)), True),
    (list(range(100, 0, -1)), False),
    ([5] * 100, True),
    (list(range(100)) + [-1], False),
    ([100] + list(range(100)), False),
    (list(range(-50, 51)), True),
    ([1] * 50 + [0], False),
]

passed = 0
solution = Solution()

for index, (nums, expected) in enumerate(test_cases, 1):
    original = nums.copy()

    try:
        result = solution.isSorted(nums)

        if (
            type(result) is bool
            and result == expected
            and nums == original
        ):
            passed += 1
            print(f"Test {index}: PASS")
        else:
            print(f"Test {index}: FAIL")
            print(f"Input: {original}")
            print(f"Expected: {expected}")
            print(f"Got: {result}")

            if nums != original:
                print("Error: Input array was modified.")

    except Exception as error:
        print(f"Test {index}: FAIL")
        print(f"{type(error).__name__}: {error}")

print("\n" + "=" * 40)
print(f"Total tests : {len(test_cases)}")
print(f"Passed      : {passed}")
print(f"Failed      : {len(test_cases) - passed}")
print(f"Accuracy    : {passed / len(test_cases) * 100:.2f}%")
print("=" * 40)

if passed == len(test_cases):
    print("ALL TEST CASES PASSED!")
else:
    print("KEEP DEBUGGING. YOU'VE GOT THIS!")

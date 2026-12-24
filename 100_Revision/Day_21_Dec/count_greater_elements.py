
class Solution:
    def countGreater(self, nums: list[int], target: int) -> int:
        i = 0
        count = 0
        while i < len(nums):
            if nums[i] > target:
                count += 1
            i += 1

        return count



# ==========================================
# TEST CASES — DO NOT MODIFY
# ==========================================

test_cases = [
    # Basic cases
    ([2, 5, 1, 8, 3], 3, 2),
    ([4, 4, 4, 4], 4, 0),
    ([-5, -2, 0, 3], -3, 3),
    ([1, 2, 3, 4, 5], 3, 2),
    ([1, 2, 3, 4, 5], 0, 5),
    ([1, 2, 3, 4, 5], 5, 0),
    ([5, 4, 3, 2, 1], 2, 3),
    ([10, 20, 30], 15, 2),
    ([10, 20, 30], 20, 1),
    ([10, 20, 30], 30, 0),

    # Edge cases
    ([], 0, 0),
    ([], -10, 0),
    ([5], 3, 1),
    ([5], 5, 0),
    ([5], 7, 0),
    ([0], -1, 1),
    ([0], 0, 0),
    ([-1], -2, 1),
    ([-1], -1, 0),
    ([-1], 0, 0),

    # Repeated elements
    ([5, 5, 5], 4, 3),
    ([5, 5, 5], 5, 0),
    ([5, 5, 5], 6, 0),
    ([1, 2, 1, 2, 1, 2], 1, 3),
    ([0, 0, 0, 0], -1, 4),
    ([0, 0, 0, 0], 0, 0),
    ([3, 3, 4, 4, 5, 5], 3, 4),
    ([3, 3, 4, 4, 5, 5], 4, 2),

    # Control flow and traversal
    ([10, 1, 1, 1], 5, 1),
    ([1, 1, 1, 10], 5, 1),
    ([1, 10, 1, 10], 5, 2),
    ([10, 1, 10, 1], 5, 2),
    ([-10, -5, 0, 5, 10], 0, 2),
    ([-10, -5, 0, 5, 10], -5, 3),
    ([-100000, 100000], 0, 1),

    # Larger cases
    (list(range(100)), 49, 50),
    (list(range(100)), 99, 0),
    (list(range(100)), -1, 100),
    ([7] * 1000, 6, 1000),
    ([1, 10] * 500, 5, 500),
]


solution = Solution()
passed = 0

for index, (nums, target, expected) in enumerate(test_cases, 1):
    try:
        result = solution.countGreater(nums.copy(), target)

        if type(result) is int and result == expected:
            print(f"Test {index:02}: PASS")
            passed += 1
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Input:    {nums}")
            print(f"  Target:   {target}")
            print(f"  Expected: {expected}")
            print(f"  Received: {result}")

    except Exception as error:
        print(f"Test {index:02}: ERROR")
        print(f"  {type(error).__name__}: {error}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} passed")
print("=" * 40)

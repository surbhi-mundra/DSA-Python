
class Solution:
    def countPairs(self, nums: list[int]) -> int:
        count = 0
        i = 0
        while i < len(nums):
            j = i + 1
            while j < len(nums):
                if nums[i] == nums[j]:
                    count += 1

                j += 1

            i += 1

        return count


# ==========================================
# TEST CASES — DO NOT MODIFY
# ==========================================

test_cases = [
    # Basic cases
    ([1, 2, 1, 1], 3),
    ([5, 5, 5], 3),
    ([1, 2, 3, 4], 0),
    ([1, 1], 1),
    ([1, 2], 0),
    ([1, 2, 1], 1),
    ([1, 2, 2], 1),
    ([2, 2, 1], 1),
    ([1, 1, 2, 2], 2),
    ([1, 2, 1, 2], 2),

    # Edge cases
    ([], 0),
    ([1], 0),
    ([0], 0),
    ([0, 0], 1),
    ([0, 0, 0], 3),
    ([-1, -1], 1),
    ([-1, 0, -1, 0], 2),
    ([-5, -4, -3, -2], 0),
    ([100000, 100000], 1),
    ([-100000, 100000], 0),

    # Repeated elements
    ([1, 1, 1, 1], 6),
    ([2, 2, 2, 2, 2], 10),
    ([3, 3, 3, 3, 3, 3], 15),
    ([1, 1, 1, 2, 2], 4),
    ([1, 1, 2, 2, 3, 3], 3),
    ([1, 2, 3, 1, 2, 3], 3),
    ([1, 2, 1, 2, 1, 2], 6),
    ([4, 4, 4, 5, 5, 5], 6),
    ([1, 1, 1, 2, 2, 2, 3], 6),
    ([3, 1, 2, 2, 2, 1, 3], 5),

    # Index traversal cases
    ([7, 1, 2, 3, 7], 1),
    ([7, 7, 1, 2, 3], 1),
    ([1, 2, 3, 7, 7], 1),
    ([9, 1, 9, 2, 9, 3, 9], 6),
    ([1, 2, 3, 4, 1, 2, 3, 4], 4),

    # Larger cases
    (list(range(100)), 0),
    ([1] * 10, 45),
    ([5] * 100, 4950),
    ([1, 2] * 50, 2450),
    ([1, 2, 3, 4, 5] * 20, 950),
]


solution = Solution()
passed = 0

for index, (nums, expected) in enumerate(test_cases, 1):
    try:
        result = solution.countPairs(nums.copy())

        if result == expected:
            print(f"Test {index:02}: PASS")
            passed += 1
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Input:    {nums}")
            print(f"  Expected: {expected}")
            print(f"  Received: {result}")

    except Exception as error:
        print(f"Test {index:02}: ERROR")
        print(f"  {type(error).__name__}: {error}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} passed")
print("=" * 40)

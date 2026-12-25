
class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        maxi = float('-inf')
        total = 0
        i = 0
        n = len(nums)
        summ = sum(nums)
        min_sum = 0
        mini = float('inf')
        while i < len(nums):
            if nums[i] < 0:
                min_sum += nums[i]
            total += nums[i]
            maxi = max(maxi, total)
            mini = min(mini, min_sum)
            if min_sum > 0:
                min_sum = 0
            if total < 0:
                total = 0
            i += 1

        return summ - (mini)

        

# ================= TEST CASES =================

test_cases = [
    # Basic examples
    ([1, -2, 3, -2], 3),
    ([5, -3, 5], 10),
    ([-3, -2, -3], -2),
    ([8, -1, -3, 8], 16),

    # Single-element arrays
    ([5], 5),
    ([-5], -5),
    ([0], 0),
    ([30000], 30000),
    ([-30000], -30000),

    # Two-element arrays
    ([2, 3], 5),
    ([-2, -3], -2),
    ([5, -2], 5),
    ([-2, 5], 5),
    ([0, 0], 0),

    # All positive
    ([1, 2, 3, 4], 10),
    ([5, 5, 5, 5], 20),
    ([30000, 30000, 30000], 90000),

    # All negative
    ([-1, -2, -3, -4], -1),
    ([-4, -3, -2, -1], -1),
    ([-5, -5, -5], -5),
    ([-30000, -30000], -30000),

    # Zeros
    ([0, 0, 0, 0], 0),
    ([-5, 0, -2], 0),
    ([0, 5, 0], 5),
    ([0, -1, 0, -1, 0], 0),

    # Circular maximum
    ([10, -12, 11], 21),
    ([4, -5, 4], 8),
    ([3, -1, -1, 3], 6),
    ([6, -10, 2, 3], 11),
    ([2, 3, -10, 6], 11),
    ([10, -3, -4, 7, 6, 5, -4, -1], 23),

    # Non-circular maximum
    ([-10, 5, 6, -10], 11),
    ([-5, 4, 3, -2, -8], 7),
    ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
    ([-100, 10, 20, -100], 30),

    # Maximum constraint stress tests
    ([1] * 30000, 30000),
    ([-1] * 30000, -1),
    ([30000] * 30000, 900000000),
    ([1] * 14999 + [-30000] + [1] * 15000, 29999),
]


# Independent reference for small randomized inputs
def brute_force_reference(nums):
    n = len(nums)
    best = float("-inf")

    for start in range(n):
        total = 0

        for length in range(n):
            total += nums[(start + length) % n]
            best = max(best, total)

    return best


# ================= TEST RUNNER =================

import random

solution = Solution()
passed = 0

for test_number, (nums, expected) in enumerate(test_cases, 1):
    try:
        original = nums.copy()
        result = solution.maxSubarraySumCircular(nums)

        if result == expected and nums == original:
            print(f"Test {test_number}: PASS")
            passed += 1
        else:
            print(f"Test {test_number}: FAIL")

            if len(original) <= 30:
                print(f"  Input:    {original}")
            else:
                print(f"  Input length: {len(original)}")

            print(f"  Expected: {expected}")
            print(f"  Got:      {result}")

            if nums != original:
                print("  Error: Input array was modified.")

    except Exception as e:
        print(f"Test {test_number}: ERROR — {e}")


# Test 40: 200 randomized correctness checks
rng = random.Random(42)
random_passed = 0

for _ in range(200):
    nums = [
        rng.randint(-20, 20)
        for _ in range(rng.randint(1, 25))
    ]

    original = nums.copy()
    expected = brute_force_reference(nums)

    try:
        result = solution.maxSubarraySumCircular(nums)

        if result == expected and nums == original:
            random_passed += 1
        else:
            print("Randomized test failed:")
            print(f"  Input:    {original}")
            print(f"  Expected: {expected}")
            print(f"  Got:      {result}")
            break

    except Exception as e:
        print(f"Randomized test error: {e}")
        break


if random_passed == 200:
    print("Test 40: PASS (200/200 randomized cases)")
    passed += 1
else:
    print(f"Test 40: FAIL ({random_passed}/200 randomized cases)")


print("\n" + "=" * 45)
print(f"RESULT: {passed}/40 test groups passed")
print("=" * 45)

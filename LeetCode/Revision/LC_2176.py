
import random


class Solution:
    def countPairs(self, nums: list[int], k: int) -> int:
        i = 0 
        j = i + 1
        count = 0
        while i < j:
            j = i + 1
            while j < len(nums):

                if nums[i] == nums[j]:
                    if (i * j) % k == 0:
                        count += 1
                        

                j += 1

            i += 1

            


        return count





# ==========================================
# TEST CASES — DO NOT MODIFY
# ==========================================

test_cases = [
    # Basic cases
    ([3, 1, 2, 2, 2, 1, 3], 2),
    ([1, 2, 3, 4], 1),
    ([1, 1, 1, 1], 1),
    ([1, 2, 1, 2], 2),
    ([2, 2, 3, 3], 3),
    ([1, 2, 3, 1, 2, 3], 2),
    ([5, 5, 5, 5], 2),
    ([4, 3, 4, 3, 4], 3),
    ([1, 3, 1, 3, 1], 4),
    ([2, 4, 6, 2, 4, 6], 5),

    # Edge cases
    ([1], 1),
    ([7], 100),
    ([5, 5], 7),
    ([1, 2], 1),
    ([2, 2], 100),
    ([1, 1, 1], 1),
    ([1, 1, 1], 2),
    ([1, 1, 1], 100),
    ([1, 2, 1], 100),
    ([1, 2, 2], 100),

    # Repeated elements
    ([7] * 10, 1),
    ([7] * 10, 2),
    ([7] * 10, 3),
    ([7] * 10, 5),
    ([7] * 10, 100),
    ([1, 2] * 10, 2),
    ([1, 2] * 10, 3),
    ([1, 2, 3] * 10, 4),
    ([5, 5, 6, 6, 7, 7], 2),
    ([9, 8, 9, 8, 9, 8], 6),

    # Larger and challenging cases
    (list(range(1, 101)), 1),
    ([1] * 100, 1),
    ([1] * 100, 2),
    ([1] * 100, 100),
    ([1, 2] * 50, 7),
    ([1, 2, 3, 4] * 25, 12),
    ([100] * 100, 13),
    ([1, 100] * 50, 99),
    ([2, 3, 5, 7, 11] * 20, 10),
    ([1, 2, 3, 4, 5] * 20, 25),
]

# Reproducible randomized tests
rng = random.Random(42)

for size in [5, 10, 15, 20, 30,
             40, 50, 60, 80, 100]:
    nums = [rng.randint(1, 10) for _ in range(size)]
    k = rng.randint(1, 100)
    test_cases.append((nums, k))


# ==========================================
# AUTOMATED TEST RUNNER — DO NOT MODIFY
# ==========================================

passed = 0
failed = 0

print("=" * 60)
print("       LC 2176 — COUNT EQUAL AND DIVISIBLE PAIRS")
print("=" * 60)

for index, (nums, k) in enumerate(test_cases, 1):

    original = nums.copy()

    # Generate expected output independently
    expected = sum(
        1
        for a in range(len(original))
        for b in range(a + 1, len(original))
        if original[a] == original[b]
        and (a * b) % k == 0
    )

    try:
        actual = Solution().countPairs(nums, k)

        if (
            type(actual) is int
            and actual == expected
            and nums == original
        ):
            passed += 1
            print(f"Test {index:02d}: PASSED")

        else:
            failed += 1
            print(f"Test {index:02d}: FAILED")
            print(f"  Input:    {original}")
            print(f"  k:        {k}")
            print(f"  Expected: {expected}")
            print(f"  Actual:   {actual}")

            if nums != original:
                print("  ERROR: Original array modified")

    except Exception as error:
        failed += 1
        print(f"Test {index:02d}: ERROR")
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

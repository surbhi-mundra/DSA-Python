
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        return (n*(n+1))//2 - sum(nums)


# ==================== TEST CASES ====================

test_cases = [
    ([3, 0, 1], 2),
    ([0, 1], 2),
    ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
    ([0], 1),
    ([1], 0),
    ([1, 2], 0),
    ([0, 2], 1),
    ([0, 1, 2], 3),
    ([1, 2, 3], 0),
    ([0, 1, 3], 2),

    ([0, 2, 3], 1),
    ([3, 2, 1], 0),
    ([2, 1, 0], 3),
    ([4, 3, 2, 1], 0),
    ([0, 1, 2, 3], 4),
    ([0, 1, 3, 4], 2),
    ([4, 0, 2, 1], 3),
    ([4, 3, 2, 0], 1),
    ([5, 4, 3, 2, 1], 0),
    ([0, 1, 2, 3, 4], 5),

    ([0, 1, 2, 4, 5], 3),
    ([5, 3, 1, 0, 4], 2),
    ([2, 4, 5, 0, 3], 1),
    ([6, 5, 4, 3, 2, 1], 0),
    ([0, 1, 2, 3, 4, 5], 6),
    ([6, 2, 0, 5, 1, 4], 3),
    ([7, 6, 5, 4, 3, 2, 1], 0),
    ([0, 1, 2, 3, 4, 5, 6], 7),
    ([7, 2, 4, 0, 6, 1, 3], 5),
    ([8, 7, 6, 5, 4, 3, 2, 1], 0),

    (list(range(10)), 10),
    (list(range(1, 11)), 0),
    (list(range(11))[:5] + list(range(11))[6:], 5),
    (list(range(100)), 100),
    (list(range(1, 101)), 0),
    ([x for x in range(101) if x != 50], 50),
    ([x for x in range(1001) if x != 999], 999),
    (list(range(10000)), 10000),
    (list(range(10000, 0, -1)), 0),
    ([x for x in range(10001) if x != 5000], 5000),
]


# ==================== TEST RUNNER ====================

solution = Solution()
passed = 0

for i, (nums, expected) in enumerate(test_cases, 1):
    try:
        result = solution.missingNumber(nums.copy())

        if result == expected:
            passed += 1
            print(f"Test {i}: PASS")
        else:
            print(f"Test {i}: FAIL")
            print(f"  Input: {nums[:20]}")
            print(f"  Expected: {expected}")
            print(f"  Got: {result}")

    except Exception as e:
        print(f"Test {i}: ERROR - {e}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} tests passed")
print("=" * 40)

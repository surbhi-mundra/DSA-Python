
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        max_count = 0
        i = 0
        n = len(nums)
        while i < n :
            if nums[i] == 1:
                count += 1
            else:
                if max_count < count:
                    max_count = count
                count = 0

            i += 1
        return max(max_count, count)



# ==================== TEST CASES ====================

test_cases = [
    ([1, 1, 0, 1, 1, 1], 3),
    ([1, 0, 1, 1, 0, 1], 2),
    ([0], 0),
    ([1], 1),
    ([0, 0], 0),
    ([1, 1], 2),
    ([0, 1], 1),
    ([1, 0], 1),
    ([0, 0, 0], 0),
    ([1, 1, 1], 3),

    ([1, 0, 1], 1),
    ([0, 1, 0], 1),
    ([1, 1, 0], 2),
    ([0, 1, 1], 2),
    ([1, 1, 1, 0, 1], 3),
    ([1, 0, 1, 1, 1], 3),
    ([0, 1, 1, 1, 0], 3),
    ([1, 0, 1, 0, 1], 1),
    ([0, 0, 1, 0, 0], 1),
    ([1, 1, 0, 0, 1, 1], 2),

    ([1, 1, 1, 0, 1, 1], 3),
    ([1, 1, 0, 1, 1, 1, 1], 4),
    ([0, 1, 1, 0, 1, 0], 2),
    ([1, 1, 1, 1, 0, 0], 4),
    ([0, 0, 1, 1, 1, 1], 4),
    ([1, 0, 0, 0, 1], 1),
    ([1, 1, 0, 1, 1, 0, 1, 1], 2),
    ([0, 1, 1, 1, 0, 1, 1, 0], 3),
    ([1, 1, 1, 0, 1, 1, 1], 3),
    ([0, 1, 1, 1, 1, 1, 0], 5),

    ([1] * 10, 10),
    ([0] * 10, 0),
    ([1, 0] * 50, 1),
    ([0, 1] * 50, 1),
    ([1] * 100 + [0] + [1] * 50, 100),
    ([1] * 50 + [0] + [1] * 100, 100),
    ([0] * 100 + [1] * 200 + [0] * 100, 200),
    ([1] * 100000, 100000),
    ([0] * 100000, 0),
    ([1] * 49999 + [0] + [1] * 50000, 50000),
]


# ==================== TEST RUNNER ====================

solution = Solution()
passed = 0

for i, (nums, expected) in enumerate(test_cases, 1):
    try:
        result = solution.findMaxConsecutiveOnes(nums.copy())

        if result == expected:
            passed += 1
            print(f"Test {i}: PASS")
        else:
            print(f"Test {i}: FAIL")
            print(f"  Input: {nums[:30]}")
            print(f"  Expected: {expected}")
            print(f"  Got: {result}")

    except Exception as e:
        print(f"Test {i}: ERROR - {e}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} tests passed")
print("=" * 40)

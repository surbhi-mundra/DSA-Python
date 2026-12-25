
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        hash_map = {}
        for i in range(0, n):
            # hash_map[nums[i]] = i
            diff = target - nums[i]
            if diff in hash_map:
                return [hash_map[diff], i]
            hash_map[nums[i]] = i



# ==================== TEST CASES ====================

test_cases = [
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([3, 3], 6, [0, 1]),
    ([1, 2], 3, [0, 1]),
    ([0, 4, 3, 0], 0, [0, 3]),
    ([-1, -2, -3, -4, -5], -8, [2, 4]),
    ([-3, 4, 3, 90], 0, [0, 2]),
    ([1, 5, 9, 12], 14, [1, 2]),
    ([10, 20, 30, 40], 70, [2, 3]),
    ([8, 1, 6, 3], 9, [0, 1]),

    ([5, 75, 25], 100, [1, 2]),
    ([2, 5, 5, 11], 10, [1, 2]),
    ([0, 1], 1, [0, 1]),
    ([-1, 1], 0, [0, 1]),
    ([-5, -10], -15, [0, 1]),
    ([4, 7, 1, 9], 16, [1, 3]),
    ([100, 200, 300], 500, [1, 2]),
    ([6, 2, 8, 15], 10, [1, 2]),
    ([9, 4, 2, 7], 13, [0, 1]),
    ([12, 3, 8, 20], 28, [2, 3]),

    ([1, 1, 2, 4], 6, [2, 3]),
    ([0, 0, 1], 0, [0, 1]),
    ([5, -2, 7, 10], 3, [0, 1]),
    ([-10, 2, 8, 20], -2, [0, 2]),
    ([1000, -1000, 5], 0, [0, 1]),
    ([7, 14, 21, 28], 49, [2, 3]),
    ([13, 6, 4, 19], 10, [1, 2]),
    ([99, 1, 50, 25], 100, [0, 1]),
    ([2, 8, 16, 32], 48, [2, 3]),
    ([11, 22, 33, 44], 77, [2, 3]),

    ([10**9, -10**9], 0, [0, 1]),
    ([10**9, 0], 10**9, [0, 1]),
    ([-10**9, 0], -10**9, [0, 1]),
    ([0] * 100 + [7, 9], 16, [100, 101]),
    ([1] * 100 + [20, 30], 50, [100, 101]),
    (list(range(100)), 197, [98, 99]),
    (list(range(1000)), 1997, [998, 999]),
    (list(range(10000)), 19997, [9998, 9999]),
    ([5000] + [0] * 9998 + [6000], 11000, [0, 9999]),
    ([1] * 9998 + [100, 200], 300, [9998, 9999]),
]


# ==================== TEST RUNNER ====================

solution = Solution()
passed = 0

for i, (nums, target, expected) in enumerate(test_cases, 1):
    try:
        result = solution.twoSum(nums.copy(), target)

        if isinstance(result, list) and sorted(result) == sorted(expected):
            passed += 1
            print(f"Test {i}: PASS")
        else:
            print(f"Test {i}: FAIL")
            print(f"  Input: {nums[:20]}")
            print(f"  Target: {target}")
            print(f"  Expected: {expected}")
            print(f"  Got: {result}")

    except Exception as e:
        print(f"Test {i}: ERROR - {e}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} tests passed")
print("=" * 40)

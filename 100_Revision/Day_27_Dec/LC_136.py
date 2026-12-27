
import random


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        i = 0

        ans = 0
        while i < len(nums):
            ans = ans ^ nums[i]
            i += 1
        return ans


# ================= TEST CASES =================

tests = [
    ([2, 2, 1], 1),
    ([4, 1, 2, 1, 2], 4),
    ([1], 1),
    ([0], 0),
    ([-1], -1),
    ([0, 7, 7], 0),
    ([-3, 5, 5], -3),
    ([5, 5, 9], 9),
    ([9, 5, 5], 9),
    ([5, 9, 5], 9),
    ([-2, -2, -7], -7),
    ([-1, 0, -1], 0),
    ([0, 0, -5], -5),
    ([1, 2, 3, 2, 1], 3),
    ([3, 1, 2, 3, 2], 1),
    ([10, 20, 30, 10, 20], 30),
    ([-10, 10, -10], 10),
    ([30000], 30000),
    ([-30000], -30000),
    ([30000, -30000, 30000], -30000),
    ([8, 4, 8, 4, 2], 2),
    ([7, 6, 5, 7, 6], 5),
    ([100, 200, 100, 300, 300], 200),
    ([-8, -4, -8, -4, -2], -2),
    ([0, 1, -1, 0, 1], -1),
    ([11, 22, 33, 44, 11, 22, 33], 44),
    ([16, 32, 64, 32, 16], 64),
    ([255, 128, 255], 128),
    ([99, 99, 0, -99, -99], 0),
    ([6, 3, 9, 12, 3, 6, 12], 9),
]

# 25 randomized cases with predetermined answers
rng = random.Random(136)

for _ in range(25):
    size = rng.randint(1, 500)
    values = rng.sample(range(-30000, 30001), size + 1)

    expected = values[0]
    pairs = values[1:]
    nums = pairs + pairs + [expected]

    rng.shuffle(nums)
    tests.append((nums, expected))


# 5 large stress tests
for expected in [-30000, -1, 0, 1, 30000]:
    pool = [x for x in range(-30000, 30001)
            if x != expected]

    pairs = rng.sample(pool, 14999)
    nums = pairs + pairs + [expected]

    rng.shuffle(nums)
    tests.append((nums, expected))


# ================= TEST RUNNER =================

solution = Solution()
passed = 0

for index, (nums, expected) in enumerate(tests, 1):
    try:
        actual = solution.singleNumber(nums.copy())

        if actual == expected:
            passed += 1
            print(f"Test {index:02}: PASS")
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Input: {nums[:30]}")
            print(f"  Expected: {expected}")
            print(f"  Actual: {actual}")

    except Exception as error:
        print(f"Test {index:02}: ERROR - {error}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(tests)} tests passed")
print("=" * 40)

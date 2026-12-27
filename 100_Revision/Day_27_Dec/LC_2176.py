
import random


class Solution:
    def countPairs(self, nums: list[int], k: int) -> int:
        count = 0
        for i in range(0, len(nums)):
            for j in range(i +1, len(nums)):
                if nums[i] == nums[j] and (i * j) % k == 0:
                    count += 1

        return count


# ================= TEST SUITE =================

def expected_answer(nums, k):
    return sum(
        1
        for i in range(len(nums))
        for j in range(i + 1, len(nums))
        if nums[i] == nums[j] and (i * j) % k == 0
    )


test_cases = [
    ([3, 1, 2, 2, 2, 1, 3], 2),
    ([1, 2, 3, 4], 1),
    ([1], 1),
    ([1, 1], 100),
    ([1, 1, 1], 1),
    ([1, 1, 1], 2),
    ([1, 1, 1], 3),
    ([1, 2, 1, 2], 2),
    ([5, 5, 5, 5], 3),
    ([2, 3, 4, 2, 3, 4], 4),
    ([7] * 10, 5),
    ([1, 2, 3, 4, 5], 5),
    ([1, 2, 1, 2, 1], 1),
    ([1, 2, 1, 2, 1], 100),
    ([100, 100, 100], 2),
    ([2, 2, 3, 3, 2, 2], 6),
    ([1] * 100, 1),
    ([1] * 100, 100),
    (list(range(1, 101)), 10),
    ([1, 2] * 50, 7),
]

rng = random.Random(27)

for _ in range(30):
    n = rng.randint(1, 100)
    nums = [rng.randint(1, 10) for _ in range(n)]
    k = rng.randint(1, 100)
    test_cases.append((nums, k))


if __name__ == "__main__":
    solution = Solution()
    passed = 0

    for index, (nums, k) in enumerate(test_cases, 1):
        expected = expected_answer(nums, k)

        try:
            result = solution.countPairs(nums.copy(), k)

            if result == expected:
                passed += 1
                print(f"Test {index}: PASS")
            else:
                print(f"Test {index}: FAIL")
                print(f"  Input: {nums}")
                print(f"  k: {k}")
                print(f"  Expected: {expected}")
                print(f"  Got: {result}")

        except Exception as e:
            print(f"Test {index}: ERROR - {e}")

    print("=" * 45)
    print(f"RESULT: {passed}/{len(test_cases)} tests passed")
    print("=" * 45)

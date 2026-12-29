class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        i = 0
        result = []
        nums.sort()
        while i < len(nums) - 2:
            if i != 0 and nums[i] == nums[i-1]:
                i += 1
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                summ = nums[i] + nums[left] + nums[right]
                if summ < 0:
                    left += 1
                elif summ > 0 :
                    right -= 1

                elif summ == 0:
                    triplet = [nums[i], nums[left], nums[right]]
                    result.append(triplet)
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
            i += 1

        return result
                
                


if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        ([-1, 0, 1, 2, -1, -4], [(-1, -1, 2), (-1, 0, 1)]),
        ([0, 1, 1], []),
        ([0, 0, 0], [(0, 0, 0)]),
        ([0, 0, 0, 0], [(0, 0, 0)]),
        ([1, 2, 3], []),
        ([-1, -2, -3], []),
        ([-1, 0, 1], [(-1, 0, 1)]),
        ([-2, 1, 1], [(-2, 1, 1)]),
        ([-1, -1, 2], [(-1, -1, 2)]),
        ([-2, 0, 2], [(-2, 0, 2)]),

        ([-2, 0, 0, 2, 2], [(-2, 0, 2)]),
        ([-4, -2, -2, 0, 2, 2, 4],
         [(-4, 0, 4), (-4, 2, 2), (-2, -2, 4), (-2, 0, 2)]),

        ([-3, -2, -1, 0, 1, 2, 3],
         [(-3, 0, 3), (-3, 1, 2), (-2, -1, 3),
          (-2, 0, 2), (-1, 0, 1)]),

        ([3, 2, 1, 0, -1, -2, -3],
         [(-3, 0, 3), (-3, 1, 2), (-2, -1, 3),
          (-2, 0, 2), (-1, 0, 1)]),

        ([1, 1, 1, -2, -2], [(-2, 1, 1)]),
        ([-1, -1, -1, 2, 2], [(-1, -1, 2)]),
        ([0, 0, 1, -1], [(-1, 0, 1)]),
        ([0, 0, 0, 1, -1], [(-1, 0, 1), (0, 0, 0)]),
        ([-5, 2, 3], [(-5, 2, 3)]),
        ([-5, 1, 4, 2, 3], [(-5, 1, 4), (-5, 2, 3)]),

        ([-10, 5, 5], [(-10, 5, 5)]),
        ([-100000, 0, 100000], [(-100000, 0, 100000)]),
        ([-100000, 50000, 50000], [(-100000, 50000, 50000)]),
        ([-50000, -50000, 100000], [(-50000, -50000, 100000)]),
        ([100000, 100000, -100000], []),
        ([-4, -1, -1, 0, 1, 2], [(-1, -1, 2), (-1, 0, 1)]),
        ([-2, -1, 1, 2], []),
        ([-3, 1, 2, 3, 0], [(-3, 0, 3), (-3, 1, 2)]),
        ([-6, -3, 0, 3, 6], [(-6, 0, 6), (-3, 0, 3)]),
        ([-8, -4, -2, 0, 2, 4, 8],
         [(-8, 0, 8), (-4, 0, 4), (-2, 0, 2)]),

        ([2, -2, 2, -2, 0, 0], [(-2, 0, 2)]),
        ([4, -2, -2, 0, 0, 0], [(-2, -2, 4), (0, 0, 0)]),
        ([-7, 3, 4, -3, 0, 7],
         [(-7, 0, 7), (-7, 3, 4), (-3, 0, 3)]),

        ([5, -5, 1, -1, 0], [(-5, 0, 5), (-1, 0, 1)]),
        ([9, -4, -5, 2, 3, -2], [(-5, -4, 9), (-5, 2, 3)]),
        ([-9, 4, 5, 0, 9, -4, -5],
         [(-9, 0, 9), (-9, 4, 5), (-5, -4, 9),
          (-5, 0, 5), (-4, 0, 4)]),

        ([1] * 20 + [-2] * 20, [(-2, 1, 1)]),
        ([0] * 50, [(0, 0, 0)]),

        ([-4, -3, -2, -1, 0, 1, 2, 3, 4],
         [(-4, 0, 4), (-4, 1, 3), (-3, -1, 4),
          (-3, 0, 3), (-3, 1, 2), (-2, -1, 3),
          (-2, 0, 2), (-1, 0, 1)]),

        ([100, -100, 50, -50, 0, 25, -25],
         [(-100, 0, 100), (-50, 0, 50), (-25, 0, 25)]),

        # Additional duplicate-handling tests

        ([-2, -2, 4], [(-2, -2, 4)]),
        ([-2, -2, 0, 0, 2, 2], [(-2, 0, 2)]),
        ([-2, 0, 0, 0, 2, 2], [(-2, 0, 2), (0, 0, 0)]),

        ([-4, -4, -4, 0, 1, 3, 4, 8],
         [(-4, -4, 8), (-4, 0, 4), (-4, 1, 3)]),

        ([3, -1, -1, -2, 0, 1, 2],
         [(-2, -1, 3), (-2, 0, 2),
          (-1, -1, 2), (-1, 0, 1)]),

        ([-1, -1, 0, 1, 1, 2, -2],
         [(-2, 0, 2), (-2, 1, 1),
          (-1, -1, 2), (-1, 0, 1)]),

        ([-6, -6, 3, 3, 3, 0, 6],
         [(-6, 0, 6), (-6, 3, 3)]),

        # Stress tests

        ([0] * 3000, [(0, 0, 0)]),
        ([1] * 1500 + [-2] * 1500, [(-2, 1, 1)]),

        ([-3, -3, -3, 1, 2, 3, 0, 0],
         [(-3, 0, 3), (-3, 1, 2)])
    ]

    passed = 0

    for index, (nums, expected) in enumerate(test_cases, 1):
        try:
            actual = sol.threeSum(nums.copy())

            if not isinstance(actual, list):
                print(f"Test {index}: FAIL")
                print("Expected a list, got:", type(actual).__name__)
                continue

            if not all(isinstance(t, list) and len(t) == 3
                       for t in actual):
                print(f"Test {index}: FAIL")
                print("Expected a list of lists containing triplets.")
                continue

            normalized = sorted(
                tuple(sorted(triplet)) for triplet in actual
            )

            if normalized == sorted(expected):
                print(f"Test {index}: PASS")
                passed += 1

            else:
                print(f"Test {index}: FAIL")
                print("Input:", nums if len(nums) <= 30 else
                      f"{nums[:30]}... (length={len(nums)})")
                print("Expected:", expected)
                print("Actual:", actual[:20])

        except Exception as e:
            print(f"Test {index}: ERROR")
            print(f"{type(e).__name__}: {e}")

    print("=" * 50)
    print(f"RESULT: {passed}/{len(test_cases)} tests passed")
    print("=" * 50)
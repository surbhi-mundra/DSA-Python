class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        i = 0
        j = i + 1
        result = []
        nums.sort()

        while i < len(nums):
            j = i+1
            if i != 0 and nums[i] == nums[i-1]:
                i += 1
                continue
            while j < len(nums):
                if j != i+1 and nums[j] == nums[j-1]:
                    j += 1
                    continue
                left = j + 1
                right = len(nums) - 1
                while left < right:
                    summ = nums[i] + nums[j] + nums[left] + nums[right]
                    if summ > target:
                        right -= 1
                    elif summ < target:
                        left += 1
                    elif summ == target:
                        quad = [nums[i], nums[j], nums[left], nums[right]]
                        result.append(quad)
                        left += 1
                        right -= 1
                        while left < right and nums[left] == nums[left-1]:
                            left += 1
                        while left < right and nums[right] == nums[right+1]:
                            right -= 1

                j += 1
            i += 1

        return result



# ==================== TEST CASES ====================

if __name__ == "__main__":
    sol = Solution()

    tests = [
        ([1, 0, -1, 0, -2, 2], 0,
         [(-2, -1, 1, 2), (-2, 0, 0, 2), (-1, 0, 0, 1)]),

        ([2, 2, 2, 2, 2], 8, [(2, 2, 2, 2)]),

        ([0, 0, 0, 0], 0, [(0, 0, 0, 0)]),

        ([0] * 8, 0, [(0, 0, 0, 0)]),

        ([1, 2, 3], 6, []),

        ([1], 1, []),

        ([1, 2], 3, []),

        ([1, 2, 3, 4], 10, [(1, 2, 3, 4)]),

        ([1, 2, 3, 4], 11, []),

        ([-1, -2, -3, -4], -10, [(-4, -3, -2, -1)]),

        ([-1, -2, -3, -4], 0, []),

        ([1, 1, 1, 1], 4, [(1, 1, 1, 1)]),

        ([1, 1, 1, 2], 4, []),

        ([-2, -2, 2, 2], 0, [(-2, -2, 2, 2)]),

        ([-2, -2, -2, 2, 2, 2], 0, [(-2, -2, 2, 2)]),

        ([-3, -1, 0, 2, 4], 2, [(-3, -1, 2, 4)]),

        ([-3, -2, -1, 0, 1, 2, 3], 0,
         [(-3, -2, 2, 3), (-3, -1, 1, 3),
          (-3, 0, 1, 2), (-2, -1, 0, 3),
          (-2, -1, 1, 2)]),

        ([3, 2, 1, 0, -1, -2, -3], 0,
         [(-3, -2, 2, 3), (-3, -1, 1, 3),
          (-3, 0, 1, 2), (-2, -1, 0, 3),
          (-2, -1, 1, 2)]),

        ([-2, -1, 0, 0, 1, 2], 0,
         [(-2, -1, 1, 2), (-2, 0, 0, 2), (-1, 0, 0, 1)]),

        ([-5, -4, -3, -2, -1], -10, [(-4, -3, -2, -1)]),

        ([1, 2, 3, 4, 5], 14, [(2, 3, 4, 5)]),

        ([1, 2, 3, 4, 5], 100, []),

        ([0, 0, 0, 1], 1, [(0, 0, 0, 1)]),

        ([0, 0, 1, 1], 2, [(0, 0, 1, 1)]),

        ([0, 1, 1, 1], 3, [(0, 1, 1, 1)]),

        ([-1, -1, -1, 3], 0, [(-1, -1, -1, 3)]),

        ([-3, 1, 1, 1], 0, [(-3, 1, 1, 1)]),

        ([-4, 0, 2, 2], 0, [(-4, 0, 2, 2)]),

        ([-2, -2, 0, 4], 0, [(-2, -2, 0, 4)]),

        ([-1, 0, 0, 1, 1], 1, [(-1, 0, 1, 1)]),

        ([10**9] * 4, 10**9, []),

        ([-10**9, -10**9, 10**9, 10**9], 0,
         [(-10**9, -10**9, 10**9, 10**9)]),

        ([-10**9, 0, 0, 10**9], 0,
         [(-10**9, 0, 0, 10**9)]),

        ([-10**9, -1, 1, 10**9], 0,
         [(-10**9, -1, 1, 10**9)]),

        ([5] * 20, 20, [(5, 5, 5, 5)]),

        ([5] * 20, 19, []),

        ([-1] * 8 + [1] * 8, 0, [(-1, -1, 1, 1)]),

        ([-2, -1, 0, 1, 2, 3], 3,
         [(-2, 0, 2, 3), (-1, 0, 1, 3)]),

        ([4, -1, -1, 0, 2, -4], 1,
         [(-4, -1, 2, 4)]),

        ([2, 2, 2, 2, 3, 3, 3, 3], 10,
         [(2, 2, 3, 3)])
    ]

    passed = 0

    for idx, (nums, target, expected) in enumerate(tests, 1):
        try:
            actual = sol.fourSum(nums.copy(), target)

            if actual is None:
                print(f"Test {idx}: FAIL - Nothing returned")
                continue

            normalized_actual = sorted(
                tuple(sorted(quad)) for quad in actual
            )

            normalized_expected = sorted(expected)

            if normalized_actual == normalized_expected:
                print(f"Test {idx}: PASS")
                passed += 1
            else:
                print(f"Test {idx}: FAIL")
                print(f"  Input:    {nums}")
                print(f"  Target:   {target}")
                print(f"  Expected: {expected}")
                print(f"  Actual:   {actual}")

        except Exception as e:
            print(f"Test {idx}: ERROR")
            print(f"  Input:  {nums}")
            print(f"  Target: {target}")
            print(f"  Error:  {type(e).__name__}: {e}")

    print("=" * 50)
    print(f"RESULT: {passed}/{len(tests)} tests passed")
    print("=" * 50)
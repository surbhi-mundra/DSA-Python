class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low = 0
        high = len(nums)-1
        return self.func(nums, target, 0, len(nums)-1)
        

        pass
    def func(self, nums, target, low, high):
        mid = (low+high)//2
        
        if low > high:
            return -1
        if nums[mid] > target:
            high = mid-1
            return self.func(nums, target, low, mid-1)
        elif nums[mid] < target:
            low = mid + 1
            return self.func(nums, target, mid+1, high)
        else:
            return mid



    

    
        


# ==================== TEST CASES ====================

if __name__ == "__main__":
    sol = Solution()

    tests = [
        ([-1, 0, 3, 5, 9, 12], 9, 4),
        ([-1, 0, 3, 5, 9, 12], 2, -1),
        ([], 5, -1),
        ([5], 5, 0),
        ([5], 2, -1),
        ([1, 2], 1, 0),
        ([1, 2], 2, 1),
        ([1, 2], 3, -1),
        ([1, 2], 0, -1),
        ([1, 3], 2, -1),

        ([1, 2, 3], 2, 1),
        ([1, 2, 3], 1, 0),
        ([1, 2, 3], 3, 2),
        ([1, 2, 3], 4, -1),
        ([1, 2, 3, 4], 3, 2),
        ([1, 2, 3, 4], 2, 1),
        ([1, 2, 3, 4], 4, 3),
        ([1, 2, 3, 4], 1, 0),
        ([-10, -8, -6, -4, -2], -6, 2),
        ([-10, -8, -6, -4, -2], -5, -1),

        ([-10, -5, 0, 5, 10], 0, 2),
        ([-10, -5, 0, 5, 10], -10, 0),
        ([-10, -5, 0, 5, 10], 10, 4),
        ([-10, -5, 0, 5, 10], -11, -1),
        ([-10, -5, 0, 5, 10], 11, -1),
        ([0], 0, 0),
        ([-1], -1, 0),
        ([-1], 0, -1),
        ([10, 20, 30, 40, 50], 40, 3),
        ([10, 20, 30, 40, 50], 35, -1),

        ([-10**9, 0, 10**9], 10**9, 2),
        ([-10**9, 0, 10**9], -10**9, 0),
        ([-10**9, 0, 10**9], 1, -1),
        (list(range(100)), 99, 99),
        (list(range(100)), 0, 0),
        (list(range(100)), 50, 50),
        (list(range(0, 100, 2)), 37, -1),
        (list(range(0, 100, 2)), 38, 19),
        (list(range(100000)), 99999, 99999),
        (list(range(100000)), 100000, -1),
    ]

    passed = 0

    for idx, (nums, target, expected) in enumerate(tests, 1):
        try:
            input_nums = nums.copy()
            actual = sol.search(input_nums, target)

            if input_nums != nums:
                print(f"Test {idx}: FAIL")
                print("  Original array was modified.")

            elif type(actual) is int and actual == expected:
                print(f"Test {idx}: PASS")
                passed += 1

            else:
                print(f"Test {idx}: FAIL")
                print(f"  Input:    {nums[:20]}")
                print(f"  Length:   {len(nums)}")
                print(f"  Target:   {target}")
                print(f"  Expected: {expected}")
                print(f"  Actual:   {actual}")

        except Exception as e:
            print(f"Test {idx}: ERROR")
            print(f"  Input:  {nums[:20]}")
            print(f"  Target: {target}")
            print(f"  Error:  {type(e).__name__}: {e}")

    print("=" * 50)
    print(f"RESULT: {passed}/{len(tests)} tests passed")
    print("=" * 50)
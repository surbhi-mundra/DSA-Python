
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
#==========OPTIMAL SOLUTION=========
#===================================

        i = 0
        result = []
        nums.sort()
        while i < len(nums):
            if i != 0 or nums[i] == nums[i-1]:
                i += 1
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                summ = nums[i] + nums[left] + nums[right]
                if summ < 0:
                    left += 1
                elif summ > 0:
                    right -= 1
                elif summ == 0:
                    triplet = [nums[i], nums[left], nums[right]]
                    result.append(triplet)
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right+1]:
                        right -= 1 
                    
            i += 1

        return result










        
        
#===========BETTER APPROACH==============
#========================================
        # i = 0
        # j = 1
        # k = float('-inf')
        # result = set()
        
        # while i < len(nums):
        #     j = i+1
        #     sett = set()
        #     while j < len(nums):
        #         k = -(nums[i] + nums[j])
        #         if k in sett:
        #             result.add(tuple(sorted((nums[i], nums[j], k))))
        #         sett.add(nums[j])

        #         j += 1

        #     i += 1

        # return [list(triplet) for triplet in result]









        #========BRUTE FORCE================
        #==========SOLUTON==================
        # i, j, k = 0, 1, 2
        # my_set = set()
        # while i < len(nums):
        #     j = i + 1
        #     while j < len(nums):
        #         k = j + 1
        #         while k < len(nums):
        #             if nums[i] + nums[j] + nums[k] == 0:
        #                 my_set.add(tuple(sorted([nums[i], nums[j], nums[k]])))
        #             k += 1
        #         j += 1
        #     i +=1

        # return [list(triplet) for triplet in my_set]

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        # Basic cases
        ([-1, 0, 1, 2, -1, -4], [(-1,-1,2), (-1,0,1)]),
        ([0, 1, 1], []),
        ([0, 0, 0], [(0,0,0)]),
        ([0, 0, 0, 0], [(0,0,0)]),
        ([1, 2, 3], []),
        ([-1, -2, -3], []),
        ([-1, 0, 1], [(-1,0,1)]),
        ([-2, 1, 1], [(-2,1,1)]),
        ([-1, -1, 2], [(-1,-1,2)]),
        ([-2, 0, 2], [(-2,0,2)]),

        # Duplicates and multiple triplets
        ([-2, 0, 0, 2, 2], [(-2,0,2)]),
        ([-4, -2, -2, 0, 2, 2, 4],
         [(-4,0,4), (-4,2,2), (-2,-2,4), (-2,0,2)]),
        ([-3, -2, -1, 0, 1, 2, 3],
         [(-3,0,3), (-3,1,2), (-2,-1,3), (-2,0,2), (-1,0,1)]),
        ([3, 2, 1, 0, -1, -2, -3],
         [(-3,0,3), (-3,1,2), (-2,-1,3), (-2,0,2), (-1,0,1)]),
        ([1, 1, 1, -2, -2], [(-2,1,1)]),
        ([-1, -1, -1, 2, 2], [(-1,-1,2)]),
        ([0, 0, 1, -1], [(-1,0,1)]),
        ([0, 0, 0, 1, -1], [(-1,0,1), (0,0,0)]),
        ([-5, 2, 3], [(-5,2,3)]),
        ([-5, 1, 4, 2, 3], [(-5,1,4), (-5,2,3)]),

        # Boundary values
        ([-10, 5, 5], [(-10,5,5)]),
        ([-100000, 0, 100000], [(-100000,0,100000)]),
        ([-100000, 50000, 50000], [(-100000,50000,50000)]),
        ([-50000, -50000, 100000], [(-50000,-50000,100000)]),
        ([100000, 100000, -100000], []),

        # Mixed cases
        ([-4, -1, -1, 0, 1, 2], [(-1,-1,2), (-1,0,1)]),
        ([-2, -1, 1, 2], []),
        ([-3, 1, 2, 3, 0], [(-3,0,3), (-3,1,2)]),
        ([-6, -3, 0, 3, 6], [(-6,0,6), (-3,0,3)]),
        ([-8, -4, -2, 0, 2, 4, 8],
         [(-8,0,8), (-4,0,4), (-2,0,2)]),
        ([2, -2, 2, -2, 0, 0], [(-2,0,2)]),
        ([4, -2, -2, 0, 0, 0], [(-2,-2,4), (0,0,0)]),
        ([-7, 3, 4, -3, 0, 7],
         [(-7,0,7), (-7,3,4), (-3,0,3)]),
        ([5, -5, 1, -1, 0], [(-5,0,5), (-1,0,1)]),
        ([9, -4, -5, 2, 3, -2], [(-5,-4,9), (-5,2,3)]),
        ([-9, 4, 5, 0, 9, -4, -5],
         [(-9,0,9), (-9,4,5), (-5,-4,9), (-5,0,5), (-4,0,4)]),

        # Larger and duplicate-heavy cases
        ([1] * 20 + [-2] * 20, [(-2,1,1)]),
        ([0] * 50, [(0,0,0)]),
        (list(range(-4, 5)),
         [(-4,0,4), (-4,1,3), (-3,-1,4), (-3,0,3),
          (-3,1,2), (-2,-1,3), (-2,0,2), (-1,0,1)]),
        ([100, -100, 50, -50, 0, 25, -25],
         [(-100,0,100), (-50,0,50), (-25,0,25)]),
    ]

    passed = 0

    for i, (nums, expected) in enumerate(test_cases, 1):
        try:
            actual = sol.threeSum(nums.copy())

            normalized = sorted(
                tuple(sorted(triplet))
                for triplet in actual
            )

            if normalized == sorted(expected):
                print(f"Test {i}: PASS")
                passed += 1
            else:
                print(f"Test {i}: FAIL")
                print(f"  Input:    {nums}")
                print(f"  Expected: {expected}")
                print(f"  Actual:   {actual}")

        except Exception as e:
            print(f"Test {i}: ERROR")
            print(f"  Input: {nums}")
            print(f"  Error: {type(e).__name__}: {e}")

    print("=" * 45)
    print(f"RESULT: {passed}/{len(test_cases)} tests passed")
    print("=" * 45)


class Solution:
    def unionArray(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
        n = len(nums1)
        m = len(nums2)
        i, j = 0, 0
        result = []

        while i < n and j < m :
            if nums1[i] <= nums2[j]:
                if len(result) == 0 or result[-1] != nums1[i]:
                    result.append(nums1[i])

                i += 1

            else:
                if len(result) == 0 or result[-1] != nums2[j] :
                    result.append(nums2[j])

                j += 1

        while i < n:
            if len(result) == 0 or result[-1] != nums1[i] :
                result.append(nums1[i])
            
            i += 1

        while j < m:
            if len(result) == 0 or result[-1] != nums2[j] :
                result.append(nums2[j])

            j += 1

        return result





# ================= TEST CASES =================

test_cases = [
    ([], []),
    ([], [1]),
    ([1], []),
    ([1], [1]),
    ([1], [2]),
    ([2], [1]),
    ([1, 2, 3], [2, 3, 4]),
    ([1, 1, 2], [2, 2, 3]),
    ([1, 1], [1, 1]),
    ([1, 2, 3], [4, 5, 6]),
    ([4, 5, 6], [1, 2, 3]),
    ([1, 3, 5], [2, 4, 6]),
    ([1, 2, 3], [1, 2, 3]),
    ([1, 1, 1], [2, 2, 2]),
    ([0, 0, 0], [0, 0]),
    ([-5, -3, -1], [-4, -2, 0]),
    ([-3, -2, -1], [-3, -2, -1]),
    ([-2, 0, 2], [-1, 0, 1]),
    ([1, 2], [1, 2, 3, 4, 5]),
    ([1, 2, 3, 4, 5], [1, 2]),
    ([1], [1, 1, 1, 2, 3]),
    ([1, 1, 1, 2, 3], [1]),
    ([], [1, 1, 2, 2]),
    ([1, 1, 2, 2], []),
    ([1, 2, 2, 3], [2, 3, 3, 4]),
    ([1, 3, 3, 5], [1, 2, 4, 5]),
    ([0, 1, 2], [0, 1, 2, 3]),
    ([-100000, 0], [0, 100000]),
    ([2, 2, 4, 4], [1, 1, 3, 3]),
    ([1, 2, 5, 5], [3, 4, 5, 5]),
    ([7] * 100, [7] * 200),
    ([0] * 100, [1] * 100),
    (list(range(100)), list(range(100))),
    (list(range(100)), list(range(50, 150))),
    (list(range(0, 100, 2)), list(range(1, 100, 2))),
    (list(range(-100, 0)), list(range(0, 100))),
    (list(range(1000)), [500]),
    ([500], list(range(1000))),
    (list(range(10000)), list(range(5000, 15000))),
    ([1] * 10000, [2] * 10000)
]

passed = 0

for index, (arr1, arr2) in enumerate(test_cases, 1):
    nums1 = arr1.copy()
    nums2 = arr2.copy()

    expected = sorted(set(arr1 + arr2))

    try:
        result = Solution().unionArray(nums1, nums2)

        if (
            result == expected
            and nums1 == arr1
            and nums2 == arr2
        ):
            passed += 1
            print(f"Test {index}: PASSED")
        else:
            print(f"Test {index}: FAILED")
            print(f"  nums1:    {arr1[:20]}")
            print(f"  nums2:    {arr2[:20]}")
            print(f"  Expected: {expected[:20]}")
            print(f"  Got:      {result}")

    except Exception as e:
        print(f"Test {index}: ERROR - {e}")

print(f"\nTotal: {passed}/{len(test_cases)} passed")

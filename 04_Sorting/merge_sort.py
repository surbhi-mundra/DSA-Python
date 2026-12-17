# class Solution:
#     def sortArray(self, nums: list[int]) -> list[int]:
#         def merge_sort(arr):
#             if len(arr) <= 1:
#                 return arr
#             mid = len(arr) // 2

#             left_arr = arr[:mid]
#             right_arr = arr[mid:]

#             left = merge_sort(left_arr)
#             right = merge_sort(right_arr)

#             return merge_sorted_array(left, right)

        

#         def merge_sorted_array(left, right):
#             result = []
#             i = 0
#             j = 0
#             while i < len(left) and j < len(right):
#                 if left[i] <= right[j]:
#                     result.append(left[i])
#                     i += 1
                        
#                 else:
#                     result.append(right[j])
#                     j += 1
        
                    
                
#             result.extend(left[i::])
#             result.extend(right[j::])
                
#             return result

#         return merge_sort(nums)


class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:

        if len(nums) <= 1:
            return nums

        mid = len(nums) // 2

        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        return self.merge(left, right)

    def merge(self, left, right):
        result = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result




# ==========================================
# Automated Test Cases
# ==========================================

if __name__ == "__main__":
    import random
    from time import perf_counter

    sol = Solution()
    rng = random.Random(42)

    test_cases = [
        # Basic unsorted arrays
        [5, 7, 8, 4, 1, 6, 9, 2],
        [5, 2, 3, 1],
        [3, 1, 2],
        [9, 4, 7, 1, 3],
        [38, 27, 43, 3, 9, 82, 10],

        # Empty and single-element arrays
        [],
        [1],
        [0],
        [-5],

        # Two-element arrays
        [2, 1],
        [1, 2],
        [5, 5],

        # Already sorted arrays
        [1, 2, 3, 4, 5],
        [-5, -3, -1, 0, 2],
        list(range(100)),

        # Reverse sorted arrays
        [5, 4, 3, 2, 1],
        [10, 8, 6, 4, 2, 0],
        list(range(100, 0, -1)),

        # Duplicate elements
        [5, 2, 3, 1, 2, 0, 0],
        [4, 4, 4, 4],
        [2, 1, 2, 1, 2, 1],
        [0, 0, 0, 0, 0],
        [3, 3, 2, 2, 1, 1],

        # Negative and mixed integers
        [-3, -1, -5, -2, -4],
        [-5, 3, 0, -2, 7, -1],
        [0, -1, 1, -2, 2],
        [-10, -10, 5, 5, 0],

        # Odd and even lengths
        [7, 3, 9, 1, 5, 2, 8],
        [6, 2, 8, 4, 1, 9],
        [11, 3, 7, 2, 9, 5, 1, 8, 4],

        # Extreme integer values
        [10**9, -10**9, 0],
        [2147483647, -2147483648, 1, -1],
        [10**9, 10**9, -10**9, -10**9],

        # Large and stress test cases
        [7] * 1000,
        list(range(1000, 0, -1)),
        list(range(10000)),
        list(range(10000, 0, -1)),
        [rng.randint(-1000, 1000) for _ in range(1000)],
        [rng.randint(-10000, 10000) for _ in range(10000)],
        [rng.randint(-50000, 50000) for _ in range(50000)],
    ]

    passed = 0
    total_time = 0

    for i, nums in enumerate(test_cases, 1):

        original = nums.copy()
        expected = sorted(original)

        try:
            start = perf_counter()
            actual = sol.sortArray(nums)
            elapsed = perf_counter() - start

            total_time += elapsed

            if actual == expected:
                print(
                    f"Test {i}: PASSED | "
                    f"Size: {len(original)} | "
                    f"Time: {elapsed:.6f}s"
                )
                passed += 1

            else:
                print(f"Test {i}: FAILED")
                print(f"Input:    {original[:20]}")
                print(f"Expected: {expected[:20]}")

                if isinstance(actual, list):
                    print(f"Actual:   {actual[:20]}")
                    print(f"Expected length: {len(expected)}")
                    print(f"Actual length:   {len(actual)}")
                else:
                    print(f"Actual:   {actual}")

        except Exception as e:
            print(f"Test {i}: FAILED")
            print(f"Error: {type(e).__name__}: {e}")

    print("-" * 60)
    print(f"Passed: {passed}/{len(test_cases)}")
    print(f"Total execution time: {total_time:.6f}s")
    print("-" * 60)
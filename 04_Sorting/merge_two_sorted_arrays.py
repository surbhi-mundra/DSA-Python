class Solution:
    def merge(self, left: list[int], right: list[int]) -> list[int]:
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

            
        
        result.extend(left[i::])
        result.extend(right[j::])
        
        return result


# ==========================================
# Automated Test Cases
# ==========================================

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        # Basic cases
        ([1, 2, 3, 4], [1, 1, 3, 4, 5, 6, 7]),
        ([1, 3, 5], [2, 4, 6]),
        ([1, 2, 3], [4, 5, 6]),
        ([4, 5, 6], [1, 2, 3]),

        # Empty arrays
        ([], []),
        ([], [1, 2, 3]),
        ([1, 2, 3], []),
        ([], [0]),
        ([0], []),

        # Single elements
        ([1], [2]),
        ([2], [1]),
        ([5], [5]),

        # Duplicate elements
        ([1, 1, 1], [1, 1, 1]),
        ([1, 2, 2, 3], [2, 2, 4]),
        ([0, 0, 0], [0, 0]),

        # Negative numbers
        ([-5, -3, -1], [-4, -2, 0]),
        ([-10, -5], [-8, -3]),
        ([-5, -2, 0], [1, 3, 5]),
        ([-3, 0, 3], [-2, 0, 2]),

        # Unequal lengths
        ([1], [2, 3, 4, 5, 6]),
        ([1, 2, 3, 4, 5], [6]),
        ([10], [1, 2, 3, 4, 5]),
        ([2, 4, 6, 8, 10], [1]),
        ([1, 5, 9], [2, 3, 4, 6, 7, 8, 10]),

        # Extreme values
        ([-10**9], [10**9]),
        ([-10**9, 0, 10**9], [-10**9, 0, 10**9]),

        # Large arrays
        (list(range(0, 1000, 2)),
         list(range(1, 1000, 2))),

        (list(range(1000)), [1001]),

        ([0] * 1000, [0] * 1000),

        (list(range(0, 100000, 2)),
         list(range(1, 100000, 2))),
    ]

    passed = 0

    for i, (left, right) in enumerate(test_cases, 1):

        original_left = left.copy()
        original_right = right.copy()

        expected = sorted(left + right)

        try:
            actual = sol.merge(left, right)

            if left != original_left or right != original_right:
                print(f"Test {i}: FAILED")
                print("Reason: Input arrays were modified")

            elif not isinstance(actual, list):
                print(f"Test {i}: FAILED")
                print(f"Expected type: list")
                print(f"Actual type: {type(actual).__name__}")

            elif actual is left or actual is right:
                print(f"Test {i}: FAILED")
                print("Reason: Return a new list")

            elif actual == expected:
                print(f"Test {i}: PASSED")
                passed += 1

            else:
                print(f"Test {i}: FAILED")
                print(f"Left:     {original_left[:20]}")
                print(f"Right:    {original_right[:20]}")
                print(f"Expected: {expected[:20]}")
                print(f"Actual:   {actual[:20]}")
                print(f"Expected length: {len(expected)}")
                print(f"Actual length:   {len(actual)}")

        except Exception as e:
            print(f"Test {i}: FAILED")
            print(f"Error: {type(e).__name__}: {e}")

    print("-" * 50)
    print(f"Passed: {passed}/{len(test_cases)}")
    print("-" * 50)
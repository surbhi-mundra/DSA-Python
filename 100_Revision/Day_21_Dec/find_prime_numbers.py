
class Solution:
    def isPrime(self, n: int) -> bool:
        i = 2
        if n <= 1:
            return False
        else:
            while i <= n // 2:
                if n % i == 0:
                    return False
                else:
                    i += 1
            return True

    def findPrimes(self, nums: list[int]) -> list[int]:
        result = []
        i = 0
        while i < len(nums):
            if self.isPrime(nums[i]) == True:
                result.append(nums[i])

            i += 1

        return result




# ==========================================
# TEST CASES — DO NOT MODIFY
# ==========================================

# Part A: 20 individual prime tests

prime_tests = [
    (-10, False),
    (-1, False),
    (0, False),
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (7, True),
    (9, False),
    (11, True),
    (15, False),
    (17, True),
    (25, False),
    (29, True),
    (49, False),
    (97, True),
    (100, False),
    (997, True),
    (1024, False),
]


# Part B: 40 array tests

array_tests = [
    # Basic cases
    ([1, 2, 3, 4, 5, 6, 7], [2, 3, 5, 7]),
    ([-3, 0, 1, 4, 6, 8], []),
    ([7, 2, 7, 4, 3], [7, 2, 7, 3]),
    ([2, 3, 5, 7], [2, 3, 5, 7]),
    ([4, 6, 8, 10], []),
    ([10, 11, 12, 13], [11, 13]),
    ([13, 12, 11, 10], [13, 11]),
    ([9, 7, 5, 3, 1], [7, 5, 3]),
    ([1, 4, 7, 10], [7]),
    ([2, 4, 6, 8], [2]),

    # Edge cases
    ([], []),
    ([0], []),
    ([1], []),
    ([2], [2]),
    ([3], [3]),
    ([4], []),
    ([-2], []),
    ([-7, -5, -3, -2], []),
    ([0, 1, 2], [2]),
    ([2, 1, 0], [2]),

    # Repeated elements
    ([2, 2, 2], [2, 2, 2]),
    ([4, 4, 4], []),
    ([3, 4, 3, 4], [3, 3]),
    ([7, 7, 1, 7], [7, 7, 7]),
    ([11, 11, 12, 13], [11, 11, 13]),
    ([0, 0, 2, 0, 2], [2, 2]),
    ([5, 3, 5, 3], [5, 3, 5, 3]),
    ([1, 1, 1, 1], []),

    # Mixed and larger values
    ([25, 29, 49, 97], [29, 97]),
    ([97, 100, 101], [97, 101]),
    ([997, 999, 1000], [997]),
    ([121, 127, 143], [127]),
    ([169, 173, 175], [173]),
    ([-11, 11, -13, 13], [11, 13]),
    ([1009, 1024, 1013], [1009, 1013]),

    # Larger arrays
    (list(range(11)), [2, 3, 5, 7]),
    (list(range(20)), [2, 3, 5, 7, 11, 13, 17, 19]),
    ([2] * 100, [2] * 100),
    ([4] * 100, []),
    ([2, 4, 3, 6] * 50, [2, 3] * 50),
]


solution = Solution()
prime_passed = 0
array_passed = 0

print("=" * 40)
print("PART A: isPrime()")
print("=" * 40)

for index, (n, expected) in enumerate(prime_tests, 1):
    try:
        result = solution.isPrime(n)

        if type(result) is bool and result == expected:
            print(f"Test {index:02}: PASS")
            prime_passed += 1
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Input:    {n}")
            print(f"  Expected: {expected}")
            print(f"  Received: {result}")

    except Exception as error:
        print(f"Test {index:02}: ERROR")
        print(f"  {type(error).__name__}: {error}")


print("\n" + "=" * 40)
print("PART B: findPrimes()")
print("=" * 40)

for index, (nums, expected) in enumerate(array_tests, 1):
    try:
        original = nums.copy()
        result = solution.findPrimes(nums)

        if result == expected and nums == original:
            print(f"Test {index:02}: PASS")
            array_passed += 1
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Input:    {original}")
            print(f"  Expected: {expected}")
            print(f"  Received: {result}")

            if nums != original:
                print("  ERROR: Original array modified")

    except Exception as error:
        print(f"Test {index:02}: ERROR")
        print(f"  {type(error).__name__}: {error}")


print("\n" + "=" * 40)
print(f"Prime function: {prime_passed}/20")
print(f"Array function: {array_passed}/40")
print(f"TOTAL RESULT: {prime_passed + array_passed}/60")
print("=" * 40)

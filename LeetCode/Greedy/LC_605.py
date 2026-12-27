
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        i = 0
        j = 0
        while i < len(flowerbed):
            if flowerbed[i] == 0:
                if i == 0 or flowerbed[i-1] == 0:
                    if i == len(flowerbed) - 1 or flowerbed[i+1] == 0:
                        flowerbed[i] = 1
                        j += 1
                        
            i += 1

            if j >= n:
                return True
        return False


# ================= TEST CASES =================

tests = [
    ([1, 0, 0, 0, 1], 1, True),
    ([1, 0, 0, 0, 1], 2, False),
    ([0], 1, True),
    ([1], 1, False),
    ([0], 0, True),
    ([1], 0, True),
    ([0, 0], 1, True),
    ([0, 0], 2, False),
    ([1, 0], 1, False),
    ([0, 1], 1, False),
    ([0, 0, 0], 2, True),
    ([0, 0, 0], 3, False),
    ([1, 0, 1], 1, False),
    ([1, 0, 1], 0, True),
    ([0, 1, 0], 1, False),
    ([0, 0, 1], 1, True),
    ([1, 0, 0], 1, True),
    ([0, 0, 0, 0], 2, True),
    ([0, 0, 0, 0], 3, False),
    ([1, 0, 0, 1], 1, False),
    ([0, 0, 1, 0, 0], 2, True),
    ([0, 0, 1, 0, 0], 3, False),
    ([0, 1, 0, 1, 0], 1, False),
    ([1, 0, 1, 0, 1], 1, False),
    ([0, 0, 0, 0, 0], 3, True),
    ([0, 0, 0, 0, 0], 4, False),
    ([1, 0, 0, 0, 0, 1], 2, False),
    ([1, 0, 0, 0, 0, 0, 1], 2, True),
    ([0, 0, 1, 0, 0, 0, 1], 2, True),
    ([0, 0, 1, 0, 0, 0, 1], 3, False),
    ([1, 0, 0, 0, 1, 0, 0], 2, True),
    ([1, 0, 0, 0, 1, 0, 0], 3, False),
    ([0, 0, 0, 1, 0, 0, 0], 2, True),
    ([0, 0, 0, 1, 0, 0, 0], 3, False),
    ([1, 0] * 10000, 1, False),
    ([1, 0] * 10000, 0, True),
    ([0] * 20000, 10000, True),
    ([0] * 20000, 10001, False),
    ([0] * 19999, 10000, True),
    ([0] * 19999, 10001, False),
]


# ================= TEST RUNNER =================

solution = Solution()
passed = 0

for index, (flowerbed, n, expected) in enumerate(tests, 1):
    try:
        actual = solution.canPlaceFlowers(flowerbed.copy(), n)

        if actual is expected:
            passed += 1
            print(f"Test {index:02}: PASS")
        else:
            print(f"Test {index:02}: FAIL")
            print(f"  Flowerbed: {flowerbed[:30]}")
            print(f"  n: {n}")
            print(f"  Expected: {expected}")
            print(f"  Actual: {actual}")

    except Exception as error:
        print(f"Test {index:02}: ERROR - {error}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(tests)} tests passed")
print("=" * 40)

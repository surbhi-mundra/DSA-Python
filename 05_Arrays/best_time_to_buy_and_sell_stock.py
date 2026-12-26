
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        max_profit = 0
        i = 0
        j = 1
        n = len(prices)
        while j < n:
            if prices[i] < min_price:
                min_price = prices[i]

            if prices[i] > prices[j]:
                min_price = min(min_price, prices[j])

            if prices[j] > prices[i]:
                max_profit = max(max_profit, prices[j] - min_price)

            i += 1
            j += 1

        return max_profit

 




# ================= TEST CASES =================

test_cases = [
    # Basic cases
    ([7, 1, 5, 3, 6, 4], 5),
    ([7, 6, 4, 3, 1], 0),
    ([1, 2, 3, 4, 5], 4),
    ([5, 4, 3, 2, 1], 0),
    ([2, 4, 1], 2),

    # Single element
    ([1], 0),
    ([0], 0),
    ([10000], 0),

    # Two elements
    ([1, 2], 1),
    ([2, 1], 0),
    ([5, 5], 0),
    ([0, 10000], 10000),
    ([10000, 0], 0),

    # Repeated prices
    ([3, 3, 3, 3], 0),
    ([1, 1, 5, 5], 4),
    ([5, 5, 1, 1], 0),
    ([2, 2, 1, 1, 4, 4], 3),
    ([0, 0, 0, 0], 0),

    # Mixed cases
    ([3, 8, 1, 5], 5),
    ([10, 2, 8, 1, 7], 6),
    ([9, 1, 2, 3, 8], 7),
    ([1, 10, 0, 5], 9),
    ([5, 1, 5, 1, 5], 4),
    ([6, 3, 8, 2, 9], 7),
    ([10, 9, 8, 7, 20], 13),
    ([4, 2, 1, 7, 3, 9], 8),
    ([8, 6, 7, 3, 4, 2], 1),
    ([2, 10, 1, 3, 4], 8),
    ([3, 2, 6, 5, 0, 3], 4),
    ([9, 7, 4, 1, 2], 1),

    # Boundary cases
    ([0, 1, 0, 10000], 10000),
    ([10000, 9999, 10000], 1),
    ([10000, 0, 9999], 9999),
    ([9999, 10000, 0], 1),
    ([1, 10000, 0, 9998], 9999),
    ([0, 5, 0, 5, 0], 5),

    # Stress tests
    ([7] * 100000, 0),
    (list(range(10001)), 10000),
    (list(range(10000, -1, -1)), 0),
    ([5000] * 99998 + [0, 10000], 10000),
]


# ================= TEST RUNNER =================

solution = Solution()
passed = 0

for i, (prices, expected) in enumerate(test_cases, 1):
    try:
        original = prices.copy()
        result = solution.maxProfit(prices)

        if result == expected and prices == original:
            print(f"Test {i}: PASS")
            passed += 1
        else:
            print(f"Test {i}: FAIL")

            if len(original) <= 30:
                print(f"  Input:    {original}")
            else:
                print(f"  Input length: {len(original)}")

            print(f"  Expected: {expected}")
            print(f"  Got:      {result}")

            if prices != original:
                print("  Error: Original array was modified")

    except Exception as e:
        print(f"Test {i}: ERROR - {e}")

print("\n" + "=" * 40)
print(f"RESULT: {passed}/{len(test_cases)} tests passed")
print("=" * 40)

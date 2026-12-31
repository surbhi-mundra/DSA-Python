class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low = len(nums)-1
        high = 0
        while low >= high:
            mid = (low+high)//2
            if nums[mid] < target:
                low = mid-1
            elif nums[mid] > target:
                high = mid+1
            else:
                return mid
        return -1

# ==================== TEST INFRASTRUCTURE ====================

class AccessLimitExceeded(Exception):
    pass


class GuardedArray(list):
    def __init__(self, values, limit):
        super().__init__(values)
        self.accesses = 0
        self.limit = limit

    def __getitem__(self, index):
        if isinstance(index, slice):
            raise AssertionError("Array slicing is prohibited")

        self.accesses += 1

        if self.accesses > self.limit:
            raise AccessLimitExceeded(
                f"Exceeded {self.limit} element accesses"
            )

        return super().__getitem__(index)

    def __iter__(self):
        raise AssertionError("Full array iteration is prohibited")

    def __reversed__(self):
        raise AssertionError("Reversing is prohibited")

    def __contains__(self, value):
        raise AssertionError("Membership search is prohibited")

    def index(self, *args):
        raise AssertionError("Built-in index() is prohibited")

    def count(self, *args):
        raise AssertionError("Built-in count() is prohibited")

    def copy(self):
        raise AssertionError("Copying is prohibited")

    def _deny_mutation(self, *args, **kwargs):
        raise AssertionError("Input modification is prohibited")

    __setitem__ = _deny_mutation
    __delitem__ = _deny_mutation
    __iadd__ = _deny_mutation
    __imul__ = _deny_mutation
    append = _deny_mutation
    extend = _deny_mutation
    insert = _deny_mutation
    remove = _deny_mutation
    pop = _deny_mutation
    clear = _deny_mutation
    sort = _deny_mutation
    reverse = _deny_mutation


# ==================== TEST CASES ====================

if __name__ == "__main__":
    sol = Solution()

    tests = [
        # Standard correctness
        ([90, 72, 56, 38, 23, 16, 8, 5, 2], 23, 4),
        ([50, 40, 30, 20, 10], 35, -1),
        ([9, 7, 5, 3, 1], 9, 0),
        ([9, 7, 5, 3, 1], 1, 4),
        ([9, 7, 5, 3, 1], 5, 2),

        # Boundary traps
        ([], 5, -1),
        ([7], 7, 0),
        ([7], 6, -1),
        ([7], 8, -1),
        ([0], 0, 0),
        ([-5], -5, 0),
        ([10, 2], 10, 0),
        ([10, 2], 2, 1),
        ([10, 2], 6, -1),
        ([10, 2], 11, -1),
        ([10, 2], 1, -1),

        # Negative and mixed integers
        ([-1, -3, -5, -7, -9], -7, 3),
        ([-1, -3, -5, -7, -9], -4, -1),
        ([10, 5, 0, -5, -10], 0, 2),
        ([10, 5, 0, -5, -10], -10, 4),
        ([10, 5, 0, -5, -10], -11, -1),
        ([10, 5, 0, -5, -10], 11, -1),

        # Irregular gaps
        ([1000, 99, 98, 7, 3, -400], 98, 2),
        ([1000, 99, 98, 7, 3, -400], 97, -1),
        ([1000, 99, 98, 7, 3, -400], -400, 5),
        ([100, 99, 1, -1, -100], 1, 2),
        ([100, 99, 1, -1, -100], 0, -1),

        # Extreme integer values
        ([10**18, 0, -10**18], 10**18, 0),
        ([10**18, 0, -10**18], -10**18, 2),
        ([10**18, 0, -10**18], 1, -1),

        # Pointer-crossing traps
        ([8, 6, 4, 2], 3, -1),
        ([8, 6, 4, 2], 7, -1),
        ([8, 6, 4, 2], 4, 2),
        ([8, 6, 4, 2], 6, 1),
        ([11, 10, 9], 8, -1),
        ([11, 10, 9], 12, -1),

        # Stress and complexity tests
        (list(range(10000, 0, -1)), 1, 9999),
        (list(range(10000, 0, -1)), 10000, 0),
        (list(range(10000, 0, -1)), 0, -1),
        (list(range(10000, 0, -1)), 10001, -1),

        (list(range(100000, 0, -1)), 1, 99999),
        (list(range(100000, 0, -1)), 100000, 0),
        (list(range(100000, 0, -1)), 37421, 62579),
        (list(range(100000, 0, -1)), 0, -1),

        (list(range(200000, 0, -2)), 199998, 1),
        (list(range(200000, 0, -2)), 123456, 38272),
        (list(range(200000, 0, -2)), 123457, -1),

        (list(range(500000, -500001, -1)), -500000, 1000000),
        (list(range(500000, -500001, -1)), 500000, 0),
        (list(range(500000, -500001, -1)), -500001, -1),
    ]

    passed = 0

    for idx, (nums, target, expected) in enumerate(tests, 1):

        # Allow multiple comparisons per midpoint.
        # Reject excessive element accesses.
        limit = 3 * len(nums).bit_length() + 3

        guarded = GuardedArray(nums, limit)

        try:
            actual = sol.search(guarded, target)

            if type(actual) is not int or actual != expected:
                print(f"Test {idx}: FAIL — Incorrect result")
                print(f"  Input:    {nums[:15]}")
                print(f"  Length:   {len(nums)}")
                print(f"  Target:   {target}")
                print(f"  Expected: {expected}")
                print(f"  Actual:   {actual}")

            elif guarded != nums:
                print(f"Test {idx}: FAIL — Input modified")

            else:
                passed += 1
                print(
                    f"Test {idx}: PASS | "
                    f"Accesses: {guarded.accesses}/{limit}"
                )

        except AccessLimitExceeded as e:
            print(f"Test {idx}: FAIL — Efficiency violation")
            print(f"  Length: {len(nums)}")
            print(f"  Target: {target}")
            print(f"  Reason: {e}")

        except Exception as e:
            print(f"Test {idx}: ERROR")
            print(f"  Input:  {nums[:15]}")
            print(f"  Target: {target}")
            print(f"  Error:  {type(e).__name__}: {e}")

    print("=" * 60)
    print(f"RESULT: {passed}/{len(tests)} tests passed")
    print("=" * 60)
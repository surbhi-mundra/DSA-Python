## December 17, 2026 — Merge Sort

### Mistakes
- Used the original array instead of the current recursive subarray.
- Attempted floor division on a list instead of its length.
- Forgot to return the merged result from the recursive function.
- Defined helper functions without initiating their execution.
- Placed a return statement before a helper function definition, making it unreachable.

### Concepts to revise
- Nested functions and scope
- Function execution order
- Return statements and return values
- Communication between multiple functions
- Recursive call stack

### Key takeaway
Before writing a program involving multiple functions, identify:
1. What each function receives.
2. What each function does.
3. What each function returns.
4. Which function calls which.
5. Where execution begins and ends.

### Revision
Reimplement Merge Sort independently after 2–3 days without referring to previous code.

Final result: 40/40 test cases passed with debugging assistance.

## December 22, 2026 — Mistake Log

### LC 3545 — Minimum Deletions for At Most K Distinct Characters

- Forgot to increment `i` during frequency counting, causing an infinite loop.
- Misinterpreted `k` as the number of distinct characters to remove.
- Used `sorted(freq)` instead of `sorted(freq.values())`.
- Tried using the dictionary method `.values()` on a list.
- Forgot to reset the pointer before starting the second loop.
- Confused assignment (`=`) with accumulation (`+=`).

**Key learnings:**
- `len(freq)` returns the number of distinct characters.
- `sorted(freq.values())` returns a sorted list of frequencies.
- Access list elements using indexing.
- Check the return type of a function before performing further operations.

**Result:** 936/936 passed — implementation assisted.

**Revision date:** December 25, 2026.

### Sum of Even Elements

- Passed the index `i` instead of the element `nums[i]` to the helper method.
- Added the index instead of the actual element.
- Forgot to increment the pointer, causing an infinite loop.
- Added an unnecessary, unreachable method call after return statements.

**Key learnings:**
- Use `self.method_name(argument)` to call another instance method.
- A helper method's returned Boolean can be used directly in a condition.
- Statements after an unconditional return are unreachable.
- Ensure pointer movement occurs regardless of the condition.

**Result:** 60/60 passed — corrected with guidance.

### Recurring weaknesses

- Pointer initialization, movement and resetting.
- Index vs. actual element.
- Python data types and their supported methods.
- Function calls and return values.
- Translating correct logical reasoning into Python implementation.
## December 23–24, 2026 — Revision and Learnings

### Quick Sort — 50/50 passed
- Understand the separate responsibilities of sortArray(), quickSort(), and partition().
- Distinguish between the public method and internal helper methods.
- Understand self, parameters, arguments, type hints and return values.
- Understand how recursive calls modify the same mutable list.
- Verify recursive boundaries and base cases.
- In-place partitioning uses O(1) extra space, excluding recursion.
- Recursion stack: O(log n) average, O(n) worst case.

### Find Prime Numbers in Array — 60/60 passed
- Do not return True before checking all possible divisors.
- A return statement immediately terminates the function.
- Understand where to place increments and return statements.
- Handle cases where the loop never executes, such as 2 and 3.
- Correctly pass array elements rather than indices to helper methods.
- Nested function calls can multiply time complexity.
- Revise square-root optimization for prime checking.

### LC 2176 — Count Equal and Divisible Pairs — 50/50 passed
- Reset the inner pointer for every new outer iteration.
- Understand the independent responsibilities of nested loops.
- Place increments at the correct indentation level.
- Distinguish between comparing elements and comparing indices.
- Time complexity: O(n^2).
- Auxiliary space complexity: O(1).

### Largest Element — 40/40 passed
- Avoid initializing the maximum to zero when negatives are allowed.
- Increment the traversal pointer exactly once per iteration.
- Do not skip elements accidentally.
- Avoid repeatedly calculating an unchanged maximum inside a loop.

### Second Largest Distinct Element — 40/40 passed
- Distinctness is independent of whether numbers are positive or negative.
- Update the previous largest before updating the largest.
- A new second largest must be smaller than the largest but greater than the current second largest.
- Avoid unnecessary special cases for arrays of length two.
- Duplicate elements do not necessarily mean no second largest exists.
- Negative infinity represents an answer not yet found.
- Minus one is the required output when no second largest exists.
- Never replace negative infinity with minus one prematurely.
- Perform final validation after the entire traversal.
- Counter, sets and sorting are unnecessary for this approach.
- Incorrect indentation can break an otherwise correct algorithm.

### Recurring Weaknesses
- Indentation and execution order.
- Placement of return statements.
- Pointer initialization, resetting and increments.
- Function arguments and helper method calls.
- Mutable references and in-place implementation.
- Premature edge-case handling.
- Translating correct intuition into executable Python.

### Learning Rules
- Dry run before implementation.
- Dry run failed test cases before changing code.
- Understand why a condition is needed before adding it.
- Avoid introducing unnecessary libraries or data structures.
- Reattempt questions solved with assistance.
- Complete 45 minutes of Python Fluency daily.

## December 24, 2026 — Mistakes & Learnings

### Selection Sort
- Confused minimum value with minimum index.
- Swapping must occur after completing the inner traversal.
- Update the correct variable when a new minimum is found.

### Second Largest Element
- Do not replace sentinel values before completing traversal.
- Handle arrays with no second distinct element.
- Consider negative numbers when initializing maximum values.

### Check if Array Is Sorted
- One correctly ordered pair does not prove the entire array is sorted.
- Return True only after successful traversal.
- Check the boundary of the pointer accessing the next element.

### Remove Duplicates
- Removing an element shifts subsequent elements to the left.
- Avoid incrementing the same pointer twice in one iteration.
- Use condition inversion to eliminate unnecessary branches.
- In-place modification differs from reassigning a list.
- The last unique element's index plus one gives the unique element count.

### Right Rotate by One
- Right shifting requires copying elements from index i to i + 1.
- Traverse backwards to prevent overwriting unprocessed values.
- Guard clauses must execute before potentially invalid operations.
- A bare return exits a function without returning a meaningful value.

### Right Rotate by K
- Normalize rotations using k % n.
- Check for an empty array before modulo or indexing operations.
- Helper functions can modify the original mutable list.
- Three reversals achieve rotation in O(n) time and O(1) auxiliary space.

### Move Zeroes
- Understand the independent responsibilities of each pointer.
- Two independent if statements can both execute in the same iteration.
- Preserve the relative order of non-zero elements.
- Passing sample tests does not guarantee full submission acceptance.

### Linear Search
- Return the index immediately when the target is found.
- Return -1 only after unsuccessful traversal.

### Merge Sorted Arrays Without Duplicates
- Short-circuit evaluation follows left-to-right execution.
- Check whether the result list is empty before accessing result[-1].
- Increment pointers even when duplicate elements are skipped.
- Compare each pointer against the length of its own array.

### Recurring Weaknesses
- Execution order and indentation.
- Pointer initialization and progression.
- Edge-case placement.
- Function calls and arguments.
- Premature returns.
- Index versus value confusion.

### Progress
- Selection Sort revision: 50/50.
- Second Largest Element: 40/40.
- Check Sorted Array: 40/40.
- Remove Duplicates: 40/40.
- Right Rotate by One: 40/40.
- Right Rotate by K: 50/50.
- Move Zeroes: 40/40.
- Linear Search: 40/40.
- Union of Sorted Arrays: 40/40.

Lectures completed through Part 32.

## December 25, 2026 — Arrays, Hashing and Kadane's Algorithm

### Lecture 33 — Missing Number (LC268)
- Mathematical summation avoids unnecessary auxiliary data structures.
- Expected sum: `n * (n + 1) // 2`.
- Missing number = expected sum − actual sum.
- XOR is another optimal approach.
- Complexity: O(n) time, O(1) auxiliary space.
- Local tests: 40/40 passed.

### Lecture 34 — Maximum Consecutive Ones (LC485)
- Reset the consecutive count whenever a zero is encountered, regardless of whether a new maximum has been found.
- Incorrect indentation can make resetting conditional on updating the maximum.
- Always account for the final consecutive sequence after traversal.
- Complexity: O(n) time, O(1) auxiliary space.
- Local tests: 40/40.
- LeetCode: 45/45 accepted.

### Lecture 35 — Two Sum (LC1)
- Check whether the complement exists before inserting the current element into the dictionary.
- Inserting before checking can cause an element to match itself.
- An index map stores element → index, whereas a frequency map stores element → count.
- Dictionary lookup and insertion take O(1) average time.
- Auxiliary space includes temporary dictionaries.
- Complexity: O(n) average time, O(n) auxiliary space.
- Local tests: 40/40.
- LeetCode: 66/66 accepted.

### Lecture 36 — Maximum Subarray Sum (LC53)
- Kadane's algorithm discards a negative cumulative sum, not individual negative elements.
- Update the maximum before resetting the running sum.
- Initialize the maximum to negative infinity to handle all-negative arrays.
- Remember to increment the pointer in a while loop.
- Python for loops automatically advance to the next element.
- Complexity: O(n) time, O(1) auxiliary space.
- Local tests: 40/40.
- LeetCode: 210/210 accepted.

### LC918 — Maximum Sum Circular Subarray (Incomplete)
- Circular indexing can be represented using modulo.
- A valid circular subarray cannot contain the same original index twice.
- O(n) complexity permits multiple constant-number linear traversals.
- Distinguish between individual negative elements and a contiguous minimum-sum subarray.
- Ordinary Kadane and reverse Kadane track different running sums.
- Do not confuse the entire array sum with the maximum subarray sum.
- Circular candidate = entire array sum − minimum contiguous subarray sum.
- Consider both circular and non-circular candidates.
- The all-negative case requires special handling because an empty subarray is invalid.
- Avoid arithmetic mistakes during manual dry runs.
- Current result: 27/40 test groups.
- Reattempt independently on December 26.

### Recurring weaknesses
- Conditional placement and indentation.
- Running sums versus recorded maximum/minimum values.
- Translating mathematical intuition into Python.
- Handling edge cases before returning.
- Manual dry-run accuracy.

### Daily progress
- Lecture implementations completed: 33–36.
- Local tests passed on completed problems: 160.
- Confirmed LeetCode tests passed: 321.
- Total confirmed tests: 481.
- Lecture milestone: 36/50.
- LC918 remains incomplete.
- LC268 full LeetCode submission remains unconfirmed.

## December 26, 2026 — Lectures 38–39

### LC121 — Best Time to Buy and Sell Stock (Previous late-night session)
- Track the global minimum purchase price rather than just adjacent price decreases.
- Preserve the maximum profit instead of overwriting it.
- Maintain consistent variable names (`min_price` vs `min_profit`).
- Avoid redundant comparisons.
- Time: O(n), auxiliary space: O(1).

### LC2149 — Rearrange Array Elements by Sign
- Direct swapping can destroy the relative ordering of elements.
- Separate positive and negative placement pointers preserve ordering.
- Increment each placement pointer by two.
- Time: O(n), auxiliary space: O(1), excluding output.

#### Python implementation efficiency
- While loop: 67 ms.
- For loop with indices: 54 ms.
- Direct element traversal: 40 ms.
- Direct element traversal with else: 37 ms.
- Observed runtime reduction: 44.78%.
- All implementations had the same asymptotic complexity.
- Individual LeetCode runtimes fluctuate and are not controlled benchmarks.
- Revise extended slice assignment during Python fluency.

### LC128 — Longest Consecutive Sequence
- Distinguish the next array index from the next consecutive integer.
- Identify sequence starts by checking whether the predecessor exists.
- Initialize the sequence length to 1, not 0.
- Reset the count for every new sequence.
- Maintain a separate maximum sequence length.
- Iterate over the set instead of the original array to avoid repeatedly exploring sequences with duplicate starting elements.
- Nested loops do not necessarily imply quadratic complexity.
- Time: O(n) average, auxiliary space: O(n).
- Local tests: 40/40.

## December 27, 2026 — Matrices and Greedy

### Matrix Traversal and Row-wise Sum

- Check for an empty matrix before accessing matrix[0].
- Distinguish between the number of rows and columns.
- Understand how nested loop order determines traversal direction.
- Distinguish a complete row from an individual matrix element.
- Reset the running sum for each new row.
- Append the completed sum only after the inner loop finishes.

### Set Matrix Zeroes — LC 73 (Brute Force)

- Do not overwrite row and column coordinates with matrix dimensions.
- Distinguish coordinate variables from dimension variables.
- Use matrix dimensions as traversal boundaries.
- Do not confuse assignment (=) with comparison (==).
- Check variable names for spelling inconsistencies.
- Distinguish original zeros from newly marked elements.

Result: 40/40 passed with debugging assistance.
Better and optimal implementations pending.

### LC 605 — Can Place Flowers

- Consider boundary positions when checking adjacent elements.
- Account for newly planted flowers during subsequent iterations.
- Understand how in-place modification affects later decisions.

Result: 130/130 accepted with guidance.
Independent revision pending.


## December 28–29, 2026

### Set Matrix Zeroes — LC 73 (December 28)

- Confusion between original zeros and newly created marker zeros.
- Confusion between row and column marker responsibilities.
- Difficulty understanding why matrix[0][0] cannot independently
  represent both the first row and the first column.
- Need to understand traversal order before modifying a matrix.

Status: Optimal approach discussed; implementation pending.

### 3Sum — LC 15 (December 29)

1. Failed to reset the hashing set for each new outer iteration.
2. Returned a generator expression instead of a list.
3. Used left <= right, allowing the same index to be reused.
4. Used left != right, allowing pointers to cross.
5. Failed to reset the right pointer for each new outer iteration.
6. Failed to move pointers after finding a valid triplet,
   causing an infinite loop.
7. Moved both pointers unnecessarily when the sum was not zero.
8. Confused comparisons between indices and element values.
9. Mixed duplicate skipping with sum-based pointer movement.
10. Moved pointers before recording a valid triplet.
11. Used a single if instead of while to skip repeated values.
12. Used continue without incrementing the outer pointer.
13. Accessed adjacent elements without checking boundaries.
14. Used list membership for deduplication, adding search overhead.

Status: Accepted 316/316. Assisted implementation.
Revision priority: HIGH.

### 4Sum — LC 18 (December 29)

1. Failed to reinitialize j for each new value of i.
2. Incorrectly suspected the valid j duplicate-skipping condition.
3. Confused pointer convergence with algorithm failure.
4. Used right += 1 instead of right -= 1 when sum > target,
   causing an IndexError on LeetCode.

Status: Accepted 295/295.
Algorithm independently developed; debugging guidance received.

### Recurring weaknesses

- Variable initialization and reset responsibilities.
- Pointer movement and direction.
- Loop invariants and termination.
- Boundary checks before indexing.
- Index versus element comparisons.
- Order of execution.
- Duplicate handling.
- Translating correct intuition into correct implementation.

### Mandatory pre-submission checklist

- What does each variable represent?
- When is each variable initialized?
- When must each variable be reset?
- Does every loop iteration make progress?
- Can any pointers cross or reuse an index?
- Are boundaries checked before accessing elements?
- Am I recording the answer before modifying its variables?
- Have I manually dry-run an ordinary case and an edge case?
- Is my LeetCode code identical to my tested local code?

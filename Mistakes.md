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
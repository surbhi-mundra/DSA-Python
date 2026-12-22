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
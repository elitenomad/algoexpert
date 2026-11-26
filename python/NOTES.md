# Teaching notes

## Preferences
- Wants a short, skimmable doc per concept with examples → `reference/` (index at `reference/index.html`). Every lesson must add or update one.
- Experienced engineer (JS/TS, Go, Ruby). Skip beginner material; teach by contrast ("a Python list is a Go slice").
- Existing `README.md` in this folder is the user's own cheat sheet; leave it alone.

## Observed "accent" in existing code (sources for future lessons)
- `queue/impl/queue.py` uses `list.pop(0)` → O(n) dequeue. (Lesson 0001)
- `while(low <= high)` / `if(...)`: C/Go-style parens.
- `last == None` instead of `is None`.
- Shadows built-ins: `list = [...]`, parameter named `input`.
- `low + (high - low) // 2`: overflow guard unnecessary (ints are arbitrary precision); fine to keep, worth knowing why.
- `three_sum.py`: `for i in range(len(nums))` index loops; no duplicate skipping.

## Planned curriculum (adjust by ZPD)
1. Container cost model: list / deque / dict / set  ← 0001
2. Counter & defaultdict (frequency and grouping patterns)
3. heapq (top-k, tuples as priorities) & bisect
4. Sorting with `key`, tuple comparison, stability
5. Iteration idioms: enumerate, zip, slicing, unpacking, comprehensions
6. Names & references: mutability, `[[0]*n]*m`, default-arg trap, copy vs deepcopy
7. Strings: immutability, `"".join`, ord/chr, common traps
8. Recursion: recursion limit, `functools.cache`, `nonlocal`
9. Classes: dataclasses, dunder methods, `__lt__` for heaps
10. Iterators & generators
11. Closures & decorators
12. GIL, threads vs processes vs asyncio

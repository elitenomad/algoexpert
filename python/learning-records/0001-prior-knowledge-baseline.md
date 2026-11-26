# Baseline: basic Python syntax known, idioms and cost model not yet

The user is an experienced engineer (JS/TS, Go, Ruby) who already writes working Python for DSA problems: binary search variants, two pointers, linked lists, simple classes. The gap is idiomatic Python and Python's cost model, not syntax or algorithms.

**Evidence**: Solutions in this folder (`binary_search/`, `two-pointers-pattern/`, `queue/impl/queue.py`) and the user's own `README.md` cheat sheet cover syntax, data types, comprehensions, classes and exceptions.

**Implications**: Don't teach syntax. Start with the hidden costs of built-ins (e.g. `list.pop(0)` in their queue) and the standard-library toolkit interviewers expect (deque, Counter, heapq, bisect).

# Interview Python Resources

## Knowledge

- [Python docs: Time complexity of built-in types](https://docs.python.org/3/builtins/time-complexity.html)
  Official CPython cost table for list, dict, set (and notes on amortized / average cases). Use for: any complexity claim about a built-in.
- [Python docs: `collections`](https://docs.python.org/3/library/collections.html)
  deque, Counter, defaultdict, namedtuple. Use for: queues, frequency counts, grouping.
- [Python tutorial: Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
  Lists, lists-as-stacks/queues, comprehensions, dict/set basics. Use for: idiomatic basics.
- [Python docs: `heapq`](https://docs.python.org/3/library/heapq.html) and [`bisect`](https://docs.python.org/3/library/bisect.html)
  Priority queues and binary search on sorted lists. Use for: top-k, Dijkstra, merge-k, sorted insertion.
- [Python docs: Sorting HOW TO](https://docs.python.org/3/howto/sorting.html)
  `key=`, stability, multi-key sorts. Use for: any custom ordering.
- [Python Language Reference: Data model](https://docs.python.org/3/reference/datamodel.html)
  Objects, identity, mutability, dunder methods. Use for: deep-dive questions.
- Book: _Fluent Python_ (2nd ed.) by Luciano Ramalho
  The best book on idiomatic Python for experienced programmers. Use for: data model, mutability, generators, decorators, concurrency.

## Wisdom (Communities)

- [r/learnpython](https://www.reddit.com/r/learnpython/)
  Large, well-moderated. Use for: "is this idiomatic?" questions.
- [LeetCode Discuss](https://leetcode.com/discuss/)
  Use for: comparing your Python solutions with other people's after solving a problem.

## Gaps
- No single trusted source for "Python interview trivia". Build answers from the data model docs and Fluent Python.

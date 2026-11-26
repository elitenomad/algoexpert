# Understands why deque is O(1) at the ends and O(n) in the middle

The user explained, unprompted, that deque indexing is O(n) because the underlying structure is a linked list, and that access at the ends is O(1). They're reasoning from the data structure, not memorising the cost table, so future cost-model questions can assume this.

**Evidence**: Answered the retrieval question "why is `d[len(d)//2]` slow but `d[0]` fast?" correctly after the "what is deque?" explanation.

**Implications**: Small gap: hasn't yet said that each node is a 64-slot block, so the middle costs about n/64 steps (still O(n)). Not worth a lesson. Next: lesson 2 (Counter / defaultdict), once the queue.py fix and the timeit run are done.

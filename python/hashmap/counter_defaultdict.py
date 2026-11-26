"""Lesson 2 practice: Counter & defaultdict.

Fill in each function (aim for 1-3 lines), then run:
    python3 hashmap/counter_defaultdict.py
"""
from collections import Counter, defaultdict


def is_anagram(s, t):
    """True if t is a rearrangement of s.  ("listen", "silent") -> True"""
    raise NotImplementedError


def top_k_frequent(nums, k):
    """The k most frequent values, most frequent first.  ([1,1,1,2,2,3], 2) -> [1, 2]"""
    raise NotImplementedError


def group_anagrams(words):
    """Group words that are anagrams of each other (any order).
    ["eat","tea","tan","ate","nat","bat"] -> [["eat","tea","ate"], ["tan","nat"], ["bat"]]"""
    raise NotImplementedError


def first_unique_char(s):
    """Index of the first non-repeating character, or -1.  "loveleetcode" -> 2"""
    raise NotImplementedError


# ---------------------------------------------------------------- tests
def _normalize(groups):
    return sorted(sorted(g) for g in groups)


TESTS = [
    (is_anagram, ("listen", "silent"), True),
    (is_anagram, ("rat", "car"), False),
    (is_anagram, ("aab", "ab"), False),
    (top_k_frequent, ([1, 1, 1, 2, 2, 3], 2), [1, 2]),
    (top_k_frequent, ([4], 1), [4]),
    (group_anagrams, (["eat", "tea", "tan", "ate", "nat", "bat"],),
     _normalize([["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])),
    (group_anagrams, ([""],), [[""]]),
    (first_unique_char, ("leetcode",), 0),
    (first_unique_char, ("loveleetcode",), 2),
    (first_unique_char, ("aabb",), -1),
]

if __name__ == "__main__":
    passed = 0
    for fn, args, expected in TESTS:
        try:
            got = fn(*args)
            if fn is group_anagrams:
                got = _normalize(got)
            ok = got == expected
            detail = "" if ok else f"  expected {expected!r}, got {got!r}"
        except NotImplementedError:
            ok, detail = False, "  not implemented yet"
        except Exception as e:
            ok, detail = False, f"  raised {type(e).__name__}: {e}"
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {fn.__name__}{args}{detail}")
    print(f"\n{passed}/{len(TESTS)} passed")

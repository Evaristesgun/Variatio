# - `verify(roots)`: return the first repeated square sum's two pairs, including self-pairs, or None.
# - `collision_type(p, q)`: return `"self-pair"` or `"four distinct"`.
# - `largest_sidon(N)`: return `(F(N), roots)`, where `roots` is one optimal subset of $\{1, \dots, N\}$.


import time
from itertools import combinations_with_replacement

import numpy as np


def _validated_roots(roots):
    """Consume the input once and return sorted, distinct positive Python ints."""
    if isinstance(roots, np.ndarray) and roots.ndim != 1:
        raise ValueError("Expected a one-dimensional array")
    try:
        values = iter(roots)
    except TypeError as exc:
        raise ValueError("Expected an iterable of roots") from exc

    seen = set()
    for value in values:
        # Array coercion can turn True into 1 or round mixed integers to floats.
        # Check the dtype kind because np.timedelta64 is also an np.integer.
        if isinstance(value, np.integer):
            if value.dtype.kind not in "iu":
                raise ValueError("Expected an integer root")
        elif isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("Expected an integer root")

        root = int(value)  # Use arbitrary precision before comparing or squaring.
        if root <= 0 or root in seen:
            raise ValueError("Roots must be positive and distinct")
        seen.add(root)
    return sorted(seen)


def verify(roots):
    """Scan pairs a <= b lexicographically and return the first collision."""
    first_pair = {}
    for a, b in combinations_with_replacement(_validated_roots(roots), 2):
        total = a * a + b * b
        if total in first_pair:
            return first_pair[total], (a, b)
        first_pair[total] = (a, b)
    return None


def collision_type(p, q):
    if p[0] == p[1] or q[0] == q[1]:
        return "self-pair"
    else:
        return "four distinct"

def largest_sidon(N):
    B = []
    D = set() # possible square sums
    S = [] # The selected element

    def track(r):
        nonlocal B
        l = len(S)
        if l + N-r+1 <= len(B):
            return # Prune
        if r > N:
            B = S.copy()
            return 
        
        # left node of the tree
        notin = True
        for i in range(l):
            if r**2 + S[i]**2 in D:
                notin = False
                break
        if notin:
            S.append(r)
            # We already include 2r^2 in new
            new = [r**2 + s**2 for s in S] # We look through the already-selected Sidon set
            D.update(new)
            track(r+1)
            D.difference_update(new)
            S.pop()
            
        # right node of the tree
        track(r+1)
    track(1)
    return (len(B), B)


# In `Variatio/verifier.py`, add one baseline for a given allowed set of roots. A root set is valid if the square sums of all unordered pairs of its members are distinct, including a member paired with itself.
# ```
# greedy(roots)
# ```
# Input is a finite one-dimensional iterable of Python or NumPy integers, excluding booleans. Its length $k$ can be zero. Raise \texttt{ValueError} for duplicate or nonpositive roots, noninteger elements, or invalid rank. Use exact integer values. Return an increasing Python list of integers. Scanning the allowed roots in increasing order, include a root exactly when adjoining it preserves validity. The input order is arbitrary.


def greedy(roots):
    """Keep each root in increasing order if all square sums stay distinct."""
    chosen = []
    squares = []
    sums = set()
    for root in _validated_roots(roots):
        square = root * root
        if any(square + other in sums for other in squares):
            continue
        # The new sums are distinct and the self-pair exceeds every old sum.
        chosen.append(root)
        squares.append(square)
        sums.update(square + other for other in squares)
    return chosen


def sidon_neighbors(maps, ranges):
    allowed1, allowed2 = ('id', 'square', 'cube'), ('all', 'odd', 'even')
    if not (
        isinstance(maps, tuple) and isinstance(ranges, tuple)
        and 1 <= len(maps) <= 3 and 1 <= len(ranges) <= 3
        and all(isinstance(item, str) for item in maps) and all(isinstance(item, str) for item in ranges)
        and len(set(maps)) == len(maps) and len(set(ranges)) == len(ranges)
        and all(item in allowed1 for item in maps) and all(item in allowed2 for item in ranges)
    ):
        raise ValueError('Invalid input')   
    if 'id' not in maps:
        raise ValueError('No target mapping')
    if 'all' not in ranges:
        raise ValueError('No target range')
        
    P = ['interval', 'id', 'sidon', 'all', 'none']
    Result = []
    for i in sorted(maps):
        if i != P[1]:
            var = P.copy()
            var[1] = i
            Result.append(tuple(var))
    for i in sorted(ranges):
        if i != P[3]:
            var = P.copy()
            var[3] = i
            Result.append(tuple(var))
    return Result


def _run_c1_checks():
    """Report every C1 case, then fail the run if any check failed."""
    u = 2**80
    s = u + 1
    cases = [
        (verify, "[]", [], None),
        (verify, "[5]", [5], None),
        (verify, "int32 [32768, 98304]", np.array([32768, 98304], dtype=np.int32), None),
        (verify, "[1, 5, 7]", [1, 5, 7], ((1, 7), (5, 5))),
        (greedy, "[]", [], []),
        (greedy, "[5]", [5], [5]),
        (greedy, "[7, 5, 1]", [7, 5, 1], [1, 5]),
        (greedy, "[12, 9, 8, 1]", [12, 9, 8, 1], [1, 8, 9]),
        (greedy, "1..30", range(1, 31),
         [1, 2, 3, 4, 5, 6, 8, 9, 10, 13, 16, 17, 21, 22, 24, 25, 29]),
        (verify, "stream [s, u]", iter([s, u]), None),
        (greedy, "stream [s, u]", iter([s, u]), [u, s]),
        (verify, "stream [5s, 7s, s]", iter([5 * s, 7 * s, s]), ((s, 7 * s), (5 * s, 5 * s))),
        (greedy, "stream [5s, 7s, s]", iter([5 * s, 7 * s, s]), [s, 5 * s]),
    ]
    for function in (verify, greedy):
        for roots in ([0], [2, 2], [True, 2], [1.5], [[1]], 5):
            cases.append((function, repr(roots), roots, ValueError))

    print("\nC1 checks (u = 2**80, s = u + 1)")
    failures = 0
    for function, label, roots, expected in cases:
        try:
            actual = function(roots)
        except Exception as exc:
            passed = expected is ValueError and isinstance(exc, ValueError)
            outcome = f"{type(exc).__name__}: {exc}"
        else:
            passed = (
                expected is not ValueError
                and type(actual) is type(expected)
                and actual == expected
            )
            outcome = repr(actual)
            if passed and function is greedy:
                passed = all(type(x) is int for x in actual)
                if isinstance(roots, range):
                    # Check validity independently of verify, including self-pairs.
                    sums = {a * a + b * b for a in actual for b in actual if a <= b}
                    passed = passed and len(actual) == 17 and len(sums) == 17 * 18 // 2
                    outcome += f" (length {len(actual)}, {len(sums)} distinct sums)"
        status = "PASS" if passed else "FAIL"
        if not passed:
            failures += 1
            outcome += f" (expected {expected!r})"
        print(f"{status} {function.__name__} {label} -> {outcome}")

    print(f"C1: {len(cases) - failures}/{len(cases)} passed")
    if failures:
        raise AssertionError(f"{failures} C1 check(s) failed")


if __name__ == "__main__":
    # Test largest_sidon(N)
    for N in range(1, 31):
        start = time.perf_counter()
        S = largest_sidon(N)
        end = time.perf_counter()
        elapsed = end - start

    print(N, ":", elapsed, ' ', S, '\n')

    # Test sidon_neighbors(maps, ranges)
    # 1. Basic acceptance test
    expected = [
        ("interval", "square", "sidon", "all", "none"),
        ("interval", "id", "sidon", "odd", "none")
    ]

    assert sidon_neighbors(
        ("square", "id"), ("odd", "all")
    ) == expected

    # 2. Default values only
    assert sidon_neighbors(("id",), ("all",)) == []

    # 3. Reversed input order
    assert sidon_neighbors(
        ("id", "square"), ("all", "odd")
    ) == expected

    # 4. Invalid inputs
    invalid_cases = [
        (("id", "id"), ("all",)),
        (("id",), ()),
        (("id",), ("all", "half")),
        (("square",), ("all",)),
        (("id",), ("odd",)),
        (["id"], ("all",)),
        (("id", 1), ("all",)),
        (("id", []), ("all",)),
        (("id",), None),
        (("id", "square", "cube", "fourth"), ("all",))
    ]

    for maps, ranges in invalid_cases:
        try:
            sidon_neighbors(maps, ranges)
        except ValueError:
            pass
        else:
            raise AssertionError(
                f"Expected ValueError for {maps}, {ranges}"
            )

    # 5. Full development slice
    full = sidon_neighbors(
        ("id", "square", "cube"),
        ("all", "odd", "even")
    )

    assert full == [
        ("interval", "cube", "sidon", "all", "none"),
        ("interval", "square", "sidon", "all", "none"),
        ("interval", "id", "sidon", "even", "none"),
        ("interval", "id", "sidon", "odd", "none")
    ]

    # 6. Full slice with reversed input order
    assert full == sidon_neighbors(
        ("cube", "square", "id"),
        ("even", "odd", "all")
    )

    print("All acceptance tests passed.")
    print("Full development slice:")
    for descriptor in full:
        print(descriptor)

    _run_c1_checks()

# - `verify(roots)`: `roots` is an iterable of distinct positive integers. Return `None` if their squares are Sidon. Otherwise return `((a, b), (c, d))` with $a < b$, $c < d$ and $a^2 + b^2 = c^2 + d^2$. Scan pairs in this order: sort the roots, then for each $a$ take each $b > a$ in sorted order. At the first repeated sum, return the earlier pair and then the current pair. Raise `ValueError` on a duplicate or non-positive root.
# - `collision_type(p, q)`: return `"self-pair"` or `"four distinct"`.
# - `largest_sidon(N)`: return `(F(N), roots)`, where `roots` is one optimal subset of $\{1, \dots, N\}$.


import numpy as np
import time

def verify(roots):
    roots = np.asarray(list(roots))
    l = roots.size
    if l == 0: # non-empty
        return None
    elif l < 2: 
        raise ValueError("Too few elements")
    if l != np.unique(roots).size or np.any(roots <= 0):
        raise ValueError("No duplicate or non-positive root")
    r = np.sort(roots)
    d = {}
    for i in range(l):
        for j in range(i, l):
            n = r[i]**2 + r[j]**2
            if n in d:
                return (d[n], (r[i], r[j]))
            else:
                d[n] = (r[i], r[j])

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
    roots = np.asarray(list(roots))

    if roots.ndim != 1:
        raise ValueError("1-Dimension only")
    elif roots.size == 0:
        return []
    elif not np.issubdtype(roots.dtype, np.integer):
        raise ValueError("Integer only")
    elif np.any(roots <= 0):
        raise ValueError("Natural Numbers only")
    elif np.unique(roots).size != roots.size:
        raise ValueError("No repetition")
    elif roots.size == 1:
        return roots.tolist()
    else:
        r = np.sort(roots).tolist()
        
    S = []
    D = set()
    for i in range(len(r)):
        notin = True
        for j in S:
            if r[i]**2 + j**2 in D:
                notin = False
                break
        if notin:
            S.append(r[i])
            for j in S:
                D.add(r[i]**2 + j**2)
    return S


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

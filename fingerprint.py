import math
from itertools import combinations_with_replacement
from collections import Counter
import generator

def inputs(desc, size):
    D = desc['D'][0]
    if D == 'cyclic':
        return range(size)
    if D in ('interval', 'interval_res'):
        return range(1, size + 1)
    raise ValueError('Unknown domain')

def image(desc, x, size):
    f = desc['f']
    if f[0] == 'mono':
        y = x ** f[1]
    elif f[0] == 'poly':
        y = 0
        for c in reversed(f[1]):
            y = y * x + c
    else:
        raise ValueError('Unknown mapping')
    if desc['D'][0] == 'cyclic':
        return y % size
    return y

def nonzero_squares(q):
    return frozenset(
        pow(i, 2, q) for i in range(1, q)
    ) - {0}


def allowed(desc, x, size):
    D, R = desc['D'], desc['R']
    if x not in inputs(desc, size):
        return False
    # Domain restrictions
    if D[0] == 'interval_res':
        if x % D[1] not in nonzero_squares(D[1]):
            return False
    # Additional restrictions
    if R[0] == 'all':
        return True
    if R[0] == 'res':
        return x % R[1] == R[2]
    if R[0] == 'primes':
        return x >= 2 and all(
            x % i != 0
            for i in range(2, math.isqrt(x) + 1)
        )
    if R[0] == 'upper_half':
        if D[0] == 'cyclic':
            return x >= size // 2
        return x > size // 2
    raise ValueError('Unknown restriction')

def partition_orbits(X, action):
    seen = set()
    structure = []
    for x in X:
        if x in seen:
            continue
        orbit = []
        y = x
        while y not in seen:
            seen.add(y)
            orbit.append(y)
            y = action(y)
        structure.append(sorted(orbit))
    return sorted(structure, key=lambda orbit: orbit[0])


def cyclic_subgroups(size, m):
    if m < 1:
        return ()
    groups = set()
    for u in range(1, size):
        if math.gcd(u, size) != 1:
            continue
        if pow(u, m, size) != 1:
            continue
        H = tuple(sorted({
            pow(u, j, size) for j in range(m)
        }))
        if len(H) == m:
            groups.add(H)
    return tuple(sorted(groups))


def orbit_structures(desc, size):
    if size < 1:
        raise ValueError('size must be positive')
    X = inputs(desc, size)
    S = desc['S']
    cyclic = desc['D'][0] == 'cyclic'
    # Identity
    if S[0] == 'none':
        return [[[x] for x in X]]
    # Reflection
    if S[0] == 'reflect':
        if cyclic:
            return [partition_orbits(X, lambda x: (-x) % size)]
        return [partition_orbits(X, lambda x: size + 1 - x)]
    # Translation
    if S[0] == 'translate':
        d = S[1]
        if not cyclic or size % d:
            return None
        step = size // d
        return [partition_orbits(X, lambda x: (x + step) % size)]
    # Multiplicative symmetry
    if S[0] == 'mult':
        if not cyclic or size < 2:
            return None
        groups = cyclic_subgroups(size, S[1])
        if not groups:
            return None
        structures = []
        for H in groups:
            seen = set()
            structure = []
            for x in X:
                if x in seen:
                    continue
                orbit = sorted({(h * x) % size for h in H})
                structure.append(orbit)
                seen.update(orbit)
            structures.append(structure)
        return structures

    raise ValueError('Unknown symmetry')
    
def violations(cond, images, modulus=None):
    if isinstance(cond, str):
        cond = (cond,)

    if modulus is not None and modulus <= 0:
        raise ValueError('modulus must be positive')

    def reduce(s):
        return s if modulus is None else s % modulus

    if cond[0] == 'sidon':
        D = set()
        cnt = 0
        for i in range(len(images)):
            for j in range(i, len(images)):
                s = reduce(images[i] + images[j])
                if s in D:
                    cnt += 1
                D.add(s)
        return cnt

    if cond[0] == 'weak_sidon':
        D = set()
        cnt = 0
        for i in range(len(images)):
            for j in range(i + 1, len(images)):
                s = reduce(images[i] + images[j])
                if s in D:
                    cnt += 1
                D.add(s)
        return cnt

    if cond[0] == 'bh':
        a, b = cond[1], cond[2]
        counts = Counter()

        for terms in combinations_with_replacement(images, a):
            s = reduce(sum(terms))
            counts[s] += 1

        return sum(max(r - b, 0) for r in counts.values())

    if cond[0] == 'diff':
        counts = Counter()
        for i in range(len(images)):
            for j in range(len(images)):
                if i != j:
                    counts[reduce(images[i] - images[j])] += 1
        return sum(max(0, count - cond[1]) for count in counts.values())

    raise ValueError('Unknown condition')


def exact_optimum(target, desc, size):
    s = orbit_structures(desc, size)
    if s is None:
        return None

    # The tol
    tol = 0
    cond = desc['C']

    if desc['C'][0] == 'tol':
        tol = desc['C'][1]
        cond = target['C']
    mod = size if desc['D'][0] == 'cyclic' else None

    avail = 0
    opt = 0

    for structure in s:
        oallowed = []

        for i in structure:
            v = True
            for j in i:
                if not allowed(desc, j, size):
                    v = False
                    break
            if v:
                oallowed.append(i)

        avail = max(avail, sum(len(i) for i in oallowed))

        # The calculation of opt, backtracking
        J = []

        def track(l, tol):
            nonlocal opt

            if l == len(oallowed):
                return

            if (
                sum(len(i) for i in J)
                + sum(len(i) for i in oallowed[l:])
                <= opt
            ):
                return

            # V_{cond}(B_J)
            J.append(oallowed[l])
            A = set()
            B = []

            for i in J:
                for j in i:
                    A.add(j)

            for i in A:
                B.append(image(desc, i, size))

            v = violations(cond, B, mod) <= tol

            if v:  # Right tree: include the orbit
                optlocal = 0

                for i in J:
                    optlocal += len(i)

                if optlocal > opt:
                    opt = optlocal

                track(l + 1, tol)

            J.pop()

            # Left tree: exclude the orbit
            track(l + 1, tol)
            
        track(0, tol)

    return (opt, avail)

def fingerprint(target, desc):
    fp = []
    
    for size in generator.SIZES:
        result = exact_optimum(target, desc, size)

        if result is None:
            fp.append(None)
        else:
            fp.append(result[0])

    return fp

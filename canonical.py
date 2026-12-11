import math
import json

def ser(x):
    return json.dumps(
        x,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    )

def nonzero_squares(p):
    if p < 2:
        raise ValueError('p < 2')
    S = set()
    for i in range(1, p):
        S.add(i**2 % p)
    return sorted(S)

# O(L(k + \tau(L)) + L\log L)
def combine_residues(constraints):
    m = []
    for i in constraints:
        m.append(i[0])
    L = math.lcm(*m)

    # combining multiple constraints
    A = ["res", L, set()]
    for i in range(L):
        valid = True
        for j in range(len(m)):
            if i % m[j] not in constraints[j][1]:
                valid = False
                break
        if valid:
            A[2].add(i) # add the residue mod L
    if len(A[2]) == L:
        return None
    if not A[2]:
        return ['empty']

    # least viable modulus
    for d in range(2, L + 1):
        if L % d == 0: # search every factor of L
            R = set() # possible residues
            for i in A[2]:
                R.add(i % d)

            V = True
            for i in range(L):
                if (i % d in R) and (i not in A[2]):
                    V = False
                    break
            if V:
                return ["res", d, sorted(R)]

def normalize_poly(coeffs, domain):
    c = list(coeffs)
    # Drop trailing zeros
    while c and c[-1] == 0:
        c.pop()
    # Reject constant and zero polynomials
    if len(c) <= 1:
        raise ValueError("Degree must be positive")
    c[0] = 0
    
    if domain == "interval":
        gcd = math.gcd(*c[1:])
        for i in range(len(c)):
            c[i] //= gcd
    if c[-1] < 0:
        for i in range(len(c)):
            c[i] = -c[i]
    return c
    

def canonical(target, desc):
    canon = {}

    # Domain
    domain = "interval"
    if desc['D'] == ["cyclic"]:
        domain = "cyclic"
    canon['domain'] = domain

    # Restriction
    D, R = desc['D'], desc['R']
    constr = []
    canon['restrict'] = []

    if D[0] == "interval_res":
        constr.append((D[1], set(nonzero_squares(D[1]))))

    if R[0] == "res":
        constr.append((R[1], {R[2]}))
    elif R[0] in ["upper_half", "primes"]:
        canon['restrict'].append(R.copy())

    combined = combine_residues(constr)

    if combined is not None:
        canon['restrict'].append(combined)

    canon['restrict'].sort(key=ser)

    # Condition
    C = desc["C"]
    if C == ["bh", 2, 1] or C == ["diff", 1]:
        canon['cond'] = ["sidon"]
    elif C[0] == "tol":
        T = target["C"]
        if T == ["bh", 2, 1] or T == ["diff", 1]:
            T = ["sidon"]
        canon['cond'] = ["tol", T.copy(), C[1]]
    else:
        canon['cond'] = C.copy()

    # Symmetry
    canon['sym'] = desc['S'].copy()

    # Substitution
    canon['window'] = ["all"]

    if desc['f'][0] == 'mono':
        canon['poly'] = [0] * desc['f'][1] + [1]
    elif desc['f'][0] == 'poly':
        canon['poly'] = desc['f'][1].copy()

    restrict = canon['restrict']

    if (
        (domain == "interval")
        and (desc['S'] == ["none"])
        and (len(restrict) == 1)
        and (restrict[0][0] == "res")
        and (len(restrict[0][2]) == 1)
    ):
        d, r = restrict[0][1], restrict[0][2][0]

        if r == 0:
            r = d

        canon['window'] = ['arith', d, r]
        canon['restrict'] = []

        def bino(d, r, deg):
            term = []
            for i in range(deg + 1):
                term.append(
                    math.comb(deg, i)
                    * (d**i)
                    * ((r-d)**(deg-i))
                )
            return term

        if desc['f'][0] == 'mono':
            canon['poly'] = bino(d, r, desc['f'][1])

        elif desc['f'][0] == 'poly':
            poly = [0] * len(desc['f'][1])

            for i in range(len(desc['f'][1])):
                b = bino(d, r, i)

                for j in range(i + 1):
                    poly[j] += desc['f'][1][i] * b[j]

            canon['poly'] = poly

    elif (
        (domain == "interval")
        and (desc['S'] == ["none"])
        and (restrict == [["upper_half"]])
        and (len(canon['poly']) >= 2)
        and (canon['poly'][1] != 0)
        and (not any(canon['poly'][2:]))
    ):
        canon['poly'] = [0, 1]
        canon['window'] = ["upper_half"]
        canon['restrict'] = []

    # Normalize polynomial
    canon['poly'] = normalize_poly(
        canon['poly'], canon['domain']
    )

    return canon


import generator

from generator import (
    targets,
    generate,
)

if __name__ == "__main__":
    # Empty constraints
    assert combine_residues([]) is None
    
    # Full residue classes
    assert combine_residues([(3, {0, 1, 2})]) is None
    
    # Contradictory constraints
    assert combine_residues([
        (2, {0}), (2, {1})
    ]) == ["empty"]
    
    # Empty allowed residues
    assert combine_residues([(5, set())]) == ["empty"]
    
    # Combining constraints
    assert combine_residues([
        (2, {1}), (3, {1, 2})
    ]) == ["res", 6, [1, 5]]
    
    # Modulus reduction
    assert combine_residues([
        (6, {1, 3, 5})
    ]) == ["res", 2, [1]]
    
    # Minimum modulus greater than sqrt(L)
    assert combine_residues([
        (12, {0, 6})
    ]) == ["res", 6, [0]]
    
    # No modulus reduction
    assert combine_residues([
        (7, {1, 2, 4})
    ]) == ["res", 7, [1, 2, 4]]
    
    # Non-coprime moduli
    assert combine_residues([
        (4, {0, 2}), (6, {0, 2, 4})
    ]) == ["res", 2, [0]]
    
    print("All tests passed.")

    # ==============================
    # Part B Acceptance Tests
    # ==============================
    
    # 1. Nonzero squares
    
    assert nonzero_squares(5) == [1, 4]
    assert nonzero_squares(7) == [1, 2, 4]
    
    print("nonzero_squares: Passed")
    
    
    # 2. Combine residues
    
    assert combine_residues([
        (5, {1, 4}), (2, {1})
    ]) == ["res", 10, [1, 9]]
    
    assert combine_residues([
        (5, {1, 4}), (2, {0})
    ]) == ["res", 10, [4, 6]]
    
    assert combine_residues([
        (7, {1, 2, 4}), (3, {0})
    ]) == ["res", 21, [9, 15, 18]]
    
    assert combine_residues([
        (4, {1, 3})
    ]) == ["res", 2, [1]]
    
    assert combine_residues([
        (2, {1}), (2, {0})
    ]) == ["empty"]
    
    assert combine_residues([]) is None
    
    print("combine_residues: Passed")
    
    
    # 3. Normalize polynomial
    
    assert normalize_poly(
        [1, 0, 1], "interval"
    ) == [0, 0, 1]
    
    assert normalize_poly(
        [1, -4, 4], "interval"
    ) == [0, -1, 1]
    
    assert normalize_poly(
        [0, 0, 9], "interval"
    ) == [0, 0, 1]
    
    assert normalize_poly(
        [0, 0, 9], "cyclic"
    ) == [0, 0, 9]
    
    assert normalize_poly(
        [0, -2, -2], "interval"
    ) == [0, 1, 1]
    
    print("normalize_poly: Passed")
    
    
    # 4. Canonical forms
    
    def get_canonical(code, idx):
        return canonical(
            targets(code),
            generate(code)[idx]["descriptor"]
        )
    
    
    expected = {
        ("T1", 7): {
            "poly": [0, 0, 1]
        },
        ("T1", 12): {},
        ("T1", 16): {
            "window": ["arith", 2, 1]
        },
        ("T1", 21): {
            "window": ["upper_half"]
        },
        ("T1", 3): {
            "restrict": [["res", 7, [1, 2, 4]]]
        },
        ("T2", 16): {
            "poly": [0, -1, 1],
            "window": ["arith", 2, 1]
        },
        ("T2", 19): {
            "poly": [0, -4, 3],
            "window": ["arith", 3, 1]
        },
        ("T3", 16): {
            "poly": [0, 3, -6, 4],
            "window": ["arith", 2, 1]
        },
        ("T4", 14): {
            "cond": ["tol", ["bh", 3, 1], 1]
        },
        ("T1", 39): {
            "restrict": [["res", 2, [1]]],
            "sym": ["reflect"]
        },
        ("T1", 32): {
            "domain": "cyclic",
            "sym": ["mult", 3]
        }
    }
    
    for (code, idx), expected_diff in expected.items():
    
        target_form = get_canonical(code, 0)
        variant_form = get_canonical(code, idx)
    
        assert set(variant_form) == {
            "domain", "poly", "cond",
            "restrict", "sym", "window"
        }
    
        actual_diff = {
            k: variant_form[k]
            for k in variant_form
            if variant_form[k] != target_form[k]
        }
    
        assert actual_diff == expected_diff, (
            f"{code}-{idx:03d}\n"
            f"Expected: {expected_diff}\n"
            f"Actual: {actual_diff}"
        )
    
        print(f"{code}-{idx:03d}: Passed")
    
    
    # 5. Full serialization
    
    assert ser(get_canonical("T2", 16)) == (
        '{"cond":["sidon"],"domain":"interval",'
        '"poly":[0,-1,1],"restrict":[],'
        '"sym":["none"],"window":["arith",2,1]}'
    )
    
    print("Full serialization: Passed")
    
    
    # 6. Canonical equivalence
    
    assert get_canonical("T1", 7) == get_canonical("T1", 4)
    
    print("Canonical equivalence: Passed")
    
    print("\nAll Part B acceptance tests passed.")

def grammar(idx = 0):
    g = {
            "D": [
                ["interval"],
                ["cyclic"],
                ["interval_res", 5, "nzsq"],
                ["interval_res", 7, "nzsq"]
            ],
            "f": [
                ["mono", 1],
                ["mono", 2],
                ["mono", 3],
                ["mono", 4],
                ["poly", [1, 0, 1]],
                ["poly", [0, 1, 1]]
            ],
            "C": [
                ["sidon"],
                ["weak_sidon"],
                ["bh", 2, 2],
                ["bh", 3, 1],
                ["diff", 1],
                ["diff", 2],
                ["tol", 1],
                ["tol", 2]
            ],
            "R": [
                ["all"],
                ["res", 2, 1],
                ["res", 2, 0],
                ["res", 3, 0],
                ["res", 3, 1],
                ["res", 3, 2],
                ["upper_half"],
                ["primes"]
            ],
            "S": [
                ["none"],
                ["reflect"],
                ["mult", 2],
                ["mult", 3],
                ["mult", 4],
                ["mult", 5],
                ["mult", 6],
                ["translate", 2],
                ["translate", 3]
            ]
        }
    if idx == 0:
        return g
    elif idx in g.keys():
        return g[idx]
    else:
        raise ValueError('Invalid parameter')

def two_step_list(A = -1):
    g = [
            {"D": ["cyclic"], "S": ["mult", 2]},
            {"D": ["cyclic"], "S": ["mult", 3]},
            {"D": ["cyclic"], "S": ["mult", 4]},
            {"D": ["cyclic"], "S": ["mult", 5]},
            {"D": ["cyclic"], "S": ["mult", 6]},
            {"D": ["cyclic"], "S": ["reflect"]},
            {"D": ["cyclic"], "C": ["weak_sidon"]},
            {"C": ["tol", 1], "R": ["res", 2, 1]},
            {"R": ["res", 2, 1], "S": ["reflect"]}
        ]
    if A == -1:
        return g
    elif A >= 0 and A <= 8:
        return g[A]
    else:
        raise ValueError('Invalid parameter')

# The original problem of the Sidon set.
def targets(A=-1):
    g = {
        "T1": {"D": ["interval"], "f": ["mono", 1], "C": ["sidon"], "R": ["all"], "S": ["none"]},
        "T2": {"D": ["interval"], "f": ["mono", 2], "C": ["sidon"], "R": ["all"], "S": ["none"]},
        "T3": {"D": ["interval"], "f": ["mono", 3], "C": ["sidon"], "R": ["all"], "S": ["none"]},
        "T4": {"D": ["interval"], "f": ["mono", 1], "C": ["bh", 3, 1], "R": ["all"], "S": ["none"]}
    }

    if A == -1:
        return g
    elif A in ["T1", "T2", "T3", "T4"]:
        return g[A]
    else:
        raise ValueError('Invalid parameter')

SIZES = [10,11,12,13,14,15,16]


def applicable(desc):
    g = grammar()
    # 1. dict
    if not isinstance(desc, dict):
        raise ValueError("Invalid descriptor")

    # 2. key \in {'D', 'f', 'C', 'R', 'S'}
    if desc.keys() != grammar().keys():
        raise ValueError("Invalid descriptor")

    # 3. Valid values
    if not all(desc[k] in g[k] for k in g):
        raise ValueError("Invalid descriptor")

    if desc['D'][0] != "cyclic" and (desc['S'][0] == 'mult' or desc['S'][0] == 'translate'):
        return (False, "S_requires_cyclic")
    return (True, None)

def edit_key(target, desc):
    applicable(desc)
    applicable(target)
    g = grammar()
    change = []
    for i in g.keys():
        if target[i] != desc[i]:
            l = [i, desc[i]]
            change.append(l)
    return change

def generate(code):
    if code not in ["T1", "T2", "T3", "T4"]:
        raise ValueError('Invalid input')

    target = targets(code)
    g = grammar()
    a = applicable(target)

    Vars = [{
        'id': 0,
        'target': target,
        'steps': 0,
        'descriptor': target.copy(),
        'edit_key': [],
        'status': 'target',
        'reason': a[1]
    }]

    # 1-step variations
    cnt = 1

    for i in ["D", "f", "C", "R", "S"]:
        for j in g[i]:
            if j == target[i]:
                continue

            t = target.copy()
            t[i] = j
            a = applicable(t)

            v = {
                'id': cnt,
                'target': target,
                'steps': 1,
                'descriptor': t,
                'edit_key': edit_key(target, t),
                'status': 'kept' if a[0] else 'skipped',
                'reason': a[1]
            }

            Vars.append(v)
            cnt += 1

    # 2-step variations
    two = two_step_list()

    for i in two:
        t = target.copy()
        t.update(i)
        a = applicable(t)

        v = {
            'id': cnt,
            'target': target,
            'steps': 2,
            'descriptor': t,
            'edit_key': edit_key(target, t),
            'status': 'kept' if a[0] else 'skipped',
            'reason': a[1]
        }

        Vars.append(v)
        cnt += 1

    return Vars


from collections import Counter

if __name__ == '__main__':
    for code in ["T1", "T2", "T3", "T4"]:
        result = generate(code)
        target = targets(code)
    
        # Total number of entries
        assert len(result) == 40
    
        # ID consistency
        assert [v["id"] for v in result] == list(range(40))
    
        # Status counts
        assert Counter(v["status"] for v in result) == {
            "target": 1,
            "kept": 32,
            "skipped": 7
        }
    
        # Generation order
        assert [v["steps"] for v in result] == (
            [0] + [1] * 30 + [2] * 9
        )
    
        # Entry consistency
        for v in result:
            desc = v["descriptor"]
            ek = edit_key(target, desc)
            valid, reason = applicable(desc)
    
            assert v["edit_key"] == ek
            assert v["steps"] == len(ek)
            assert v["reason"] == reason
    
            if v["steps"] != 0:
                assert v["status"] == (
                    "kept" if valid else "skipped"
                )
    
        print(f"{code}: All tests passed.")
    
    # Invalid target codes
    for code in ["T0", "T5", None, 1]:
        try:
            generate(code)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Accepted invalid code: {code}")
    
    print("All generator tests passed.")

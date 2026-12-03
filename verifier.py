#!/usr/bin/env python
# coding: utf-8

import numpy as np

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


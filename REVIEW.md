# Variatio development pool review

Python 3.11 · sizes 10 through 16 · four targets

Rebuild with `python export_pools.py`. Run the D and E regression suite with `python -m unittest -v test_pool`. Run `python verifier.py` for the original Part 0 checks (requires NumPy).

## Merge table

| Entry | Edit | Representative | Rule |
|---|---|---|---|
| T1-007 | `f=["poly",[1,0,1]]` | T1-004 | identical |
| T1-012 | `C=["diff",1]` | T1-000 | identical |
| T1-016 | `R=["res",2,1]` | T1-000 | rescaled |
| T1-017 | `R=["res",2,0]` | T1-000 | rescaled |
| T1-018 | `R=["res",3,0]` | T1-000 | rescaled |
| T1-019 | `R=["res",3,1]` | T1-000 | rescaled |
| T1-020 | `R=["res",3,2]` | T1-000 | rescaled |
| T1-021 | `R=["upper_half"]` | T1-000 | rescaled |
| T1-038 | `C=["tol",1], R=["res",2,1]` | T1-014 | rescaled |
| T2-007 | `f=["poly",[1,0,1]]` | T2-000 | identical |
| T2-012 | `C=["diff",1]` | T2-000 | identical |
| T2-017 | `R=["res",2,0]` | T2-000 | rescaled |
| T2-018 | `R=["res",3,0]` | T2-000 | rescaled |
| T3-007 | `f=["poly",[1,0,1]]` | T3-005 | identical |
| T3-012 | `C=["diff",1]` | T3-000 | identical |
| T3-017 | `R=["res",2,0]` | T3-000 | rescaled |
| T3-018 | `R=["res",3,0]` | T3-000 | rescaled |
| T4-007 | `f=["poly",[1,0,1]]` | T4-004 | identical |
| T4-012 | `C=["diff",1]` | T4-009 | identical |
| T4-016 | `R=["res",2,1]` | T4-000 | rescaled |
| T4-017 | `R=["res",2,0]` | T4-000 | rescaled |
| T4-018 | `R=["res",3,0]` | T4-000 | rescaled |
| T4-019 | `R=["res",3,1]` | T4-000 | rescaled |
| T4-020 | `R=["res",3,2]` | T4-000 | rescaled |
| T4-021 | `R=["upper_half"]` | T4-000 | rescaled |
| T4-038 | `C=["tol",1], R=["res",2,1]` | T4-014 | rescaled |

## Pending decisions

Reviewers can record keep, drop, or merge:<id> in the corresponding decisions file, along with their name, date and rationale. The seven recorded optima describe the development window. A merge requires a mathematical justification.

| Entry | Edit | Review question |
|---|---|---|
| T1-006 | `f=["mono",4]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T1-022 | `R=["primes"]` | Is there an equivalence proof for T1-002, or should both descriptors remain distinct? |
| T1-036 | `D=["cyclic"], S=["reflect"]` | Does the constant optimum 2 justify keeping cyclic reflection as a control? A merge with interval reflection T1-023 requires an equivalence argument. |
| T2-002 | `D=["interval_res",5,"nzsq"]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T2-003 | `D=["interval_res",7,"nzsq"]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T2-006 | `f=["mono",4]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T2-010 | `C=["bh",2,2]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? Is there an equivalence proof for T2-006, or should both descriptors remain distinct? |
| T2-019 | `R=["res",3,1]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T2-020 | `R=["res",3,2]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T2-021 | `R=["upper_half"]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T2-022 | `R=["primes"]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? Is there an equivalence proof for T2-016, or should both descriptors remain distinct? |
| T3-002 | `D=["interval_res",5,"nzsq"]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T3-006 | `f=["mono",4]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T3-009 | `C=["weak_sidon"]` | Does the positive-cube result cited in Part C justify merging weak Sidon into T3-000 for all sizes? Record the argument about self-pairs. |
| T3-010 | `C=["bh",2,2]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? Is there an equivalence proof for T3-006, or should both descriptors remain distinct? |
| T3-013 | `C=["diff",2]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? Is there an equivalence proof for T3-006, or should both descriptors remain distinct? |
| T3-015 | `C=["tol",2]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? Is there an equivalence proof for T3-006, or should both descriptors remain distinct? |
| T3-016 | `R=["res",2,1]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T3-019 | `R=["res",3,1]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T3-020 | `R=["res",3,2]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T3-021 | `R=["upper_half"]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? Is there an equivalence proof for T3-016, or should both descriptors remain distinct? |
| T3-022 | `R=["primes"]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? |
| T3-035 | `D=["cyclic"], S=["mult",6]` | Orders 6 and 3 have matching optima with only two defined sizes. Is there an orbit argument for a merge with T3-032, or should the two orders be retained? |
| T3-038 | `C=["tol",1], R=["res",2,1]` | All available inputs fit at every defined size. Keep as a control, test at larger sizes, or drop from the development suite? Is there an equivalence proof for T3-016, or should both descriptors remain distinct? |
| T3-039 | `R=["res",2,1], S=["reflect"]` | Even sizes have no usable odd reflection orbit. At odd sizes every available root fits. Does this variant supply an informative search task? |
| T4-015 | `C=["tol",2]` | Can budgets of one and two violations separate beyond size 16? Decide whether to retain both or justify a merge with T4-014. |
| T4-036 | `D=["cyclic"], S=["reflect"]` | Does cyclic reflection have a useful role as a control? Check the role of the cyclic domain before proposing a merge with T4-023. |

## Three decisions before freezing the suite

1. Which solution maps, if any, can transfer a construction when the normalized polynomial changes? These entries currently have lift `none`.
2. Should degenerate symmetries remain as controls? For interval reflection with identity images, each nontrivial orbit contributes a pair with the same sum; a fixed point contributes a self-pair with that sum.
3. Does the cube target distinguish enough variants at sizes 10–16? Fourteen entries are pending and twelve have `never_binds`. Decide whether to keep this target at these sizes or revise the experimental window before freezing it.

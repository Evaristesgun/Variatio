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

## T2 · 2026-12-25 · P3 core (1–3)

**Prediction.** Keep the size and the input set fixed. The proposed lift from T2-007 to T2-000 is the identity, so it preserves cardinality. A set feasible for 007 but infeasible for 000 at the same size would refute the transfer. A discrepancy in either direction would refute equality of the families. These refer to the actual [T2 predicates](lean/Variatio/Pool/T2.lean), including size zero.

| Size | Set | 007 | 000 | Deciding check |
|---|---|---|---|---|
| 0 | ∅ | yes | yes | The interval is empty and there are no pairs. |
| 0 | {1} | no | no | The singleton passes both Sidon tests but lies outside the interval. |
| 23 | {7,17,23} | no | no | {7,23} and {17,17} both give 578 under 000 and 580 under 007. |
| 23 | {8,17,23} | yes | yes | All six sums under 000 are distinct (128, 353, 578, 593, 818, 1058). Each increases by two under 007. |

**Strongest checked result.** In [T2Review.lean](lean/Variatio/T2Review.lean), `lift_card` proves cardinality preservation. In `pair_shift`, the hypothesis `s.card = 2` lets `Multiset.card_eq_two.mp` supply two entries. Rewriting by their multiset equality exposes two added ones, even when the entries coincide. For any two such multisets, `collision_iff` proves that their sums agree under 007 exactly when they agree under 000.

**First gap and next test.** The pool computes Sidon violations by counting excess representations over `A.sym 2`. The next step would be to relate these counts under translation and then compare the full predicates, including their domain condition. `Transfer` and `SameFamily` are statements only. No all-size feasibility theorem or optimum comparison is claimed here. The optional extension is deferred.

**Evidence and assistance.** [Lean output and axiom reports](lean/review-logs/T2Review.txt). The author used AI help with tactics, debugging and checks. The original proofs are retained, including the direct two-multiset proof of `collision_iff`. Recheck from the repository root with `(cd lean && lake env lean Variatio/T2Review.lean)`.

# Variatio development pool review

Python 3.11 · sizes 10 through 16 · four targets

Rebuild with `python export_pools.py`. Run the D and E regression suite with `python -m unittest -v test_pool`. Run `python verifier.py` for the original Part 0 checks (requires NumPy).

The original pool flagged 27 rows and proposed 26 merges. The [T1 review](#t1-review-for-2026-12-14) resolves three rows and examines nine proposals. The [T2 core review](#t2-core-review-for-2026-12-25) checks pair collisions only. The generated snapshot remains unchanged.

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

24 decisions remain open. Reviewers can record `keep`, `drop` or `merge:<id>` in the corresponding decisions file, along with their name, date and rationale. The seven recorded optima describe the development window. A merge requires a mathematical justification.

| Entry | Edit | Review question |
|---|---|---|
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

See the [14 December recommendations](#pre-freeze-recommendations). The proposed tests are still open.

1. Which solution maps, if any, can transfer a construction when the normalized polynomial changes? These entries currently have lift `none`.
2. Should degenerate symmetries remain as controls? For interval reflection with identity images, each nontrivial orbit contributes a pair with the same sum; a fixed point contributes a self-pair with that sum.
3. Does the cube target distinguish enough variants at sizes 10–16? Fourteen entries are pending and twelve have `never_binds`. Decide whether to keep this target at these sizes or revise the experimental window before freezing it.

## T1 review for 2026-12-14

Recorded 2026-12-25.

The nine T1 representatives in the merge table stand. Two comparisons use the same size and seven change the size. Keep the three flagged rows separately. This review records decisions only. It does not apply them to the generated pool, change a lift label or freeze the suite.

**Source and scope.** Evaristesgun, 14 December worksheet P3, pp. 4–8, and the accompanying fingerprint experiments. The notes record 20 minutes independently for 019 and four hours for the extension with AI advice. The transcription and additional finite checks were AI-assisted. The arguments below concern the [T1 predicates](lean/Variatio/Pool/T1.lean) and the [counting rules](lean/Variatio/Grammar.lean). The [Lean checks](lean/Variatio/T1Review.lean) evaluate specific sizes. They do not formalize the general arguments.

### T1-019 and T1-000

**Prediction, refuted.** The initial prediction was that these rows could not merge. A size change with an invertible, cardinality-preserving map in both directions would disprove it.

For any nonnegative n, set m = ⌊(n+2)/3⌋. In increasing order the admissible roots of `T1_019.Feasible n` are exactly 3k−2 for 1 ≤ k ≤ m. The inverse x ↦ (x+2)/3 is integral on these roots. For any subset of [m], each pair sum s becomes 3s−4. Equality of two sums is therefore preserved and reflected, including on self-pairs. Both pointwise maps preserve cardinality and are inverses, so the feasible families correspond with `T1_000.Feasible m`. At n = 0 both ground sets are empty.

At n = 8, the two independent enumerations give the following complete lists.

| Size | 019 on {1,4,7} | 000 on {1,2,3} | Feasible counts |
|---|---|---|---|
| 0 | ∅ | ∅ | 1 and 1 |
| 1 | {1}, {4}, {7} | {1}, {2}, {3} | 3 and 3 |
| 2 | {1,4}, {1,7}, {4,7} | {1,2}, {1,3}, {2,3} | 3 and 3 |
| 3 | {1,4,7} fails since 1+7 = 4+4 | {1,2,3} fails since 1+3 = 2+2 | 0 and 0 |

The same-size claim fails. At size 8 the optimum is 2 for 019 and 4 for 000. The general correspondence above is a paper proof. A future formal check would need to transport the multiplicities in `Cond.violations` across the bijection.

### Nine merge verdicts

Each ID denotes its `T1_NNN.Feasible` predicate. The expansion sends representative roots k in [m] to the row's permitted roots x in [n]. The inverse is defined on those roots only. Division in the size column rounds down. The last column gives the tested sizes (n, m).

| Row | Representative | Verdict | m | Expansion | Inverse | Check |
|---|---|---|---|---|---|---|
| 007 | 004 | identical | n | k | x | (8, 8) |
| 012 | 000 | identical | n | k | x | (8, 8) |
| 016 | 000 | rescaled | (n+1)/2 | 2k−1 | (x+1)/2 | (7, 4) |
| 017 | 000 | rescaled | n/2 | 2k | x/2 | (8, 4) |
| 018 | 000 | rescaled | n/3 | 3k | x/3 | (9, 3) |
| 019 | 000 | rescaled | (n+2)/3 | 3k−2 | (x+2)/3 | (8, 3) |
| 020 | 000 | rescaled | (n+1)/3 | 3k−1 | (x+1)/3 | (8, 3) |
| 021 | 000 | rescaled | n−⌊n/2⌋ | k+⌊n/2⌋ | x−⌊n/2⌋ | (7, 4) |
| 038 | 014 | rescaled | (n+1)/2 | 2k−1 | (x+1)/2 | (7, 4) |

- **007.** Every two-term square sum increases by 2, even on a repeated root. Every collision survives in both directions. This is the same pair calculation as in the [T2 review](lean/Variatio/T2Review.lean).
- **012.** A collision a+b = c+d of distinct unordered pairs gives a−c = d−b. Neither difference vanishes, since a = c would imply b = d. The ordered pairs (a,c) and (d,b) differ, since otherwise the original pairs coincide. Conversely, equality of differences from distinct off-diagonal ordered pairs gives a+b = c+d. Equality of the two unordered pairs would imply either a = c (a zero difference) or a = d and b = c (the same ordered pair). This also covers a self-pair in the sum test.
- **016–021 and 038.** Each expansion enumerates the permitted roots once. For x = ak+b with a positive, every pair sum s becomes as+2b. Distinct sums stay distinct, and the inverse recovers every pair. All multiplicities agree after reindexing. For 038 this preserves the full sum of excess multiplicities, hence the budget of one used by 014.
- **Scoring.** Identity works both ways at the same size for 007 and 012 relative to their representatives. For a rescaled row, forgetting the restriction gives a same-size construction in its representative. The reverse direction uses size m. In particular, 038 maps to the tolerant 014. A strict 000 score still requires a strict Sidon check. Likewise, equivalence to 004 does not by itself score a construction on 000.

**Transcription checks.** For 021, the identity is the one-way inclusion. The inverse size change needs a translation. The odd, tolerance-one comparison is 038 with 014, as in the worksheet table. There are ⌈n/2⌉ odd roots. For 022 and 036 the notebook descriptors use ordinary Sidon sums of the roots, so the comparisons belong to T1 despite the variable names in the notes.

### Three keep decisions

| Entry | Decision and evidence |
|---|---|
| T1-006 | **Keep as a baseline.** All roots fit at 10–16. The conjecture that they always fit fails because 59⁴+158⁴ = 133⁴+134⁴ = 635318657. The four-root witness fails `T1_006.Feasible 158` and persists at every larger size. |
| T1-022 | **Keep separate from T1-002.** Matching fingerprints at 10–16 do not persist. At n = 1, 5 and 17 the optima (primes, nonzero squares mod 5) are (0,1), (3,2) and (5,4). At 17 the check enumerates the subsets of each allowed ground set using its actual predicate. |
| T1-036 | **Keep as a control, separate from T1-023.** At both 2 and 4 the optima (cyclic, interval) are (1,2). At 6 both are 2. Two reflection orbits would give two distinct pairs of sum 0 modulo n or n+1 in the interval. A fixed point contributes its self-pair, so each feasible set has at most one orbit and at most two roots. The upper bound alone does not imply attainment. |

**Finite cross-check for 006.** The worksheet found that every input fits through 99, then reported failure throughout 158–199. Enumerating the 19,900 unordered pairs with repetition in [199] by their fourth-power sums gives just the collision above. Thus the optimum is n through 157 and n−1 for 158–199, since deleting 158 removes that collision. This enumeration is separate from the Lean check of the four-root witness. No exact optimum beyond 199 is inferred.

### Pre-freeze recommendations

1. **Changed map.** For a proposed lift Φ_f(S) = {f(a) ∣ a ∈ S} into [f(n)], verify the target domain, cardinality and target predicate before scoring. Exclude unverified lifts from transfer scores. Compare fingerprint MSE with target reach on aligned sizes and equal budgets. A nonnegative Spearman correlation would refute the predicted negative association. MSE alone cannot certify a merge.
2. **Symmetry.** Separate bounded-optimum controls from the main ranking. Check whether recognition of the symmetry constraint on unseen sizes beats random guessing. Failure to beat that baseline undermines their use as a diagnostic.
3. **Cubes.** Test a stratified sample from each of the ten integer intervals (30i, 30(i+1)] for i = 0,…,9. The proposed coverage guarantee fails if an admissible sample detects binding constraints in fewer than 8 of the 12 previously inactive T3 rows. This is a proposed test. The 10–16 fingerprints remain unchanged.

[Decision log](decisions_dev_T1.jsonl) · [Lean run](lean/review-logs/T1Review.txt). Recheck with `(cd lean && lake env lean Variatio/T1Review.lean)`. For each rescaled row the check enumerates the two feasible families independently and verifies both maps, cardinality and both round trips.

## T2 core review for 2026-12-25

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

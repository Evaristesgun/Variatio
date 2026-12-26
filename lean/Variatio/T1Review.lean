import Variatio.Pool.T1

/-!
# T1 review · week of 14 December 2026

Finite regression checks for the nine proposed merges and the three keep decisions.
The arguments for arbitrary sizes are in REVIEW.md. These checks leave the pool unchanged.
-/
namespace Variatio.T1Review

open Variatio.Pool.T1

private def family (n : ℕ) (p : Finset ℕ → Prop) [DecidablePred p] : Finset (Finset ℕ) :=
  (interval n).powerset.filter p

-- Test both directions on independently enumerated families, including the empty set.
private def matchesFamilies (row rep : Finset (Finset ℕ)) (expand shrink : ℕ → ℕ) : Bool :=
  decide (rep.image (fun A => A.image expand) = row) &&
  decide (row.image (fun A => A.image shrink) = rep) &&
  decide (∀ A ∈ rep, (A.image expand).card = A.card ∧ (A.image expand).image shrink = A) &&
  decide (∀ A ∈ row, (A.image shrink).card = A.card ∧ (A.image shrink).image expand = A)

-- Same-size merges. Each equality compares all subsets, not only the optima.
#guard family 8 (T1_007.Feasible 8) = family 8 (T1_004.Feasible 8)
#guard family 8 (T1_012.Feasible 8) = family 8 (T1_000.Feasible 8)

-- Rescaled merges. The first function maps the representative to the restricted row.
#guard matchesFamilies (family 7 (T1_016.Feasible 7)) (family 4 (T1_000.Feasible 4))
  (fun k => 2*k - 1) (fun x => (x+1)/2)
#guard matchesFamilies (family 8 (T1_017.Feasible 8)) (family 4 (T1_000.Feasible 4))
  (fun k => 2*k) (fun x => x/2)
#guard matchesFamilies (family 9 (T1_018.Feasible 9)) (family 3 (T1_000.Feasible 3))
  (fun k => 3*k) (fun x => x/3)
#guard matchesFamilies (family 8 (T1_019.Feasible 8)) (family 3 (T1_000.Feasible 3))
  (fun k => 3*k - 2) (fun x => (x+2)/3)
#guard matchesFamilies (family 8 (T1_020.Feasible 8)) (family 3 (T1_000.Feasible 3))
  (fun k => 3*k - 1) (fun x => (x+1)/3)
#guard matchesFamilies (family 7 (T1_021.Feasible 7)) (family 4 (T1_000.Feasible 4))
  (fun k => k + 3) (fun x => x - 3)
#guard matchesFamilies (family 7 (T1_038.Feasible 7)) (family 4 (T1_014.Feasible 4))
  (fun k => 2*k - 1) (fun x => (x+1)/2)

-- T1-019 at n = 8. Independently count sizes 0, 1, 2, 3 on each side.
private def counts (F : Finset (Finset ℕ)) : List ℕ :=
  (List.range 4).map fun k => (F.filter (fun A => A.card = k)).card

#eval counts (family 8 (T1_019.Feasible 8))
#eval counts (family 3 (T1_000.Feasible 3))
#guard counts (family 8 (T1_019.Feasible 8)) = [1,3,3,0]
#guard counts (family 3 (T1_000.Feasible 3)) = [1,3,3,0]
#guard T1_019.optimum 8 = some 2 ∧ T1_000.optimum 8 = some 4

-- Keep T1-006 as a baseline. The full interval cannot work from 158 onward.
#guard 59^4 + 158^4 = 133^4 + 134^4
#guard ¬ T1_006.Feasible 158 {59, 133, 134, 158}

-- Keep T1-022 distinct from T1-002. At 17 enumerate only the allowed inputs.
#guard T1_022.optimum 1 = some 0 ∧ T1_002.optimum 1 = some 1
#guard T1_022.optimum 5 = some 3 ∧ T1_002.optimum 5 = some 2
#guard (((interval 17).filter Nat.Prime).powerset.filter (T1_022.Feasible 17)).sup Finset.card = 5
#guard ((intervalNzsq 5 17).powerset.filter (T1_002.Feasible 17)).sup Finset.card = 4

-- Keep T1-036 as a control. Order here is cyclic, then interval.
#guard T1_036.optimum 2 = some 1 ∧ T1_023.optimum 2 = some 2
#guard T1_036.optimum 4 = some 1 ∧ T1_023.optimum 4 = some 2
#guard T1_036.optimum 6 = some 2 ∧ T1_023.optimum 6 = some 2

end Variatio.T1Review

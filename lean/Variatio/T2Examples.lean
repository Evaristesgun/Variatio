import Variatio.Pool.T2

namespace Variatio.T2Examples

open Variatio.Pool.T2

/-- The odd-root restriction gives an identity lift at every size. -/
theorem oddRoots_embed {n : ℕ} {A : Finset ℕ}
    (h : T2_016.Feasible n A) : T2_000.Feasible n A :=
  ⟨h.1, h.2.1, trivial, trivial⟩

/-- A Python search returned these nine roots at size 12. -/
def roots12 : Finset ℕ := {1, 2, 3, 4, 5, 6, 8, 9, 10}

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem roots12_certificate :
    T2_000.Feasible 12 roots12 ∧ roots12.card = 9 := by decide +kernel

end Variatio.T2Examples

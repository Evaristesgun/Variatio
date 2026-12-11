import Mathlib.Data.Finset.Sym
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Powerset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Nat.Prime.Defs

/-!
# The Variatio grammar in Lean: vocabulary

Every entry of a Variatio pool is a parent proposition with some of its conditions replaced.
For the additive construction problems T1–T4 a proposition has the shape

  *conditions* on a finite set `A` of inputs, and a *conclusion* about the largest such `A`.

The conditions come in five slots, one per axis of the grammar table:

* `D`: which inputs exist at size `n`, and whether arithmetic is in `ℤ` or in `ℤ/n`;
* `f`: the map applied to each input before sums or differences are taken;
* `C`: the representation condition on those sums or differences;
* `R`: a restriction on the inputs themselves;
* `S`: a symmetry the set must have.

This file fixes the meaning of every word that can fill a slot. `lean_printer.py` writes one
Lean block per pool entry using only these words, so the semantics of all variants lives here,
in one place, and the printer only fills slots.

Conventions.
* A modulus `m = 0` means "no reduction". Lean has `x % 0 = x` on `ℕ` and on `ℤ`, so the
  interval domain and the cyclic domain `ℤ/n` share one definition of every condition.
* Every predicate is decidable, so `#eval` and `#guard` compute exact optima at small sizes,
  which `test_lean_printer.py` compares with an independent Python computation.
-/

namespace Variatio

open Finset

/-! ## C: representation conditions -/

/-- `∑_v (count v − cap)⁺`, where `count v` is the number of representations `s ∈ reps` with
`val s = v`. Truncated subtraction on `ℕ` is exactly the positive part. -/
def excess {α β : Type*} [DecidableEq β] (reps : Finset α) (val : α → β) (cap : ℕ) : ℕ :=
  ∑ v ∈ reps.image val, ((reps.filter fun s => val s = v).card - cap)

/-- The base conditions of axis `C` (the value `tol` is `ViolatesAtMost` below). -/
inductive Cond where
  /-- Each value is `f x + f y` for at most one multiset `{x, y}`; `x = y` is allowed. -/
  | sidon
  /-- The same, over pairs with `x ≠ y` only. -/
  | weakSidon
  /-- `B_h[g]`: each value is a sum of `h` images for at most `g` multisets of size `h`. -/
  | bh (h g : ℕ)
  /-- Each value, zero included, is `f x − f y` for at most `g` ordered pairs with `x ≠ y`. -/
  | diff (g : ℕ)
  deriving DecidableEq, Repr

/-- The sum of the images of a multiset of inputs, reduced mod `m`. -/
def imageSum (f : ℕ → ℕ) (m : ℕ) (s : Multiset ℕ) : ℕ := (s.map f).sum % m

/-- The violation count of a base condition for the images of `A` under `f`, mod `m`. -/
def Cond.violations : Cond → (ℕ → ℕ) → ℕ → Finset ℕ → ℕ
  | .sidon,     f, m, A => excess (A.sym 2) (fun s => imageSum f m s.1) 1
  | .weakSidon, f, m, A => excess (A.powersetCard 2) (fun s => imageSum f m s.1) 1
  | .bh h g,    f, m, A => excess (A.sym h) (fun s => imageSum f m s.1) g
  | .diff g,    f, m, A => excess A.offDiag (fun p => ((f p.1 : ℤ) - f p.2) % (m : ℤ)) g

/-- `C = ["sidon"]`: the images of `A` under `f`, mod `m`, form a Sidon set. -/
abbrev Sidon (f : ℕ → ℕ) (m : ℕ) (A : Finset ℕ) : Prop :=
  Cond.sidon.violations f m A = 0

/-- `C = ["weak_sidon"]`. -/
abbrev WeakSidon (f : ℕ → ℕ) (m : ℕ) (A : Finset ℕ) : Prop :=
  Cond.weakSidon.violations f m A = 0

/-- `C = ["bh", h, g]`: a `B_h[g]` set. -/
abbrev Bh (h g : ℕ) (f : ℕ → ℕ) (m : ℕ) (A : Finset ℕ) : Prop :=
  (Cond.bh h g).violations f m A = 0

/-- `C = ["diff", g]`: difference multiplicity at most `g`. -/
abbrev DiffAtMost (g : ℕ) (f : ℕ → ℕ) (m : ℕ) (A : Finset ℕ) : Prop :=
  (Cond.diff g).violations f m A = 0

/-- `C = ["tol", t]`: the target's own condition `c` with at most `t` violations. -/
abbrev ViolatesAtMost (t : ℕ) (c : Cond) (f : ℕ → ℕ) (m : ℕ) (A : Finset ℕ) : Prop :=
  c.violations f m A ≤ t

/-! ## D: domains of inputs -/

/-- `x mod p` is a nonzero square mod `p`. -/
abbrev NonzeroSquareMod (p x : ℕ) : Prop :=
  x % p ≠ 0 ∧ ∃ y ∈ range p, y ^ 2 % p = x % p

/-- `D = ["interval"]`: inputs `1, …, n`, arithmetic in `ℤ` (modulus `0`). -/
abbrev interval (n : ℕ) : Finset ℕ := Icc 1 n

/-- `D = ["cyclic"]`: inputs `0, …, n − 1` of `ℤ/n`, arithmetic mod `n`. -/
abbrev cyclic (n : ℕ) : Finset ℕ := range n

/-- `D = ["interval_res", p, "nzsq"]`: inputs `1, …, n` whose residue mod `p` is a nonzero
square; arithmetic in `ℤ`. -/
abbrev intervalNzsq (p n : ℕ) : Finset ℕ := (Icc 1 n).filter (NonzeroSquareMod p)

/-! ## S: symmetries -/

/-- `u` is a unit of multiplicative order exactly `k` mod `n`. -/
abbrev UnitOfOrder (n u k : ℕ) : Prop :=
  Nat.Coprime u n ∧ u ^ k % n = 1 % n ∧ ∀ j ∈ Ioo 0 k, u ^ j % n ≠ 1 % n

/-! ## The conclusion side -/

/-- The exact optimum: the size of the largest feasible subset of `inputs`, or `none` where
the problem is undefined at this size (a symmetry with no unit of the required order, or a
translation by `n / d` with `d ∤ n`). -/
def optimumOf (inputs : Finset ℕ) (defined : Prop) [Decidable defined]
    (feasible : Finset ℕ → Prop) [DecidablePred feasible] : Option ℕ :=
  if defined then some ((inputs.powerset.filter feasible).sup card) else none

/-- Growth at least `N^{a/b − o(1)}`, written without real powers: for every `k ≥ 1`,
eventually `N^{ak−b} ≤ F(N)^{bk}`, that is `F(N) ≥ N^{a/b − 1/k}`. Sizes where `F` is undefined
are skipped.

With `a = b = 1` this is `F(N) = N^{1−o(1)}`, the form of `erdos_773` in
`google-deepmind/formal-conjectures` (`∀ ε > 0, ∀ᶠ N in atTop, N^{1−ε} ≤ F(N)`), stated here over
`ℕ` only. The two forms are equivalent; that equivalence is not yet proved in this file. -/
def GrowthAtLeast (a b : ℕ) (F : ℕ → Option ℕ) : Prop :=
  ∀ k ≥ 1, ∃ N₀, ∀ N ≥ N₀, ∀ v ∈ F N, N ^ (a * k - b) ≤ v ^ (b * k)

end Variatio

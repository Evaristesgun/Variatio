import Variatio.Pool.T2

namespace Variatio.T2Review

open Variatio.Pool.T2

def lift (_n : ℕ) (A : Finset ℕ) : Finset ℕ := A
--对于固定的n, A，lift 函数可以将映射f的变化转换为域Α的变换，但是如果前后基数不一致，就会导出矛盾--

def Transfer : Prop :=
  ∀ (n : ℕ) (A : Finset ℕ), T2_007.Feasible n A →
    T2_000.Feasible n (lift n A) ∧ (lift n A).card = A.card

def SameFamily : Prop :=
  ∀ (n : ℕ) (A : Finset ℕ), T2_007.Feasible n A ↔ T2_000.Feasible n A

theorem lift_card (n : ℕ) (A : Finset ℕ) : (lift n A).card = A.card := by
  rfl

-- P3 (2). Both verdicts use the pool predicates, in order 007, 000.
def verdicts (n : ℕ) (A : Finset ℕ) : Bool × Bool :=
  (decide (T2_007.Feasible n A), decide (T2_000.Feasible n A))

#eval verdicts 0 ∅
#eval verdicts 0 {1}
#eval verdicts 23 {7, 17, 23}
#eval verdicts 23 {8, 17, 23}

#guard verdicts 0 ∅ = (true, true)
#guard verdicts 0 {1} = (false, false)
#guard verdicts 23 {7, 17, 23} = (false, false)
#guard verdicts 23 {8, 17, 23} = (true, true)

-- n = 0 有定义。空集无二元表示，{1} 则只在定义域处失败。
#guard T2_000.Defined 0 ∧ T2_007.Defined 0
#guard interval 0 = ∅
#guard ¬ ({1} : Finset ℕ) ⊆ interval 0
#guard Sidon (fun x => x ^ 2) 0 {1} ∧ Sidon (fun x => 1 + x ^ 2) 0 {1}

-- 两个三元集都在定义域内。第一个有两种不同表示，其中一种是对角线。
#guard ({7, 17, 23} : Finset ℕ) ⊆ interval 23
#guard ({8, 17, 23} : Finset ℕ) ⊆ interval 23
#guard ({7, 23} : Multiset ℕ) ≠ {17, 17}
#guard imageSum (fun x => x ^ 2) 0 {7, 23} = 578
#guard imageSum (fun x => x ^ 2) 0 {17, 17} = 578
#guard imageSum (fun x => 1 + x ^ 2) 0 {7, 23} = 580
#guard imageSum (fun x => 1 + x ^ 2) 0 {17, 17} = 580
-- 第二个有六种表示，000 的六个和值互异。007 统一加 2。
#guard (({8, 17, 23} : Finset ℕ).sym 2).card = 6
#guard (({8, 17, 23} : Finset ℕ).sym 2).image
    (fun s => imageSum (fun x => x ^ 2) 0 s.1) = {128, 353, 578, 593, 818, 1058}

theorem pair_shift (s : Multiset ℕ) (hs : s.card = 2) :
    imageSum (fun x => 1 + x ^ 2) 0 s =
      imageSum (fun x => x ^ 2) 0 s + 2 := by
  have hp : ∃ x y : ℕ, s = {x, y} := Multiset.card_eq_two.mp hs
  obtain ⟨x, y, hxy⟩ := hp
  rw[hxy]
  simp [imageSum]
  omega

theorem collision_iff (s t : Multiset ℕ) (hs : s.card = 2) (ht : t.card = 2) :
    imageSum (fun x => 1 + x ^ 2) 0 s = imageSum (fun x => 1 + x ^ 2) 0 t ↔
    imageSum (fun x => x ^ 2) 0 s = imageSum (fun x => x ^ 2) 0 t := by
  have hp : ∃ x1 y1 : ℕ, s = {x1, y1} := by
    exact Multiset.card_eq_two.mp hs
  have hq : ∃ x2 y2 : ℕ, t = {x2, y2} := by
    exact Multiset.card_eq_two.mp ht
  obtain ⟨x1, y1, h1⟩ := hp
  obtain ⟨x2, y2, h2⟩ := hq
  rw[h1]
  rw[h2]
  simp[imageSum]
  omega

#print axioms lift_card
#print axioms pair_shift
#print axioms collision_iff


end Variatio.T2Review

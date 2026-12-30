/- BALANCE, core equivalence (3 ⇔ 4). Statement only, fixed before any proof. Std only, no Mathlib.
   Boundary: closed walks, where the note says simple cycles. Ratios live in any group, so positive reals under multiplication are one case. -/
namespace AxiomBalance

class Grp (G : Type) where
  mul : G → G → G
  one : G
  inv : G → G
  assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  inv_mul : ∀ a, mul (inv a) a = one

open Grp

/-- walks along edges, in the given direction -/
inductive Walk {V : Type} (E : V → V → Prop) : V → V → Type
  | nil (a : V) : Walk E a a
  | cons {a b c : V} (h : E a b) (w : Walk E b c) : Walk E a c

/-- ratios multiplied along a walk -/
def prod {V G : Type} [Grp G] {E : V → V → Prop} (r : V → V → G) : {a b : V} → Walk E a b → G
  | _, _, .nil _ => one
  | _, _, .cons (a := a) (b := b) _ w => mul (r a b) (prod r w)

/-- weights that agree with every edge ratio: π_b = π_a · r_ab -/
def Weights {V G : Type} [Grp G] (E : V → V → Prop) (r : V → V → G) (p : V → G) : Prop :=
  ∀ a b, E a b → p b = mul (p a) (r a b)

/-- the note's setting: two-way edges with inverse ratios, connected -/
structure Setting {V G : Type} [Grp G] (E : V → V → Prop) (r : V → V → G) : Prop where
  symm : ∀ a b, E a b → E b a
  back : ∀ a b, E a b → r b a = inv (r a b)
  conn : ∀ a b, Nonempty (Walk E a b)

/-- weights exist exactly if every closed walk multiplies to one -/
def LoopTest : Prop :=
  ∀ (V G : Type) [Grp G] (E : V → V → Prop) (r : V → V → G), Nonempty V → Setting E r →
    ((∃ p, Weights E r p) ↔ ∀ (a : V) (w : Walk E a a), prod r w = one)

/-- the weights are unique up to one common factor -/
def OneScale : Prop :=
  ∀ (V G : Type) [Grp G] (E : V → V → Prop) (r : V → V → G), Setting E r →
    ∀ p q, Weights E r p → Weights E r q → ∃ c, ∀ v, q v = mul c (p v)

/-- knowing against constructing, on a bridge: with no closed-walk obstruction at all, two ratio readings that differ on one edge
    of a two-vertex graph both have weights, and those weights differ in more than scale -/
def BridgeMatters : Prop :=
  ∀ (G : Type) [Grp G] (x y : G), x ≠ y →
    ∃ (r s : Bool → Bool → G), r false true = x ∧ s false true = y ∧
      (∃ p, Weights (fun a b => a ≠ b) r p) ∧ (∃ q, Weights (fun a b => a ≠ b) s q) ∧
      ∀ p q, Weights (fun a b => a ≠ b) r p → Weights (fun a b => a ≠ b) s q → ¬ ∃ c, ∀ v, q v = mul c (p v)

end AxiomBalance

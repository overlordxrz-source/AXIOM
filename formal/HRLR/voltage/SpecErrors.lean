import Spec
/- VOLTAGE, wrong replies. Statements only, fixed before any proof. A panel is now a list of questions fixed in advance; at most t of the
   replies received may be wrong, each in any way whatever, and nobody says which. A question may stand in the list more than once
   (the note allows only simple panels); its copies may then be answered differently. Nothing here is about adaptive solvers. -/
namespace AxiomVoltage
open Lean.Grind

section
variable {K : Type} [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]

open Classical in
/-- at how many places of the list the received replies r 0, r 1, ... are not those of the walk P -/
noncomputable def misses {n : Nat} (P : Fin n → Fin n → K) : List (Fin n × Fin n) → (Nat → Fin n → K) → Nat
  | [], _ => 0
  | x :: l, r => (if Answer P x.1 x.2 (r 0) then 0 else 1) + misses P l fun k => r (k + 1)
end

/-- with at most t wrong replies only one walk is possible -/
def Repairs (K : Type) [Field K] [LE K] [LT K] {n : Nat} (t : Nat) (l : List (Fin n × Fin n)) : Prop :=
  ∀ P Q : Fin n → Fin n → K, Chain P → Chain Q → ∀ r, misses P l r ≤ t → misses Q l r ≤ t → P = Q

/-- with at most t wrong replies the verdict "is there a network?" is still fixed -/
def Settles (K : Type) [Field K] [LE K] [LT K] {n : Nat} (t : Nat) (l : List (Fin n × Fin n)) : Prop :=
  ∀ P Q : Fin n → Fin n → K, Chain P → Chain Q → ∀ r, misses P l r ≤ t → misses Q l r ≤ t → (Represented P ↔ Represented Q)

open Classical in
/-- how many questions of the list, not counting those that touch i, have one end in A and the other outside -/
noncomputable def crossing {n : Nat} (i : Fin n) (A : Fin n → Prop) : List (Fin n × Fin n) → Nat
  | [] => 0
  | x :: l => (if x.1 ≠ i ∧ x.2 ≠ i ∧ (A x.1 ↔ ¬ A x.2) then 1 else 0) + crossing i A l

/-- without any one label, every way to cut the others in two is crossed by at least 2t+1 questions -/
def Strong {n : Nat} (t : Nat) (l : List (Fin n × Fin n)) : Prop :=
  ∀ (i : Fin n) (A : Fin n → Prop), (∃ a, a ≠ i ∧ A a) → (∃ b, b ≠ i ∧ ¬ A b) → 2 * t + 1 ≤ crossing i A l

/-- every question names two different labels -/
def Proper {n : Nat} (l : List (Fin n × Fin n)) : Prop := ∀ x ∈ l, x.1 ≠ x.2

/-- no question twice, not even turned round -/
def Simple {n : Nat} (l : List (Fin n × Fin n)) : Prop := l.Pairwise fun x y => x ≠ y ∧ x ≠ (y.2, y.1)

/-- t wrong replies can be put right exactly if every cut is crossed often enough -/
def RepairIsCut : Prop := ∀ (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n t : Nat) (l : List (Fin n × Fin n)), 3 ≤ n → Proper l → (Repairs K t l ↔ Strong t l)

/-- the bare verdict needs just as much -/
def SettleIsCut : Prop := ∀ (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n t : Nat) (l : List (Fin n × Fin n)), 3 ≤ n → Proper l → (Settles K t l ↔ Strong t l)

/-- such a panel has at least n(t+1) questions, repeated questions included -/
def PriceAtLeast : Prop := ∀ (n t : Nat) (l : List (Fin n × Fin n)), 3 ≤ n → Proper l → Strong t l → n * (t + 1) ≤ l.length

/-- and n(t+1) different questions are enough as soon as n is at least 2t+3 -/
def PriceReached : Prop := ∀ n t : Nat, 2 * t + 3 ≤ n → ∃ l : List (Fin n × Fin n), Proper l ∧ Simple l ∧ l.length = n * (t + 1) ∧ Strong t l

/-- with fewer labels no panel without repetition does it -/
def TooSmall : Prop := ∀ (n t : Nat) (l : List (Fin n × Fin n)), 3 ≤ n → Proper l → Simple l → Strong t l → 2 * t + 3 ≤ n

end AxiomVoltage

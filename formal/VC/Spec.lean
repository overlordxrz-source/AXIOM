import Std
open Lean.Grind
namespace AxiomVC
variable {K S : Type} [Field K]

def Regular (A B : S → K) : Prop :=
  ∀ s, A s ≠ 0 ∨ B s ≠ 0

def Covers (A B : S → K) : Prop :=
  ∀ u v : K, (u ≠ 0 ∨ v ≠ 0) →
    ∃ s, (A s ≠ 0 ∨ B s ≠ 0) ∧ A s * v = B s * u

def SafeLinear (A B : S → K) : Prop :=
  ∃ c d : K, (c ≠ 0 ∨ d ≠ 0) ∧ ∀ s, c * A s + d * B s ≠ 0

def LinearCriterion : Prop :=
  ∀ {K S : Type} [Field K] (A B : S → K),
    Regular A B → (SafeLinear A B ↔ ¬ Covers A B)

def SquareLaw (K : Type) [Field K] : Prop :=
  ∀ a b : K, (a ≠ 0 ∨ b ≠ 0) → a*a+b*b ≠ 0

def QuadraticSafety : Prop :=
  ∀ {K S : Type} [Field K] (A B : S → K),
    SquareLaw K → Regular A B → ∀ s, A s*A s+B s*B s ≠ 0

def A89 (x y : K) := x*x + y*y - 1
def B89 (x y : K) := x - y
def F89 (x y : K) := 1 - x*x - 2*x*y + y*y
def G89 (x y : K) := 1 + x*x - 2*x*y - y*y

def Derivatives89 : Prop :=
  ∀ {K : Type} [Field K] (x y : K),
    2*x*F89 x y + 2*y*G89 x y = -2*(x+y)*A89 x y ∧
    F89 x y - G89 x y = -2*(x+y)*B89 x y

def Coverage89 : Prop :=
  ∀ {K : Type} [Field K], (2 : K) ≠ 0 →
    (∀ r : K, ∃ s : K, s*s = r*r + 2) →
    Covers (fun t : K => A89 t (-t)) (fun t => B89 t (-t))
end AxiomVC

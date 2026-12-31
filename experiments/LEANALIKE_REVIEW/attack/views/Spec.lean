/- BEST_VIEWS, Theorem 2 (31 December 2026): if every representation of a question is allowed, its least cost depends only on how many worlds
   have the answer yes. The statements, fixed before any proof. Std only. -/
namespace AxiomViews

/-- n yes/no things, each with its value -/
abbrev World (n : Nat) := Fin n → Bool

/-- one more thing in front -/
def cons {n : Nat} (b : Bool) (w : World n) : World (n + 1) := Fin.cases b w

/-- a number g w for each world, added up over all 2^n worlds -/
def total : (n : Nat) → (World n → Nat) → Nat
  | 0, g => g fun i => i.elim0
  | n + 1, g => total n (fun w => g (cons false w)) + total n (fun w => g (cons true w))

/-- in how many worlds the answer is yes -/
def count {n : Nat} (f : World n → Bool) : Nat := total n fun w => if f w then 1 else 0

/-- a way to answer: say it, or ask for the value of one thing and go on -/
inductive Tree (n : Nat) where
  | say (b : Bool) : Tree n
  | ask (i : Fin n) (no yes : Tree n) : Tree n

/-- what the way answers in world w -/
def Tree.result {n : Nat} : Tree n → World n → Bool
  | say b, _ => b
  | ask i no yes, w => if w i then yes.result w else no.result w

/-- how many questions it asks in world w -/
def Tree.asked {n : Nat} : Tree n → World n → Nat
  | say _, _ => 0
  | ask i no yes, w => 1 + if w i then yes.asked w else no.asked w

/-- a representation: every world gets a new name, all 2^n names are used, none twice. The things that are asked about are those of the new names. -/
structure Renaming (n : Nat) where
  to : World n → World n
  back : World n → World n
  back_to : ∀ w, back (to w) = w
  to_back : ∀ w, to (back w) = w

/-- in some representation some way answers f in every world, and asks P questions, added up over all worlds -/
def CanDo {n : Nat} (f : World n → Bool) (P : Nat) : Prop :=
  ∃ (s : Renaming n) (t : Tree n), (∀ w, t.result w = f (s.to w)) ∧ total n t.asked = P

/-- P is the least such number, over all representations and all ways -/
def Least {n : Nat} (f : World n → Bool) (P : Nat) : Prop := CanDo f P ∧ ∀ Q, CanDo f Q → P ≤ Q

/-- the price: 2^v is the largest power of 2 that divides the number of yes worlds -/
def PriceFormula : Prop := ∀ (n v : Nat) (f : World n → Bool), 0 < count f → count f < 2 ^ n → 2 ^ v ∣ count f → ¬ 2 ^ (v + 1) ∣ count f →
  Least f (2 ^ (n + 1) - 2 ^ (v + 1))

/-- a question with the same answer in every world costs nothing -/
def ConstantsFree : Prop := ∀ (n : Nat) (f : World n → Bool), count f = 0 ∨ count f = 2 ^ n → Least f 0

/-- the build of the question says nothing beyond that number -/
def OnlyCountMatters : Prop := ∀ (n P : Nat) (f g : World n → Bool), count f = count g → (Least f P ↔ Least g P)

end AxiomViews

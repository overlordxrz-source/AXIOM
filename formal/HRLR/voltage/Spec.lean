/- VOLTAGE, the error-free part. Statements only, fixed before any proof. Std only, no Mathlib. K is any ordered field (rationals, reals).
   An answer is given by its equations: 1 at a, 0 at b, elsewhere the average over the next step. That these numbers are the
   probabilities "hit a before b" is written mathematics, as is everything about wrong replies. -/
namespace AxiomVoltage
open Lean.Grind

section
variable {K : Type} [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]

def sum : {n : Nat} → (Fin n → K) → K
  | 0, _ => 0
  | _ + 1, f => f 0 + sum fun i => f i.succ

/-- b can be reached from a in finitely many steps of E -/
inductive Joined {V : Type} (E : V → V → Prop) : V → V → Prop
  | refl (a : V) : Joined E a a
  | step {a b c : V} : E a b → Joined E b c → Joined E a c

/-- a walk on n labelled states: P i j = chance to step from i to j; never stays put; every state can reach every other -/
structure Chain {n : Nat} (P : Fin n → Fin n → K) : Prop where
  nonneg : ∀ i j, 0 ≤ P i j
  row : ∀ i, sum (P i) = 1
  hold : ∀ i, P i i = 0
  reach : ∀ i j, Joined (fun a b => 0 < P a b) i j

/-- the whole reply to the question "a before b?" -/
structure Answer {n : Nat} (P : Fin n → Fin n → K) (a b : Fin n) (h : Fin n → K) : Prop where
  one : h a = 1
  zero : h b = 0
  mean : ∀ j, j ≠ a → j ≠ b → h j = sum fun k => P j k * h k

/-- P and Q give the same reply to every question of the panel G -/
def SameReplies {n : Nat} (G : Fin n → Fin n → Prop) (P Q : Fin n → Fin n → K) : Prop :=
  ∀ a b, a ≠ b → G a b → ∀ h, Answer P a b h ↔ Answer Q a b h

/-- one resistor network on the same labels: symmetric conductances, connected -/
structure Network {n : Nat} (c : Fin n → Fin n → K) : Prop where
  symm : ∀ i j, c i j = c j i
  nonneg : ∀ i j, 0 ≤ c i j
  loop : ∀ i, c i i = 0
  conn : ∀ i j, Joined (fun a b => 0 < c a b) i j

/-- P can be seen as a resistor network: one network whose voltages (current balance at every free state) are all the replies of P -/
def Represented {n : Nat} (P : Fin n → Fin n → K) : Prop :=
  ∃ c, Network c ∧ ∀ a b, a ≠ b → ∀ h, Answer P a b h → ∀ j, j ≠ a → j ≠ b → (sum fun k => c j k * (h k - h j)) = 0

/-- a solver asks questions, each choice free to depend on all replies so far, and ends with yes or no -/
inductive Solver (n : Nat) (K : Type)
  | say : Bool → Solver n K
  | ask (a b : Fin n) : a ≠ b → ((Fin n → K) → Solver n K) → Solver n K

/-- on the walk P the solver asks the list l and says v -/
inductive Run {n : Nat} (P : Fin n → Fin n → K) : Solver n K → List (Fin n × Fin n) → Bool → Prop
  | say (v : Bool) : Run P (.say v) [] v
  | ask {a b : Fin n} {ne : a ≠ b} {f : (Fin n → K) → Solver n K} {h : Fin n → K} {l : List (Fin n × Fin n)} {v : Bool} :
      Answer P a b h → Run P (f h) l v → Run P (.ask a b ne f) ((a, b) :: l) v
end

/-- the panel stays connected when any one label is taken away -/
def Good {n : Nat} (G : Fin n → Fin n → Prop) : Prop :=
  ∀ i a b, a ≠ i → b ≠ i → Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a b

/-- every question has exactly one reply -/
def OneReply : Prop := ∀ (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n : Nat) (P : Fin n → Fin n → K), Chain P → ∀ a b, a ≠ b → ∃ h, Answer P a b h ∧ ∀ h', Answer P a b h' → h' = h

/-- a panel determines every walk exactly if it is good -/
def PanelDetermines : Prop := ∀ (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n : Nat) (G : Fin n → Fin n → Prop), 3 ≤ n →
    ((∀ P Q : Fin n → Fin n → K, Chain P → Chain Q → SameReplies G P Q → P = Q) ↔ Good G)

/-- already the yes/no question "is there a resistor network?" needs a good panel -/
def PanelDecides : Prop := ∀ (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n : Nat) (G : Fin n → Fin n → Prop), 3 ≤ n →
    ((∀ P Q : Fin n → Fin n → K, Chain P → Chain Q → SameReplies G P Q → (Represented P ↔ Represented Q)) ↔ Good G)

/-- there is a network exactly if positive weights balance every step with its return -/
def NetworkIsBalance : Prop := ∀ (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n : Nat) (P : Fin n → Fin n → K), 3 ≤ n → Chain P →
    (Represented P ↔ ∃ d : Fin n → K, (∀ i, 0 < d i) ∧ ∀ i j, d i * P i j = d j * P j i)

/-- n questions are enough: once around the circle -/
def CycleEnough : Prop := ∀ n : Nat, 3 ≤ n → Good fun a b : Fin n => b.val = (a.val + 1) % n

/-- fewer than n are never enough, however cleverly chosen: there is a walk on which every solver that is always right asks at least n -/
def NeedsN : Prop := ∀ (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n : Nat), 3 ≤ n → ∃ P : Fin n → Fin n → K, Chain P ∧ ∀ S : Solver n K,
    (∀ Q, Chain Q → ∀ l v, Run Q S l v → (v = true ↔ Represented Q)) → ∀ l v, Run P S l v → n ≤ l.length

end AxiomVoltage

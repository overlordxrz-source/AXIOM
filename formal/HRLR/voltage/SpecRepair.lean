import SpecErrors
/- VOLTAGE, a method that repairs. The method itself (it runs) and what it is claimed to do, fixed before any proof. It gets the panel l, the
   replies r 0, r 1, ... as received and the number t of replies that may be wrong. It tries every way to leave out at most t replies and
   solves, for each label i, the linear equations that the remaining replies put on row i of the walk. The first way that can be solved for all
   rows is its answer. The verdict "is there a network?" is one more linear system: weights that balance every step with its return.
   (The note grows these weights along a tree instead.) Nothing is claimed when more than t replies are wrong. -/
namespace AxiomVoltage
open Lean.Grind

section
variable {K : Type} [Field K] [DecidableEq K]

/-- a linear equation: the coefficients and the right side -/
abbrev Eqn (m : Nat) (K : Type) := Vector K m × K

/-- e with its first unknown removed by means of p -/
def clear {m : Nat} (p e : Eqn (m + 1) K) : Eqn m K :=
  let q := e.1[0] / p.1[0]
  (Vector.ofFn fun k : Fin m => e.1[k.succ] - q * p.1[k.succ], e.2 - q * p.2)

/-- elimination; `none` if there is no solution or an unknown stays free -/
def solve : (m : Nat) → List (Eqn m K) → Option (Vector K m)
  | 0, E => if E.all (fun e => decide (e.2 = 0)) then some (Vector.ofFn fun i => i.elim0) else none
  | m + 1, E =>
    match E.find? fun e => decide (e.1[0] ≠ 0) with
    | none => none
    | some p => (solve m (E.map (clear p))).map fun x =>
        let y := (p.2 - sum fun k : Fin m => p.1[k.succ] * x[k]) / p.1[0]
        Vector.ofFn (Fin.cases y fun k => x[k])

/-- every way to leave out at most t of the replies: the kept questions, each with its reply -/
def trials {n : Nat} : Nat → List (Fin n × Fin n) → (Nat → Fin n → K) → List (List ((Fin n × Fin n) × (Fin n → K)))
  | _, [], _ => [[]]
  | 0, x :: l, r => (trials 0 l fun k => r (k + 1)).map ((x, r 0) :: ·)
  | t + 1, x :: l, r => (trials (t + 1) l fun k => r (k + 1)).map ((x, r 0) :: ·) ++ trials t l fun k => r (k + 1)

/-- the equations for row i: it adds up to 1, never stays put, and averages every kept reply whose question does not touch i -/
def rowEqns {n : Nat} (i : Fin n) (s : List ((Fin n × Fin n) × (Fin n → K))) : List (Eqn n K) :=
  (Vector.ofFn fun _ => 1, 1) :: (Vector.ofFn fun k => if k = i then 1 else 0, 0) ::
    (s.filter fun x => decide (x.1.1 ≠ i ∧ x.1.2 ≠ i)).map fun x => (Vector.ofFn x.2, x.2 i)

/-- all rows, if every one of them can be solved -/
def rows {n : Nat} (s : List ((Fin n × Fin n) × (Fin n → K))) : Option (Fin n → Fin n → K) :=
  let R := Vector.ofFn fun i : Fin n => solve n (rowEqns i s)
  if ∀ i : Fin n, R[i].isSome then some fun i j => match R[i] with | some x => x[j] | none => 0 else none

/-- the method -/
def repair {n : Nat} (t : Nat) (l : List (Fin n × Fin n)) (r : Nat → Fin n → K) : Option (Fin n → Fin n → K) :=
  (trials t l r).findSome? rows

/-- weights d with sum 1 and d i * P i j = d j * P j i for all i, j -/
def balanceEqns {n : Nat} (P : Fin n → Fin n → K) : List (Eqn n K) :=
  (Vector.ofFn fun _ => 1, 1) :: (List.finRange n).flatMap fun i => (List.finRange n).map fun j =>
    (Vector.ofFn fun k => (if k = i then P i j else 0) - (if k = j then P j i else 0), 0)

/-- is there a network? -/
def verdict {n : Nat} (P : Fin n → Fin n → K) : Bool := (solve n (balanceEqns P)).isSome
end

/-- with at most t wrong replies the method returns the walk, on every panel that allows it at all -/
def RepairWorks : Prop := ∀ (K : Type) [Field K] [DecidableEq K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n t : Nat) (l : List (Fin n × Fin n)), 3 ≤ n → Proper l → Strong t l →
    ∀ (P : Fin n → Fin n → K) (r : Nat → Fin n → K), Chain P → misses P l r ≤ t → repair t l r = some P

/-- the verdict is right for every walk -/
def VerdictWorks : Prop := ∀ (K : Type) [Field K] [DecidableEq K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n : Nat) (P : Fin n → Fin n → K), 3 ≤ n → Chain P → (verdict P = true ↔ Represented P)

/-- and no panel is lost: wherever any method at all could repair, this one does -/
def RepairIsBest : Prop := ∀ (K : Type) [Field K] [DecidableEq K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
  (n t : Nat) (l : List (Fin n × Fin n)), 3 ≤ n → Proper l →
    ∀ f : (Nat → Fin n → K) → Option (Fin n → Fin n → K), (∀ P r, Chain P → misses P l r ≤ t → f r = some P) →
      ∀ P r, Chain P → misses P l r ≤ t → repair t l r = f r

/-- it makes at most (number of questions + 1)^t tries -/
def TriesAtMost : Prop := ∀ (K : Type) [Field K] (n t : Nat) (l : List (Fin n × Fin n)) (r : Nat → Fin n → K),
  (trials t l r).length ≤ (l.length + 1) ^ t

end AxiomVoltage

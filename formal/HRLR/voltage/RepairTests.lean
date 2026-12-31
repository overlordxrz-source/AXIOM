import Repair
/- The method at work, over the rationals, five states and ten questions. Checked while Lean builds the file; the numbers are not part of any theorem. -/
namespace AxiomVoltage.Example
open AxiomVoltage

def tab {n : Nat} (f : Fin n → Rat) : Vector Rat n := Vector.ofFn f
/-- the reply to "a before b?", from its own equations -/
def reply {n : Nat} (P : Fin n → Fin n → Rat) (a b : Fin n) : Vector Rat n := (solve n ((List.finRange n).map fun j =>
  if j = a then (tab fun k => if k = a then 1 else 0, 1) else if j = b then (tab fun k => if k = b then 1 else 0, 0)
  else (tab fun k => (if k = j then 1 else 0) - P j k, 0))).getD (tab fun _ => 0)
def from' {n : Nat} (g : Fin n → Fin n → Nat) (i j : Fin n) : Rat := let f := fun j => if i = j then 0 else (g i j : Rat); f j / sum f
/-- a walk without a network, and one with -/
def u : Fin 5 → Fin 5 → Rat := from' fun i j => i.val * 3 + j.val * j.val + 1
def v : Fin 5 → Fin 5 → Rat := from' fun i j => i.val * j.val + 1
def panel : List (Fin 5 × Fin 5) := [(0,1),(1,2),(2,3),(3,4),(4,0),(0,2),(1,3),(2,4),(3,0),(4,1)]
/-- the replies of P, with the places in `bad` spoiled; what the method makes of them: the right walk?, and the verdict -/
def play (t : Nat) (P : Fin 5 → Fin 5 → Rat) (bad : List Nat) : Option (Bool × Bool) :=
  let R := (panel.map fun x => reply P x.1 x.2).toArray
  (repair t panel fun k i => if k ∈ bad then (i.val : Rat) / 7 else (R.getD k (tab fun _ => 0))[i]).map fun Q => (decide (∀ i j, Q i j = P i j), verdict Q)

#guard play 1 u [] = some (true, false)
#guard play 1 v [] = some (true, true)
#guard (List.range 10).all fun k => play 1 u [k] = some (true, false) && play 1 v [k] = some (true, true)
/-- more wrong replies than promised: here the method finds nothing; nothing is claimed about that -/
def tooMany := play 1 u [0, 1]
#guard tooMany = none
/-- one wrong reply although none was allowed for: nothing found here either; nothing is claimed about that -/
def none' := play 0 u [3]
#guard none' = none
end AxiomVoltage.Example

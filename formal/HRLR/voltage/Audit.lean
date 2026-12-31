import Tests
import Repair
/- Lean itself compares each theorem with its fixed statement; then small walks and additions by the independent reviewer (REVIEW_VOLTAGE_LEAN.md), 31 December 2026.
   They were not among the statements fixed before the proofs. -/
set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
namespace AxiomVoltage
open Lean.Grind

/-! types: independent check of the seven theorems -/
example : OneReply := one_reply
example : PanelDetermines := panel_determines
example : PanelDecides := panel_decides
example : NetworkIsBalance := network_is_balance
example : CycleEnough := cycle_enough
example : NeedsN := needs_n
example : RepairIsCut := repair_is_cut
example : SettleIsCut := settle_is_cut
example : PriceAtLeast := price_at_least
example : PriceReached := price_reached
example : TooSmall := too_small
example : RepairWorks := repair_works
example : VerdictWorks := verdict_works
example : RepairIsBest := repair_is_best
example : TriesAtMost := tries_at_most
/-- some solver is always right, always finishes, and asks exactly n questions -/
example : ∀ (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K] (n : Nat), 3 ≤ n →
    ∃ S : Solver n K, ∀ Q, Chain Q → (∃ l v, Run Q S l v) ∧ ∀ l v, Run Q S l v → l.length = n ∧ (v = true ↔ Represented Q) := n_enough

/-! directed ring 0→1→2→0 over Rat -/
def ring (i j : Fin 3) : Rat := if j.val = (i.val + 1) % 3 then 1 else 0
theorem ring_chain : Chain ring := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_⟩
  have e : ∀ i : Fin 3, 0 < ring i ⟨(i.val+1)%3, by omega⟩ := by decide +kernel
  have s : ∀ i j : Fin 3, i = j ∨ j = ⟨(i.val+1)%3, by omega⟩ ∨ j = ⟨((i.val+1)%3+1)%3, by omega⟩ := by decide +kernel
  intro i j
  rcases s i j with h | h | h
  · subst h; exact .refl _
  · subst h; exact .step (e i) (.refl _)
  · subst h; exact .step (e i) (.step (e _) (.refl _))
theorem ring_not : ¬ Represented ring := fun R => by
  obtain ⟨d, pos, bal⟩ := (network_is_balance Rat 3 ring (by omega) ring_chain).mp R
  have h := bal 0 1; have p := pos 0
  rw [show ring 0 1 = 1 by decide +kernel, show ring 1 0 = 0 by decide +kernel] at h
  grind
/-- a reply of the ring: "0 before 1?" from 2 is 1 -/
example : Answer ring 0 1 (fun k => if k = 1 then 0 else 1) := ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

/-! an uneven walk with a network: conductances 1 (01), 2 (12), 3 (02) -/
def w (i j : Fin 3) : Rat := match i.val, j.val with
  | 0,1 => 1/4 | 0,2 => 3/4 | 1,0 => 1/3 | 1,2 => 2/3 | 2,0 => 3/5 | 2,1 => 2/5 | _,_ => 0
theorem w_chain : Chain w := chain_of_pos (by decide +kernel) (by decide +kernel) (by decide +kernel)
theorem w_rep : Represented w := of_balance w_chain (d := fun i => match i.val with | 0 => 4 | 1 => 3 | _ => 5) (by decide +kernel) (by decide +kernel)
example : Answer w 0 1 (fun k => if k = 0 then 1 else if k = 1 then 0 else 3/5) := ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

/-! two questions already show the ring has no network: n is a worst case, not every case -/
theorem ring_two {Q : Fin 3 → Fin 3 → Rat} (C : Chain Q)
    (S : SameReplies (fun a b => (a = 1 ∧ b = 2) ∨ (a = 2 ∧ b = 0)) ring Q) : ¬ Represented Q := fun R => by
  have a1 := (S 1 2 (by decide) (.inl ⟨rfl, rfl⟩) (fun k => if k = 2 then 0 else 1)).mp ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
  have a2 := (S 2 0 (by decide) (.inr ⟨rfl, rfl⟩) (fun k => if k = 0 then 0 else 1)).mp ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
  have m1 := a1.mean 0 (by decide +kernel) (by decide +kernel)
  have m2 := a2.mean 1 (by decide +kernel) (by decide +kernel)
  obtain ⟨d, pos, bal⟩ := (network_is_balance Rat 3 Q (by omega) C).mp R
  have r1 := C.row 1; have h1 := C.hold 1; have h0 := C.hold 0
  have h := bal 0 1; have p := pos 0
  simp [AxiomVoltage.sum, Fin.succ] at m1 m2 r1
  grind

/-! additions -/
section
variable {K : Type} [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K] {n : Nat}
theorem turn {P : Fin n → Fin n → K} (C : Chain P) {a b h} (H : Answer P a b h) : Answer P b a (fun k => 1 - h k) := by
  refine ⟨by have := H.zero; grind, by have := H.one; grind, fun j ja jb => ?_⟩
  rw [sum_congr (g := fun k => P j k - P j k * h k) fun k => by grind, sum_sub, C.row, ← H.mean j jb ja]
/-- asking a pair or its reverse is the same -/
theorem same_turn {G : Fin n → Fin n → Prop} {P Q : Fin n → Fin n → K} (C : Chain P) (D : Chain Q) (S : SameReplies G P Q) :
    SameReplies (fun a b => G b a) P Q := by
  intro a b ne g h
  have t : (fun k => 1 - (1 - h k)) = h := by funext k; grind
  exact ⟨fun H => t ▸ turn D ((S b a ne.symm g _).mp (turn C H)), fun H => t ▸ turn C ((S b a ne.symm g _).mpr (turn D H))⟩
/-- Represented in the words of the note: the replies are exactly the voltages of c -/
theorem voltages (hn : 3 ≤ n) {P : Fin n → Fin n → K} (C : Chain P) :
    Represented P ↔ ∃ c, Network c ∧ ∀ a b, a ≠ b → ∀ h : Fin n → K,
      Answer P a b h ↔ (h a = 1 ∧ h b = 0 ∧ ∀ j, j ≠ a → j ≠ b → (sum fun k => c j k * (h k - h j)) = 0) := by
  constructor
  · intro R
    obtain ⟨d, pos, bal⟩ := to_balance hn C R
    refine ⟨fun i j => d i * P i j, ⟨bal, fun i j => OrderedRing.mul_nonneg (by have := pos i; grind) (C.nonneg i j), fun i => by rw [C.hold]; grind,
      fun i j => (C.reach i j).mono fun a b h => OrderedRing.mul_pos (pos a) h⟩, fun a b _ h => ?_⟩
    have e : ∀ j, (sum fun k => d j * P j k * (h k - h j)) = d j * ((sum fun k => P j k * h k) - h j) := fun j => by
      rw [sum_congr (g := fun k => d j * (P j k * h k - h j * P j k)) fun k => by grind, sum_mul, sum_sub, sum_mul, C.row]; grind
    constructor
    · exact fun H => ⟨H.one, H.zero, fun j ja jb => by rw [e, ← H.mean j ja jb]; grind⟩
    · exact fun ⟨h1, h0, m⟩ => ⟨h1, h0, fun j ja jb => by have := m j ja jb; rw [e] at this; have := pos j; grind⟩
  · exact fun ⟨c, N, M⟩ => ⟨c, N, fun a b ne h H => ((M a b ne h).mp H).2.2⟩
/-- stronger than NeedsN: repeats and reversed repeats do not help; l' is any list naming every asked pair in one direction -/
theorem needs_distinct (hn : 3 ≤ n) (S : Solver n K) (right : ∀ Q : Fin n → Fin n → K, Chain Q → ∀ l v, Run Q S l v → (v = true ↔ Represented Q))
    (l v) (r : Run (even (K := K)) S l v) (l' : List (Fin n × Fin n)) (cover : ∀ a b, (a, b) ∈ l → (a, b) ∈ l' ∨ (b, a) ∈ l') : n ≤ l'.length :=
  Classical.byContradiction fun h => by
    obtain ⟨Q, CQ, same, nR⟩ := impostor (K := K) hn (few_fail hn (l := l') (by omega))
    have r' : Run Q S l v := run_same r fun a b ne m x H => by
      rcases cover a b m with m | m
      · exact (same a b ne m x).mp H
      · exact (same_turn (even_chain hn) CQ same a b ne m x).mp H
    exact nR ((right Q CQ l v r').mp ((right _ (even_chain hn) l v r).mpr (even_represented hn)))
/-- every solver finishes on every walk, so "right on every run" is a real demand -/
theorem finishes {P : Fin n → Fin n → K} (C : Chain P) : ∀ S : Solver n K, ∃ l v, Run P S l v
  | .say v => ⟨_, v, .say v⟩
  | .ask a b ne f => by obtain ⟨h, H⟩ := reply_exists C ne; obtain ⟨l, v, r⟩ := finishes C (f h); exact ⟨_, v, .ask H r⟩
end
/-- the wrong version "one question more" is really false, not only unproved -/
example : ¬ ∀ n : Nat, 3 ≤ n → ∃ P : Fin n → Fin n → Rat, Chain P ∧ ∀ S : Solver n Rat,
    (∀ Q, Chain Q → ∀ l v, Run Q S l v → (v = true ↔ Represented Q)) → ∀ l v, Run P S l v → n + 1 ≤ l.length := fun h => by
  obtain ⟨P, C, H⟩ := h 3 (by omega)
  obtain ⟨S, hS⟩ := n_enough Rat 3 (by omega)
  obtain ⟨l, v, r⟩ := (hS P C).1
  have := H S (fun Q D l v r => ((hS Q D).2 l v r).2) l v r
  have := ((hS P C).2 l v r).1; omega

end AxiomVoltage
#print axioms AxiomVoltage.one_reply
#print axioms AxiomVoltage.panel_determines
#print axioms AxiomVoltage.panel_decides
#print axioms AxiomVoltage.network_is_balance
#print axioms AxiomVoltage.cycle_enough
#print axioms AxiomVoltage.needs_n
#print axioms AxiomVoltage.n_enough
#print axioms AxiomVoltage.ring_not
#print axioms AxiomVoltage.ring_two
#print axioms AxiomVoltage.w_rep
#print axioms AxiomVoltage.same_turn
#print axioms AxiomVoltage.voltages
#print axioms AxiomVoltage.needs_distinct
#print axioms AxiomVoltage.finishes
#print axioms AxiomVoltage.repair_is_cut
#print axioms AxiomVoltage.settle_is_cut
#print axioms AxiomVoltage.price_at_least
#print axioms AxiomVoltage.price_reached
#print axioms AxiomVoltage.too_small
#print axioms AxiomVoltage.strong_zero
#print axioms AxiomVoltage.price
#print axioms AxiomVoltage.small_price
#print axioms AxiomVoltage.mP
#print axioms AxiomVoltage.mQ
#print axioms AxiomVoltage.distance
#print axioms AxiomVoltage.repair_works
#print axioms AxiomVoltage.verdict_works
#print axioms AxiomVoltage.repair_is_best
#print axioms AxiomVoltage.tries_at_most

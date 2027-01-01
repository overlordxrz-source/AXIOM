import FixedSpec
import PriceProof
/- Proofs of the statements in FixedSpec.lean. A lower limit for every way is worked out piece by piece (low), proved right for every rising price,
   and compared with ways written down or found by the same search. Std only. -/
namespace AxiomViews
namespace Fixed

/-- what is known so far: for each thing nothing, or its value -/
abbrev Known (n : Nat) := Fin n → Option Bool
def Fits {n} (c : Known n) (w : World n) : Bool := (List.finRange n).all fun i => c i == none || c i == some (w i)
def Known.set {n} (c : Known n) (i : Fin n) (b : Bool) : Known n := fun j => if j = i then some b else c j
theorem fits_iff {n} {c : Known n} {w} : Fits c w = true ↔ ∀ i, c i = none ∨ c i = some (w i) := by
  simp [Fits, List.all_eq_true]
theorem fits_set {n} {c : Known n} {i b w} (h : c i = none) : Fits (c.set i b) w = (Fits c w && (w i == b)) := by
  rw [Bool.eq_iff_iff, Bool.and_eq_true, fits_iff, fits_iff, beq_iff_eq]
  constructor
  · intro k
    have hi := k i
    simp only [Known.set, ite_true] at hi
    have hb : b = w i := by simpa using hi
    refine ⟨fun j => ?_, hb.symm⟩
    by_cases e : j = i
    · subst e; exact .inl h
    · have := k j; simpa [Known.set, e] using this
  · rintro ⟨k, hb⟩ j
    by_cases e : j = i
    · subst e; right; simp [Known.set, hb]
    · have := k j; simpa [Known.set, e] using this

/-- g added up over the worlds that fit -/
def over {n} (c : Known n) (g : World n → Nat) : Nat := total n fun w => if Fits c w then g w else 0
theorem over_le {n} {c : Known n} {g h : World n → Nat} (H : ∀ w, Fits c w = true → g w ≤ h w) : over c g ≤ over c h := by
  apply total_le; intro w
  cases e : Fits c w
  · simp
  · simpa using H w e
theorem over_split {n} {c : Known n} {i} (h : c i = none) (g : World n → Nat) : over c g = over (c.set i false) g + over (c.set i true) g := by
  unfold over; rw [← total_add]; congr 1; funext w; rw [fits_set h, fits_set h]
  cases Fits c w <;> cases w i <;> simp

theorem total_zero {n} {g : World n → Nat} (h : total n g = 0) (w : World n) : g w = 0 := by
  induction n with
  | zero => have : w = fun i => i.elim0 := by funext i; exact i.elim0
            rw [this]; exact h
  | succ n ih =>
    have h : total n (fun w => g (cons false w)) + total n (fun w => g (cons true w)) = 0 := h
    have a := ih (g := fun w => g (cons false w)) (by omega) (fun i => w i.succ); have b := ih (g := fun w => g (cons true w)) (by omega) (fun i => w i.succ)
    rw [← cons_eta w]; cases w 0
    · exact a
    · exact b

/-- f has one answer on the worlds that fit -/
def Settled {n} (f : World n → Bool) (c : Known n) : Bool := over c (fun w => if f w then 1 else 0) == 0 || over c (fun w => if f w then 0 else 1) == 0
theorem settled_of {n} {f : World n → Bool} {c : Known n} (b : Bool) (h : ∀ w, Fits c w = true → f w = b) : Settled f c = true := by
  have z : ∀ g : World n → Nat, (∀ w, Fits c w = true → g w = 0) → over c g = 0 := by
    intro g hg
    have := over_le (c := c) (g := g) (h := fun _ => 0) (fun w k => by simp [hg w k])
    have e : over c (fun _ => 0) = 0 := by unfold over; simp [total_const]
    omega
  cases b
  · have := z (fun w => if f w then 1 else 0) (fun w k => by simp [h w k]); simp [Settled, this]
  · have := z (fun w => if f w then 0 else 1) (fun w k => by simp [h w k]); simp [Settled, this]

/-- a lower limit for what the fitting worlds cost when d questions have been asked; m more things may be looked at -/
def low {n} (rho : Nat → Nat) (f : World n → Bool) : Nat → Known n → Nat → Nat
  | 0, c, d => if Settled f c then over c fun _ => rho d else 0
  | m + 1, c, d => if Settled f c then over c fun _ => rho d else
      (((List.finRange n).filter fun i => c i == none).map fun i => low rho f m (c.set i false) (d + 1) + low rho f m (c.set i true) (d + 1)).foldr min (10 ^ 9)
theorem foldr_min_le {l : List Nat} {a x : Nat} (h : x ∈ l) : l.foldr min a ≤ x := by
  induction l with
  | nil => cases h
  | cons y l ih =>
    simp only [List.foldr]
    cases h with
    | head => exact Nat.min_le_left _ _
    | tail _ h => exact Nat.le_trans (Nat.min_le_right _ _) (ih h)

theorem low_le {n} {rho : Nat → Nat} (hr : Rising rho) (f : World n → Bool) : ∀ (t : Tree n) (m : Nat) (c : Known n) (d e : Nat), d ≤ e →
    (∀ w, Fits c w = true → t.result w = f w) → low rho f m c d ≤ over c fun w => rho (e + t.asked w) := by
  have flat : ∀ (t : Tree n) (c : Known n) (d e : Nat), d ≤ e → (over c fun _ => rho d) ≤ over c fun w => rho (e + t.asked w) :=
    fun t c d e h => over_le fun w _ => rising_le hr (by omega)
  intro t
  induction t with
  | say b =>
    intro m c d e h k
    have s : Settled f c = true := settled_of b fun w hw => (k w hw).symm
    cases m <;> simp only [low, s, ite_true] <;> exact flat _ c d e h
  | ask i no yes ihn ihy =>
    intro m c d e h k
    by_cases s : Settled f c = true
    · cases m <;> simp only [low, s, ite_true] <;> exact flat _ c d e h
    cases hi : c i with
    | some b =>
      have hw : ∀ w, Fits c w = true → w i = b := fun w q => by
        have := fits_iff.1 q i; rw [hi] at this; exact this.elim (fun z => by cases z) fun z => (Option.some.inj z).symm
      cases b with
      | false =>
        refine Nat.le_trans (ihn m c d (e + 1) (by omega) fun w q => ?_) (over_le fun w q => ?_)
        · have := k w q; simpa [Tree.result, hw w q] using this
        · simp only [Tree.asked, hw w q]; exact rising_le hr (by simp; omega)
      | true =>
        refine Nat.le_trans (ihy m c d (e + 1) (by omega) fun w q => ?_) (over_le fun w q => ?_)
        · have := k w q; simpa [Tree.result, hw w q] using this
        · simp only [Tree.asked, hw w q]; exact rising_le hr (by simp; omega)
    | none =>
      cases m with
      | zero => simp [low, s]
      | succ m =>
        simp only [low, s]
        refine Nat.le_trans (foldr_min_le (List.mem_map.2 ⟨i, by simp [hi], rfl⟩)) ?_
        rw [over_split hi]
        have hw : ∀ b w, Fits (c.set i b) w = true → Fits c w = true ∧ w i = b := fun b w q => by
          rw [fits_set hi, Bool.and_eq_true, beq_iff_eq] at q; exact q
        refine Nat.add_le_add ?_ ?_
        · refine Nat.le_trans (ihn m _ (d + 1) (e + 1) (by omega) fun w q => ?_) (over_le fun w q => ?_)
          · have := k w (hw _ w q).1; simpa [Tree.result, (hw _ w q).2] using this
          · simp only [Tree.asked, (hw _ w q).2]; exact rising_le hr (by simp; omega)
        · refine Nat.le_trans (ihy m _ (d + 1) (e + 1) (by omega) fun w q => ?_) (over_le fun w q => ?_)
          · have := k w (hw _ w q).1; simpa [Tree.result, (hw _ w q).2] using this
          · simp only [Tree.asked, (hw _ w q).2]; exact rising_le hr (by simp; omega)

def nothing {n} : Known n := fun _ => none
theorem over_nothing {n} (g : World n → Nat) : over nothing g = total n g := by
  unfold over; congr 1; funext w; rw [show Fits nothing w = true from fits_iff.2 fun _ => .inl rfl]; rfl
theorem low_total {n} {rho : Nat → Nat} (hr : Rising rho) {f : World n → Bool} (t : Tree n) (h : ∀ w, t.result w = f w) (m : Nat) :
    low rho f m nothing 0 ≤ total n fun w => rho (t.asked w) := by
  have := low_le hr f t m nothing 0 0 (Nat.le_refl _) fun w _ => h w
  rw [over_nothing] at this; simpa using this

/-! four things -/
def four (a b c d : Bool) : World 4 := cons a (cons b (cons c (cons d fun i => i.elim0)))
/-- every check on worlds is a check on their list -/
theorem all_worlds {n} {p : World n → Bool} (h : total n (fun w => if p w then 0 else 1) = 0) (w : World n) : p w = true := by
  have := total_zero h w; cases e : p w <;> simp [e] at this ⊢

/-- true in the worlds 2, 3, 5 and 8 (thing 0 counts 1, thing 1 counts 2, thing 2 counts 4, thing 3 counts 8) -/
def odd4 (w : World 4) : Bool := [2, 3, 5, 8].contains ((w 0).toNat + 2 * (w 1).toNat + 4 * (w 2).toNat + 8 * (w 3).toNat)
def squares (d : Nat) : Nat := d * d
/-- each of the first three questions costs 3, every later one 1 -/
def early (d : Nat) : Nat := if d ≤ 3 then 3 * d else 6 + d
def forSquares : Tree 4 := .ask 1 (.ask 0 (.ask 2 (.ask 3 (.say false) (.say true)) (.say false)) (.ask 2 (.say false) (.ask 3 (.say true) (.say false)))) (.ask 2 (.ask 3 (.say true) (.say false)) (.say false))
def forEarly : Tree 4 := .ask 0 (.ask 2 (.ask 1 (.ask 3 (.say false) (.say true)) (.ask 3 (.say true) (.say false))) (.say false)) (.ask 3 (.ask 1 (.ask 2 (.say false) (.say true)) (.ask 2 (.say true) (.say false))) (.say false))
theorem squares_strict : Strict squares := fun d => by simp only [squares, Nat.add_mul, Nat.mul_add]; omega
theorem early_strict : Strict early := fun d => by unfold early; split <;> split <;> omega

theorem _root_.AxiomViews.price_matters_at_four : PriceMattersAtFour := by
  refine ⟨odd4, squares, early, squares_strict, early_strict, ?_⟩
  rintro ⟨t, ⟨ht, a⟩, ⟨_, b⟩⟩
  have a := a forSquares (fun w => by simpa using all_worlds (p := fun w => forSquares.result w == odd4 w) (by decide +kernel) w)
  have b := b forEarly (fun w => by simpa using all_worlds (p := fun w => forEarly.result w == odd4 w) (by decide +kernel) w)
  have ca : total 4 (fun w => squares (forSquares.asked w)) = 152 := by decide +kernel
  have cb : total 4 (fun w => early (forEarly.asked w)) = 128 := by decide +kernel
  have r : Rising fun d => squares d + early d := fun d => by have := squares_strict d; have := early_strict d; simp only; omega
  have l := low_total r t ht 4
  have cl : low (fun d => squares d + early d) odd4 4 nothing 0 = 288 := by decide +kernel
  rw [cl, total_add] at l; omega

/-! three things or fewer -/
/-- worlds still undecided after k questions, as a price -/
def late (k d : Nat) : Nat := if k < d then 1 else 0
theorem late_rising (k) : Rising (late k) := fun d => by unfold late; split <;> split <;> omega

/-- a cheapest way on average, by plain search -/
def find {n} (f : World n → Bool) : Nat → Known n → Nat × Tree n
  | 0, c => (0, .say (over c (fun w => if f w then 1 else 0) != 0))
  | m + 1, c => if Settled f c then (0, .say (over c (fun w => if f w then 1 else 0) != 0)) else
      (((List.finRange n).filter fun i => c i == none).map fun i => let a := find f m (c.set i false); let b := find f m (c.set i true); (a.1 + b.1 + over c (fun _ => 1), Tree.ask i a.2 b.2)).foldr
        (fun x y => if x.1 ≤ y.1 then x else y) (10 ^ 9, .say false)
/-- the way found answers f, never asks more than three questions, and leaves the fewest worlds undecided after 0, 1 and 2 questions at once -/
def good {n} (f : World n → Bool) : Bool :=
  let t := (find f n nothing).2
  (total n (fun w => if t.result w == f w && decide (t.asked w ≤ 3) then 0 else 1) == 0) && (List.range 3).all fun k => total n (fun w => late k (t.asked w)) ≤ low (late k) f n nothing 0

theorem best_of_good {n} {f : World n → Bool} (h : good f = true) : ∃ t : Tree n, ∀ phi, Rising phi → BestWay phi f t := by
  refine ⟨(find f n nothing).2, fun phi hp => ?_⟩
  unfold good at h
  obtain ⟨h1, h2⟩ := Bool.and_eq_true_iff.1 h
  have h1 := eq_of_beq h1
  simp only [List.all_eq_true, List.mem_range, decide_eq_true_eq] at h2
  generalize (find f n nothing).2 = t at h1 h2
  have h1 := fun w => all_worlds (p := fun w => t.result w == f w && decide (t.asked w ≤ 3)) h1 w
  simp only [Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq] at h1
  refine ⟨fun w => (h1 w).1, fun u hu => ?_⟩
  have e0 := Nat.le_trans (h2 0 (by omega)) (low_total (late_rising 0) u hu n)
  have e1 := Nat.le_trans (h2 1 (by omega)) (low_total (late_rising 1) u hu n)
  have e2 := Nat.le_trans (h2 2 (by omega)) (low_total (late_rising 2) u hu n)
  have p0 : phi 0 ≤ phi 1 := hp 0; have p1 : phi 1 ≤ phi 2 := hp 1; have p2 : phi 2 ≤ phi 3 := hp 2
  let s : Nat → Nat := fun d => phi 0 + ((phi 1 - phi 0) * late 0 d + ((phi 2 - phi 1) * late 1 d + (phi 3 - phi 2) * late 2 d))
  have up : ∀ w, phi (t.asked w) ≤ s (t.asked w) := fun w => by
    have q := (h1 w).2; generalize t.asked w = d at q
    have : d = 0 ∨ d = 1 ∨ d = 2 ∨ d = 3 := by omega
    rcases this with r | r | r | r <;> subst r <;> simp [s, late] <;> omega
  have dn : ∀ w, s (u.asked w) ≤ phi (u.asked w) := fun w => by
    generalize u.asked w = d
    by_cases q : d ≤ 3
    · have : d = 0 ∨ d = 1 ∨ d = 2 ∨ d = 3 := by omega
      rcases this with r | r | r | r <;> subst r <;> simp [s, late] <;> omega
    · have a := rising_le hp (a := 3) (b := d) (by omega)
      have x0 : late 0 d = 1 := by unfold late; split <;> omega
      have x1 : late 1 d = 1 := by unfold late; split <;> omega
      have x2 : late 2 d = 1 := by unfold late; split <;> omega
      simp only [s, x0, x1, x2]; omega
  have sum : ∀ v : Tree n, total n (fun w => s (v.asked w)) = phi 0 * 2 ^ n + ((phi 1 - phi 0) * total n (fun w => late 0 (v.asked w)) +
      ((phi 2 - phi 1) * total n (fun w => late 1 (v.asked w)) + (phi 3 - phi 2) * total n (fun w => late 2 (v.asked w)))) := fun v => by
    have mul : ∀ (k : Nat) (g : World n → Nat), total n (fun w => k * g w) = k * total n g := fun k g => by
      induction k with
      | zero => simp [total_const]
      | succ k ih => simp only [Nat.add_mul, Nat.one_mul]; rw [total_add, ih]
    simp only [s]; rw [total_add, total_add, total_add, total_const, mul, mul, mul]
  refine Nat.le_trans (total_le up) (Nat.le_trans ?_ (total_le dn))
  rw [sum, sum]
  exact Nat.add_le_add_left (Nat.add_le_add (Nat.mul_le_mul_left _ e0) (Nat.add_le_add (Nat.mul_le_mul_left _ e1) (Nat.mul_le_mul_left _ e2))) _

/-- a question on three things from its eight answers -/
def from8 (a : Fin 256) (w : World 3) : Bool := a.val.testBit ((w 0).toNat + 2 * (w 1).toNat + 4 * (w 2).toNat)
def from4 (a : Fin 16) (w : World 2) : Bool := a.val.testBit ((w 0).toNat + 2 * (w 1).toNat)
def from2 (a : Fin 4) (w : World 1) : Bool := a.val.testBit (w 0).toNat
def from1 (a : Fin 2) (_ : World 0) : Bool := a.val.testBit 0
theorem every8 : ∀ a b c d e f g h : Bool, ∃ k : Fin 256, [0, 1, 2, 3, 4, 5, 6, 7].map (Nat.testBit k.val) = [a, b, c, d, e, f, g, h] := by
  intro a b c d e f g h
  refine ⟨⟨a.toNat + 2 * b.toNat + 4 * c.toNat + 8 * d.toNat + 16 * e.toNat + 32 * f.toNat + 64 * g.toNat + 128 * h.toNat, ?_⟩, ?_⟩
  · have := a.toNat_le; have := b.toNat_le; have := c.toNat_le; have := d.toNat_le; have := e.toNat_le; have := f.toNat_le; have := g.toNat_le; have := h.toNat_le; omega
  · revert a b c d e f g h; decide +kernel
def pt3 (a b c : Bool) : World 3 := cons a (cons b (cons c fun i => i.elim0))
def pt2 (a b : Bool) : World 2 := cons a (cons b fun i => i.elim0)
def pt1 (a : Bool) : World 1 := cons a fun i => i.elim0
theorem eta0 (w : World 0) : w = fun i => i.elim0 := funext fun i => i.elim0
theorem eta1 (w : World 1) : w = pt1 (w 0) := by rw [pt1, ← eta0 fun i => w i.succ, cons_eta]
theorem eta2 (w : World 2) : w = pt2 (w 0) (w 1) := by have := eta1 fun i => w i.succ; rw [pt2]; rw [pt1] at this; exact (cons_eta w).symm.trans (congrArg (cons (w 0)) this)
theorem eta3 (w : World 3) : w = pt3 (w 0) (w 1) (w 2) := by have := eta2 fun i => w i.succ; rw [pt3]; rw [pt2] at this; exact (cons_eta w).symm.trans (congrArg (cons (w 0)) this)

theorem is8 (f : World 3 → Bool) : ∃ a, f = from8 a := by
  obtain ⟨k, hk⟩ := every8 (f (pt3 false false false)) (f (pt3 true false false)) (f (pt3 false true false)) (f (pt3 true true false)) (f (pt3 false false true)) (f (pt3 true false true)) (f (pt3 false true true)) (f (pt3 true true true))
  simp only [List.map_cons, List.map_nil, List.cons.injEq, and_true] at hk
  obtain ⟨a, b, c, d, e, g, h, i⟩ := hk
  refine ⟨k, funext fun w => ?_⟩; rw [eta3 w]; unfold from8
  cases w 0 <;> cases w 1 <;> cases w 2
  · exact a.symm
  · exact e.symm
  · exact c.symm
  · exact h.symm
  · exact b.symm
  · exact g.symm
  · exact d.symm
  · exact i.symm
theorem is4 (f : World 2 → Bool) : ∃ a, f = from4 a := by
  have : ∀ a b c d : Bool, ∃ k : Fin 16, k.val.testBit 0 = a ∧ k.val.testBit 1 = b ∧ k.val.testBit 2 = c ∧ k.val.testBit 3 = d := by decide +kernel
  obtain ⟨k, a, b, c, d⟩ := this (f (pt2 false false)) (f (pt2 true false)) (f (pt2 false true)) (f (pt2 true true))
  refine ⟨k, funext fun w => ?_⟩; rw [eta2 w]; unfold from4
  cases w 0 <;> cases w 1
  · exact a.symm
  · exact c.symm
  · exact b.symm
  · exact d.symm
theorem is2 (f : World 1 → Bool) : ∃ a, f = from2 a := by
  have : ∀ a b : Bool, ∃ k : Fin 4, k.val.testBit 0 = a ∧ k.val.testBit 1 = b := by decide +kernel
  obtain ⟨k, a, b⟩ := this (f (pt1 false)) (f (pt1 true))
  refine ⟨k, funext fun w => ?_⟩; rw [eta1 w]; unfold from2
  cases w 0
  · exact a.symm
  · exact b.symm
theorem is1 (f : World 0 → Bool) : ∃ a, f = from1 a := by
  have : ∀ a : Bool, ∃ k : Fin 2, k.val.testBit 0 = a := by decide +kernel
  obtain ⟨k, a⟩ := this (f fun i => i.elim0)
  exact ⟨k, funext fun w => by rw [eta0 w]; exact a.symm⟩

theorem _root_.AxiomViews.one_way_up_to_three : OneWayUpToThree := by
  have g3 : ∀ a, good (from8 a) = true := by decide +kernel
  have g2 : ∀ a, good (from4 a) = true := by decide +kernel
  have g1 : ∀ a, good (from2 a) = true := by decide +kernel
  have g0 : ∀ a, good (from1 a) = true := by decide +kernel
  intro n hn f
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 := by omega
  rcases this with r | r | r | r <;> subst r
  · obtain ⟨a, rfl⟩ := is1 f; exact best_of_good (g0 a)
  · obtain ⟨a, rfl⟩ := is2 f; exact best_of_good (g1 a)
  · obtain ⟨a, rfl⟩ := is4 f; exact best_of_good (g2 a)
  · obtain ⟨a, rfl⟩ := is8 f; exact best_of_good (g3 a)

end Fixed
end AxiomViews

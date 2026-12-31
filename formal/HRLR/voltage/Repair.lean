import SpecRepair
import Errors
namespace AxiomVoltage
open Lean.Grind
set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
set_option linter.unusedSimpArgs false

/-! ## Elimination -/
section
variable {K : Type} [Field K] [DecidableEq K]

/-- x solves e -/
def Fits {m : Nat} (x : Vector K m) (e : Eqn m K) : Prop := (sum fun k : Fin m => e.1[k] * x[k]) = e.2

theorem sum_lin {m : Nat} (q : K) (f g : Fin m → K) : (sum fun k => f k - q * g k) = sum f - q * sum g := by
  induction m with
  | zero => simp only [sum]; grind
  | succ m ih => have := ih (fun k => f k.succ) (fun k => g k.succ); simp only [sum, this]; grind

theorem sum_cg {m : Nat} {f g : Fin m → K} (h : ∀ i, f i = g i) : sum f = sum g := by rw [funext h]

/-- put a number before a list of numbers -/
def front1 {m : Nat} (y : K) (x : Vector K m) : Vector K (m + 1) := Vector.ofFn (Fin.cases y fun k => x[k])

theorem front1_zero {m : Nat} (y : K) (x : Vector K m) : (front1 y x)[(0 : Fin (m + 1))] = y := by simp [front1]
theorem front1_succ {m : Nat} (y : K) (x : Vector K m) (k : Fin m) : (front1 y x)[k.succ] = x[k] := by
  have : (front1 y x)[k.succ] = (Fin.cases y (fun k => x[k]) k.succ : K) := by simp only [front1, Fin.getElem_fin, Vector.getElem_ofFn, Fin.eta]
  rw [this]; rfl

theorem vec_ext {m : Nat} {x y : Vector K m} (h : ∀ k : Fin m, x[k] = y[k]) : x = y := Vector.ext fun i hi => h ⟨i, hi⟩

theorem fits_front {m : Nat} (y : K) (x : Vector K m) (e : Eqn (m + 1) K) :
    Fits (front1 y x) e ↔ e.1[(0 : Fin (m + 1))] * y + (sum fun k : Fin m => e.1[k.succ] * x[k]) = e.2 := by
  simp only [Fits, sum, front1_zero, front1_succ]

theorem fits_clear {m : Nat} (p e : Eqn (m + 1) K) (x : Vector K m) :
    Fits x (clear p e) ↔ (sum fun k : Fin m => e.1[k.succ] * x[k]) - e.1[(0 : Fin (m + 1))] / p.1[(0 : Fin (m + 1))] * (sum fun k : Fin m => p.1[k.succ] * x[k])
      = e.2 - e.1[(0 : Fin (m + 1))] / p.1[(0 : Fin (m + 1))] * p.2 := by
  have : (sum fun k : Fin m => (clear p e).1[k] * x[k]) = (sum fun k : Fin m => e.1[k.succ] * x[k]) - e.1[(0 : Fin (m + 1))] / p.1[(0 : Fin (m + 1))] * (sum fun k : Fin m => p.1[k.succ] * x[k]) := by
    rw [← sum_lin]; refine sum_cg fun k => ?_
    simp only [clear, Fin.getElem_fin, Vector.getElem_ofFn, Fin.eta]; grind
  unfold Fits; rw [this]; rfl

/-- with p kept, clearing changes nothing -/
theorem clear_iff {m : Nat} {p e : Eqn (m + 1) K} {x : Vector K m} {y : K} (hp : p.1[(0 : Fin (m + 1))] ≠ 0) (h : Fits (front1 y x) p) :
    Fits x (clear p e) ↔ Fits (front1 y x) e := by
  rw [fits_clear, fits_front]; rw [fits_front] at h
  generalize (sum fun k : Fin m => e.1[k.succ] * x[k]) = a at *; generalize (sum fun k : Fin m => p.1[k.succ] * x[k]) = b at *
  generalize e.1[(0 : Fin (m + 1))] = c at *; generalize p.1[(0 : Fin (m + 1))] = d at *; constructor <;> intro h' <;> grind

theorem split_front {m : Nat} (x : Vector K (m + 1)) : x = front1 x[(0 : Fin (m + 1))] (Vector.ofFn fun k : Fin m => x[k.succ]) :=
  vec_ext fun k => Fin.cases (front1_zero _ _).symm (fun k => by rw [front1_succ]; simp) k

theorem back {m : Nat} (p : Eqn (m + 1) K) (x : Vector K m) (hp : p.1[(0 : Fin (m + 1))] ≠ 0) :
    Fits (front1 ((p.2 - sum fun k : Fin m => p.1[k.succ] * x[k]) / p.1[(0 : Fin (m + 1))]) x) p := by rw [fits_front]; grind

theorem solve_sound : ∀ {m : Nat} {E : List (Eqn m K)} {x : Vector K m}, solve m E = some x → ∀ e ∈ E, Fits x e
  | 0, E, x, h, e, he => by
      simp only [solve] at h; split at h
      · rename_i h0; have : e.2 = 0 := _root_.of_decide_eq_true (List.all_eq_true.mp h0 e he); simp only [Fits, sum, this]
      · cases h
  | m + 1, E, x, h, e, he => by
      simp only [solve] at h; split at h
      · cases h
      · rename_i p hp
        obtain ⟨x', h1, h2⟩ := Option.map_eq_some_iff.mp h
        have p0 : p.1[(0 : Fin (m + 1))] ≠ 0 := by have := List.find?_some hp; exact _root_.of_decide_eq_true this
        have : x = front1 _ x' := h2.symm
        rw [this]; exact (clear_iff p0 (back p x' p0)).mp (solve_sound h1 _ (List.mem_map_of_mem he))

theorem solve_complete : ∀ {m : Nat} {E : List (Eqn m K)} {x : Vector K m}, (∀ e ∈ E, Fits x e) → (∀ y, (∀ e ∈ E, Fits y e) → y = x) → solve m E = some x
  | 0, E, x, h, u => by
      have : (E.all fun e => decide (e.2 = 0)) = true := List.all_eq_true.mpr fun e he => decide_eq_true (by have := h e he; simp only [Fits, sum] at this; exact this.symm)
      simp only [solve, this, ite_true]; congr 1; exact vec_ext fun k => k.elim0
  | m + 1, E, x, h, u => by
      simp only [solve]; split
      · rename_i hn
        have h0 : ∀ e ∈ E, e.1[(0 : Fin (m + 1))] = 0 := fun e he => Classical.byContradiction fun c => by
          have := List.find?_eq_none.mp hn e he; exact this (decide_eq_true c)
        have := u (front1 (x[(0 : Fin (m + 1))] + 1) (Vector.ofFn fun k : Fin m => x[k.succ])) fun e he => by
          have h1 := h e he; rw [split_front x, fits_front, h0 e he] at h1; rw [fits_front, h0 e he]; grind
        have h2 := congrArg (fun v : Vector K (m + 1) => v[(0 : Fin (m + 1))]) this
        simp only [front1_zero] at h2; exfalso; grind
      · rename_i p hp
        have p0 : p.1[(0 : Fin (m + 1))] ≠ 0 := by have := List.find?_some hp; exact _root_.of_decide_eq_true this
        have pm := List.mem_of_find?_eq_some hp
        have e1 := split_front x
        have fp := h p pm; rw [e1] at fp
        have s := solve_complete (E := E.map (clear p)) (x := Vector.ofFn fun k : Fin m => x[k.succ])
          (fun e' he' => by obtain ⟨e, he, rfl⟩ := List.mem_map.mp he'; exact (clear_iff p0 fp).mpr (e1 ▸ h e he))
          fun y hy => by
            have b := back p y p0
            have := u _ fun e he => (clear_iff p0 b).mp (hy _ (List.mem_map_of_mem he))
            exact vec_ext fun k => by
              have h2 := congrArg (fun v : Vector K (m + 1) => v[k.succ]) this
              simp only [front1_succ] at h2; rw [h2]; simp
        rw [s]; simp only [Option.map_some]; congr 1
        have b := back p (Vector.ofFn fun k : Fin m => x[k.succ]) p0
        exact u _ fun e he => (clear_iff p0 b).mp ((clear_iff p0 fp).mpr (e1 ▸ h e he))
end

/-! ## The row equations have one solution -/
section
variable {K : Type} [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
variable {n : Nat} {P : Fin n → Fin n → K}

/-- row i of the walk is the only list of numbers with sum 1 and 0 at i that averages the replies of a panel connected without i -/
theorem row_fixed (C : Chain P) {q : Fin n → K} (qs : sum q = 1) {G : Fin n → Fin n → Prop} (i o : Fin n) (qi : q i = 0) (hoi : o ≠ i)
    (S : ∀ a b, a ≠ i → b ≠ i → G a b → ∃ h, Answer P a b h ∧ h i = sum fun k => q k * h k)
    (J : ∀ b, b ≠ i → Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) o b) : ∀ k, P i k = q k := by
  have hd : (sum fun k => P i k - q k) = 0 := by rw [sum_sub, C.row, qs]; grind
  obtain ⟨y, hy⟩ : ∃ y : Fin n → K, ∀ k, P i k - q k = sum fun j => y j * lap P j k := by
    rcases apart (lap P) (fun k => P i k - q k) with h | ⟨v, hv, hv0⟩
    · exact h
    · have := flat C o v fun j _ => by have := hv j; rw [lap_dot] at this; grind
      rw [sum_const this, hd] at hv0; grind
  obtain ⟨c, hc⟩ : ∃ c : Fin n → K, ∀ k, lap P o k = sum fun j => c j * (if j = o then 0 else lap P j k) := by
    rcases apart (fun j k => if j = o then 0 else lap P j k) (lap P o) with h | ⟨v, hv, hv0⟩
    · exact h
    · have := flat C o v fun j hj => by have := hv j; simp only [hj, ite_false] at this; rw [lap_dot] at this; grind
      rw [lap_dot, sum_const this, C.row] at hv0; grind
  let z : Fin n → K := fun j => if j = o then 0 else y j + y o * c j
  have hz : ∀ k, P i k - q k = sum fun j => z j * lap P j k := by
    intro k
    have e : ∀ j, z j * lap P j k = (y j * lap P j k - one_at o j * (y j * lap P j k)) + y o * (c j * (if j = o then 0 else lap P j k)) := by
      intro j; simp only [z, one_at]; by_cases jo : j = o <;> simp only [jo, ite_true, ite_false] <;> grind
    rw [sum_congr e, sum_add, sum_sub, sum_mul, ← hc k, ← hy k, sum_one_at o fun j => y j * lap P j k]; grind
  have edge : ∀ a b, a ≠ b → a ≠ i → b ≠ i → G a b → (z a = 0 ↔ z b = 0) := by
    intro a b ne ai bi g
    obtain ⟨h, H, H'⟩ := S a b ai bi g
    have e0 : (sum fun k => (P i k - q k) * h k) = 0 := by
      rw [sum_congr (g := fun k => P i k * h k - q k * h k) fun k => by grind, sum_sub, ← H.mean i (Ne.symm ai) (Ne.symm bi), ← H']; grind
    rw [sum_congr (g := fun k => (sum fun j => z j * lap P j k) * h k) fun k => by rw [hz k], past] at e0
    obtain ⟨na, nb⟩ := ends_ne C H
    have e1 : ∀ j, (z j * sum fun k => lap P j k * h k) = one_at a j * (z j * sum fun k => lap P j k * h k) + one_at b j * (z j * sum fun k => lap P j k * h k) := by
      intro j; simp only [one_at]
      by_cases ja : j = a
      · have jb : j ≠ b := fun e => ne (ja.symm.trans e)
        simp only [ja, ne, ite_true, ite_false]; grind
      · by_cases jb : j = b
        · simp only [jb, Ne.symm ne, ite_true, ite_false]; grind
        · have := H.mean j ja jb
          rw [lap_dot, ← this]; simp only [ja, jb, ite_false]; grind
    rw [sum_congr e1, sum_add, sum_one_at a fun j => z j * sum fun k => lap P j k * h k, sum_one_at b fun j => z j * sum fun k => lap P j k * h k] at e0
    revert e0 na nb
    generalize (sum fun k => lap P a k * h k) = x; generalize (sum fun k => lap P b k * h k) = w
    intro e0 na nb; constructor <;> intro hh <;> rw [hh] at e0 <;> grind
  have spread : ∀ {a b}, Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a b → z a = 0 → z b = 0 := by
    intro a b w
    induction w with
    | refl a => exact id
    | @step a b c hab _ ih =>
      intro h; refine ih ?_
      by_cases e : a = b
      · exact e ▸ h
      · rcases hab.2.2 with g | g
        · exact (edge a b e hab.1 hab.2.1 g).mp h
        · exact (edge b a (Ne.symm e) hab.2.1 hab.1 g).mpr h
  have off : ∀ j, j ≠ i → z j = 0 := fun j hj => spread (J j hj) (by simp only [z, ite_true])
  have one : ∀ k, P i k - q k = z i * lap P i k := fun k => by
    rw [hz k]; exact sum_only i _ fun j hj => by rw [off j hj]; grind
  have zi : z i = 0 := by
    have := one i; rw [C.hold, qi] at this; simp only [lap, one_at, ite_true, C.hold] at this; grind
  intro k; have := one k; rw [zi] at this; grind


/-- the kept questions whose replies are right still cross every cut often enough -/
theorem trial_keeps (P : Fin n → Fin n → K) : ∀ (t : Nat) (l : List (Fin n × Fin n)) (r : Nat → Fin n → K), ∀ s ∈ trials t l r, ∃ l' : List (Fin n × Fin n),
    (∀ x ∈ l', x ∈ l ∧ ∃ h, (x, h) ∈ s ∧ Answer P x.1 x.2 h) ∧ ∀ i A, crossing i A l ≤ crossing i A l' + (t + misses P l r)
  | t, [], r, s, m => ⟨[], (fun x m => by cases m), (fun i A => Nat.zero_le _)⟩
  | t, x :: l, r, s, m => by
      have kept : ∀ t s', s' ∈ trials t l (fun k => r (k + 1)) → s = (x, r 0) :: s' → ∃ l' : List (Fin n × Fin n),
          (∀ x' ∈ l', x' ∈ x :: l ∧ ∃ h, (x', h) ∈ s ∧ Answer P x'.1 x'.2 h) ∧ ∀ i A, crossing i A (x :: l) ≤ crossing i A l' + (t + misses P (x :: l) r) := by
        intro t s' m' e; subst e
        obtain ⟨l', h1, h2⟩ := trial_keeps P t l _ s' m'
        have up : ∀ x' ∈ l', x' ∈ x :: l ∧ ∃ h, (x', h) ∈ (x, r 0) :: s' ∧ Answer P x'.1 x'.2 h := fun y m => by
          obtain ⟨h3, h, h4, h5⟩ := h1 y m; exact ⟨List.mem_cons_of_mem _ h3, h, List.mem_cons_of_mem _ h4, h5⟩
        by_cases hP : Answer P x.1 x.2 (r 0)
        · refine ⟨x :: l', fun y m => ?_, fun i A => ?_⟩
          · rcases List.mem_cons.mp m with e | m
            · subst e; exact ⟨List.mem_cons_self, r 0, List.mem_cons_self, hP⟩
            · exact up y m
          · have := h2 i A; simp only [crossing, misses, hP, ite_true]; omega
        · refine ⟨l', up, fun i A => ?_⟩
          have := h2 i A; simp only [crossing, misses, hP, ite_false]; split <;> omega
      cases t with
      | zero =>
        simp only [trials] at m
        obtain ⟨s', m', e⟩ := List.mem_map.mp m; exact kept 0 s' m' e.symm
      | succ t =>
        simp only [trials] at m
        rcases List.mem_append.mp m with m | m
        · obtain ⟨s', m', e⟩ := List.mem_map.mp m; exact kept (t + 1) s' m' e.symm
        · obtain ⟨l', h1, h2⟩ := trial_keeps P t l _ s m
          refine ⟨l', fun y m => ⟨List.mem_cons_of_mem _ (h1 y m).1, (h1 y m).2⟩, fun i A => ?_⟩
          have := h2 i A; simp only [crossing, misses]; split <;> split <;> omega

/-- one of the ways to leave out replies leaves only right ones -/
theorem trial_right (P : Fin n → Fin n → K) : ∀ (t : Nat) (l : List (Fin n × Fin n)) (r : Nat → Fin n → K), misses P l r ≤ t →
    ∃ s ∈ trials t l r, ∀ x ∈ s, x.1 ∈ l ∧ Answer P x.1.1 x.1.2 x.2
  | t, [], r, h => ⟨[], by cases t <;> simp [trials], fun x m => by cases m⟩
  | t, x :: l, r, h => by
      have grow : ∀ s : List ((Fin n × Fin n) × (Fin n → K)), (∀ y ∈ s, y.1 ∈ l ∧ Answer P y.1.1 y.1.2 y.2) → ∀ y ∈ s, y.1 ∈ x :: l ∧ Answer P y.1.1 y.1.2 y.2 :=
        fun s h y m => ⟨List.mem_cons_of_mem _ (h y m).1, (h y m).2⟩
      by_cases hP : Answer P x.1 x.2 (r 0)
      · have h' : misses P l (fun k => r (k + 1)) ≤ t := by simp only [misses, hP, ite_true] at h; omega
        obtain ⟨s, m, a⟩ := trial_right P t l _ h'
        refine ⟨(x, r 0) :: s, ?_, fun y m => ?_⟩
        · cases t with
          | zero => simp only [trials]; exact List.mem_map_of_mem m
          | succ t => simp only [trials]; exact List.mem_append_left _ (List.mem_map_of_mem m)
        · rcases List.mem_cons.mp m with e | m
          · subst e; exact ⟨List.mem_cons_self, hP⟩
          · exact grow s a y m
      · have h' : 1 + misses P l (fun k => r (k + 1)) ≤ t := by simp only [misses, hP, ite_false] at h; exact h
        cases t with
        | zero => omega
        | succ t =>
          obtain ⟨s, m, a⟩ := trial_right P t l (fun k => r (k + 1)) (by omega)
          exact ⟨s, by simp only [trials]; exact List.mem_append_right _ m, grow s a⟩

variable [DecidableEq K]

theorem at_ofFn (f : Fin n → K) (k : Fin n) : (Vector.ofFn f)[k] = f k := by simp

theorem fits_ofFn {f : Fin n → K} {c : K} {y : Vector K n} : Fits y (Vector.ofFn f, c) ↔ (sum fun k => f k * y[k]) = c := by
  unfold Fits; rw [sum_congr (g := fun k => f k * y[k]) fun k => by rw [at_ofFn]]

/-- whatever is left out, the equations for a row allow nothing but the row of the walk -/
theorem row_only (hn : 3 ≤ n) {t : Nat} {l : List (Fin n × Fin n)} (st : Strong t l) (C : Chain P) {r : Nat → Fin n → K} (hr : misses P l r ≤ t)
    {s : List ((Fin n × Fin n) × (Fin n → K))} (hs : s ∈ trials t l r) (i : Fin n) {y : Vector K n} (hy : ∀ e ∈ rowEqns i s, Fits y e) : ∀ k, P i k = y[k] := by
  obtain ⟨l', h1, h2⟩ := trial_keeps P t l r s hs
  obtain ⟨o, oi, _⟩ := other hn i i
  have y1 := fits_ofFn.mp (hy _ List.mem_cons_self)
  have y0 := fits_ofFn.mp (hy _ (List.mem_cons_of_mem _ List.mem_cons_self))
  refine row_fixed (q := fun k => y[k]) (G := fun a b => (a, b) ∈ l') C ?_ i o ?_ oi ?_ ?_
  · rw [← y1]; exact sum_congr fun k => by grind
  · have := sum_one_at i fun k => y[k]; simp only [one_at] at this; rw [← this]; exact y0
  · intro a b ai bi m
    obtain ⟨_, h, h3, h4⟩ := h1 _ m
    refine ⟨h, h4, ?_⟩
    have := fits_ofFn.mp (hy (Vector.ofFn h, h i) (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (List.mem_map.mpr
      ⟨((a, b), h), List.mem_filter.mpr ⟨h3, decide_eq_true ⟨ai, bi⟩⟩, rfl⟩))))
    rw [← this]; exact sum_congr fun k => by grind
  · intro b bi
    refine Classical.byContradiction fun nj => ?_
    let E : Fin n → Fin n → Prop := fun u v => u ≠ i ∧ v ≠ i ∧ ((u, v) ∈ l' ∨ (v, u) ∈ l')
    have h3 := st i (fun k => Joined E o k) ⟨o, oi, .refl o⟩ ⟨b, bi, nj⟩
    have h4 := h2 i fun k => Joined E o k
    have h5 : crossing i (fun k => Joined E o k) l' = 0 := crossing_zero fun x m c => by
      obtain ⟨c1, c2, c3⟩ := c
      by_cases h : Joined E o x.1
      · exact c3.mp h (h.trans (.step ⟨c1, c2, .inl m⟩ (.refl _)))
      · exact h (c3.mpr fun h' => h (h'.trans (.step ⟨c2, c1, .inr m⟩ (.refl _))))
    omega

theorem rows_some {s : List ((Fin n × Fin n) × (Fin n → K))} {Q : Fin n → Fin n → K} (h : rows s = some Q) :
    ∀ i, ∃ y : Vector K n, solve n (rowEqns i s) = some y ∧ ∀ k, Q i k = y[k] := by
  intro i; simp only [rows] at h; split at h
  · rename_i h0
    have h1 := h0 i; simp only [Fin.getElem_fin, Vector.getElem_ofFn, Fin.eta] at h1
    obtain ⟨y, hy⟩ := Option.isSome_iff_exists.mp h1
    refine ⟨y, hy, fun k => ?_⟩
    have := congrFun (congrFun (Option.some.inj h) i) k
    simp only [Fin.getElem_fin, Vector.getElem_ofFn, Fin.eta, hy] at this; exact this.symm
  · cases h

theorem rows_of {s : List ((Fin n × Fin n) × (Fin n → K))} (h : ∀ i, solve n (rowEqns i s) = some (Vector.ofFn (P i))) : rows s = some P := by
  have h0 : ∀ i : Fin n, (Vector.ofFn fun i : Fin n => solve n (rowEqns i s))[i].isSome := fun i => by simp [h i]
  simp only [rows]; rw [ite_eq_left h0]; congr 1; funext i j
  simp only [Fin.getElem_fin, Vector.getElem_ofFn, Fin.eta, h i]

theorem first {α β : Type} {f : α → Option β} {b : β} : ∀ {L : List α}, (∃ a ∈ L, f a = some b) → (∀ a ∈ L, ∀ c, f a = some c → c = b) → L.findSome? f = some b
  | [], ⟨a, m, _⟩, _ => by cases m
  | a :: L, h, u => by
      rw [List.findSome?_cons]; split
      · rename_i c hc; rw [u a List.mem_cons_self c hc]
      · rename_i hc
        obtain ⟨a', m, h'⟩ := h
        rcases List.mem_cons.mp m with e | m
        · subst e; rw [hc] at h'; cases h'
        · exact first ⟨a', m, h'⟩ fun x m => u x (List.mem_cons_of_mem _ m)

theorem repairs (hn : 3 ≤ n) {t : Nat} {l : List (Fin n × Fin n)} (st : Strong t l) (C : Chain P) {r : Nat → Fin n → K} (hr : misses P l r ≤ t) : repair t l r = some P := by
  refine first ?_ fun s m Q hQ => ?_
  · obtain ⟨s, m, a⟩ := trial_right P t l r hr
    refine ⟨s, m, rows_of fun i => solve_complete ?_ fun y hy => vec_ext fun k => ?_⟩
    · intro e he
      rcases List.mem_cons.mp he with e1 | he
      · subst e1; refine fits_ofFn.mpr ?_; exact (sum_congr (g := P i) fun k => by rw [at_ofFn]; grind).trans (C.row i)
      · rcases List.mem_cons.mp he with e1 | he
        · subst e1; refine fits_ofFn.mpr ?_
          have := sum_one_at i (P i); simp only [one_at] at this; rw [C.hold] at this; exact (sum_congr fun k => by rw [at_ofFn]).trans this
        · obtain ⟨x, mx, e1⟩ := List.mem_map.mp he
          obtain ⟨mx, ne⟩ := List.mem_filter.mp mx
          have ne := _root_.of_decide_eq_true ne
          subst e1; refine fits_ofFn.mpr ?_
          rw [(a x mx).2.mean i (Ne.symm ne.1) (Ne.symm ne.2)]; exact sum_congr fun k => by rw [at_ofFn]; grind
    · have := row_only hn st C hr m i hy k; rw [← this, at_ofFn]
  · funext i k
    obtain ⟨y, h1, h2⟩ := rows_some hQ i
    rw [h2 k]; exact (row_only hn st C hr m i (solve_sound h1) k).symm

/-! ## The verdict -/

theorem balance_mem {i j : Fin n} : (Vector.ofFn fun k => (if k = i then P i j else 0) - (if k = j then P j i else 0), (0 : K)) ∈ balanceEqns P :=
  List.mem_cons_of_mem _ (List.mem_flatMap.mpr ⟨i, List.mem_finRange i, List.mem_map.mpr ⟨j, List.mem_finRange j, rfl⟩⟩)

theorem two_at (i j : Fin n) (a b : K) (y : Fin n → K) : (sum fun k => ((if k = i then a else 0) - (if k = j then b else 0)) * y k) = y i * a - y j * b := by
  have h1 := sum_one_at i fun k => a * y k; have h2 := sum_one_at j fun k => b * y k; simp only [one_at] at h1 h2
  have : (sum fun k => ((if k = i then a else 0) - (if k = j then b else 0)) * y k) = (sum fun k => (if k = i then 1 else 0) * (a * y k)) - sum fun k => (if k = j then 1 else 0) * (b * y k) := by
    rw [← sum_sub]; exact sum_congr fun k => by split <;> split <;> grind
  rw [this, h1, h2]; grind

theorem fits_balance {y : Vector K n} : (∀ e ∈ balanceEqns P, Fits y e) ↔ (sum fun k : Fin n => y[k]) = 1 ∧ ∀ i j : Fin n, y[i] * P i j = y[j] * P j i := by
  constructor
  · intro h
    refine ⟨?_, fun i j => ?_⟩
    · rw [← fits_ofFn.mp (h _ List.mem_cons_self)]; exact sum_congr fun k => by grind
    · have := fits_ofFn.mp (h _ (balance_mem (i := i) (j := j))); rw [two_at i j _ _ fun k => y[k]] at this; grind
  · intro ⟨h1, h2⟩ e he
    rcases List.mem_cons.mp he with e1 | he
    · subst e1; refine fits_ofFn.mpr ?_; rw [← h1]; exact sum_congr fun k => by grind
    · obtain ⟨i, _, he⟩ := List.mem_flatMap.mp he; obtain ⟨j, _, e1⟩ := List.mem_map.mp he
      subst e1; refine fits_ofFn.mpr ?_; rw [two_at i j _ _ fun k => y[k]]; have := h2 i j; grind

/-- balanced weights stay positive along the walk -/
theorem sign (C : Chain P) {d : Fin n → K} (b : ∀ i j, d i * P i j = d j * P j i) {i j : Fin n} (w : Joined (fun a b => 0 < P a b) i j) : 0 < d i → 0 < d j := by
  induction w with
  | refl _ => exact id
  | @step a c e h _ ih =>
    intro p; refine ih (Classical.byContradiction fun m => ?_)
    have h1 := b a c; have h3 : 0 < d a * P a c := OrderedRing.mul_pos p h
    have h4 : 0 ≤ -d c * P c a := OrderedRing.mul_nonneg (by grind) (C.nonneg c a)
    grind

theorem all_pos (C : Chain P) {d : Fin n → K} (b : ∀ i j, d i * P i j = d j * P j i) (s : 0 < sum d) : ∀ i, 0 < d i := by
  intro i
  refine Classical.byContradiction fun h => ?_
  have : sum d ≤ sum fun _ : Fin n => (0 : K) := sum_le fun j => Classical.byContradiction fun hj => h (sign C b (C.reach j i) (by grind))
  rw [sum_zero] at this; grind

theorem balance_zero (C : Chain P) {d : Fin n → K} (b : ∀ i j, d i * P i j = d j * P j i) (s : sum d = 0) : ∀ i, d i = 0 := by
  have go : ∀ {d : Fin n → K}, (∀ i j, d i * P i j = d j * P j i) → sum d = 0 → ∀ i, d i ≤ 0 := by
    intro d b s i
    refine Classical.byContradiction fun h => ?_
    have pos : ∀ j, 0 < d j := fun j => sign C b (C.reach i j) (by grind)
    have := le_sum (f := d) (fun j => by have := pos j; grind) i
    have := pos i; grind
  intro i
  have h1 := go b s i
  have h2 := go (d := fun i => -1 * d i) (fun i j => by have := b i j; grind) (by rw [sum_mul, s]; grind) i
  grind

theorem verdict_right (hn : 3 ≤ n) (C : Chain P) : verdict P = true ↔ Represented P := by
  rw [network_is_balance K n P hn C]
  constructor
  · intro h
    obtain ⟨y, hy⟩ := Option.isSome_iff_exists.mp h
    obtain ⟨h1, h2⟩ := fits_balance.mp (solve_sound hy)
    exact ⟨fun i => y[i], all_pos C h2 (by rw [h1]; grind), h2⟩
  · intro ⟨d, pos, bal⟩
    have h0 : 0 < sum d := by
      have i : Fin n := ⟨0, by omega⟩
      have := le_sum (f := d) (fun j => by have := pos j; grind) i; have := pos i; grind
    have hy : ∀ e ∈ balanceEqns P, Fits (Vector.ofFn fun i => (sum d)⁻¹ * d i) e := by
      refine fits_balance.mpr ⟨?_, fun i j => ?_⟩
      · rw [sum_congr fun k => at_ofFn _ k, sum_mul]; grind
      · rw [at_ofFn, at_ofFn]; have := bal i j; grind
    refine Option.isSome_iff_exists.mpr ⟨_, solve_complete hy fun z hz => vec_ext fun k => ?_⟩
    obtain ⟨a1, a2⟩ := fits_balance.mp hy; obtain ⟨b1, b2⟩ := fits_balance.mp hz
    have := balance_zero C (d := fun i => z[i] - (Vector.ofFn fun i => (sum d)⁻¹ * d i)[i]) (fun i j => by have := a2 i j; have := b2 i j; grind) (by rw [sum_sub, a1, b1]; grind) k
    grind

end

/-! ## The four claims -/

theorem repair_works : RepairWorks := by
  intro K _ _ _ _ _ _ _ n t l hn p st P r C hr; exact repairs hn st C hr

theorem verdict_works : VerdictWorks := by
  intro K _ _ _ _ _ _ _ n P hn C; exact verdict_right hn C

theorem repair_is_best : RepairIsBest := by
  intro K _ _ _ _ _ _ _ n t l hn p f hf P r C hr
  have st : Strong t l := (repair_is_cut K n t l hn p).mp fun P Q C D r a b => Option.some.inj ((hf P r C a).symm.trans (hf Q r D b))
  rw [repairs hn st C hr, hf P r C hr]

theorem tries_at_most : TriesAtMost := by
  intro K _ n t l
  induction l generalizing t with
  | nil => intro r; cases t <;> simp [trials]
  | cons x l ih =>
    intro r; cases t with
    | zero => have := ih 0 fun k => r (k + 1); simp only [trials, List.length_map]; simpa using this
    | succ t =>
      have h1 := ih (t + 1) fun k => r (k + 1); have h2 := ih t fun k => r (k + 1)
      simp only [trials, List.length_append, List.length_map, List.length_cons]
      have h3 : (l.length + 1) ^ (t + 1) + (l.length + 1) ^ t = (l.length + 1) ^ t * (l.length + 1 + 1) := by rw [Nat.pow_succ, ← Nat.mul_succ]
      have h4 : (l.length + 1) ^ t * (l.length + 1 + 1) ≤ (l.length + 1 + 1) ^ t * (l.length + 1 + 1) := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by omega) t)
      rw [Nat.pow_succ (l.length + 1 + 1)]; omega

end AxiomVoltage

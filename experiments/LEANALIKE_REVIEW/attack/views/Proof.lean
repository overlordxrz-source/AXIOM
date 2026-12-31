import Spec
/- Proofs of the statements in Spec.lean. Std only. -/
namespace AxiomViews
open Classical

/-! ### adding up over all worlds -/
theorem total_add {n} (g h : World n → Nat) : total n (fun w => g w + h w) = total n g + total n h := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [total, ih]; omega
theorem total_le {n} {g h : World n → Nat} (H : ∀ w, g w ≤ h w) : total n g ≤ total n h := by
  induction n with
  | zero => exact H _
  | succ n ih => exact Nat.add_le_add (ih fun _ => H _) (ih fun _ => H _)
theorem total_const {n} (c : Nat) : total n (fun _ => c) = c * 2 ^ n := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp only [total, ih, Nat.pow_succ]; grind

/-- w with the value b for thing i -/
def put {n} (i : Fin n) (b : Bool) (w : World n) : World n := fun j => if j = i then b else w j
theorem put_zero {n} (b c) (w : World n) : put 0 b (cons c w) = cons b w := by
  funext j; refine Fin.cases ?_ (fun j => ?_) j <;> simp [put, cons, Fin.succ_ne_zero]
theorem put_succ {n} (i : Fin n) (b c) (w : World n) : put i.succ b (cons c w) = cons c (put i b w) := by
  funext j; refine Fin.cases ?_ (fun j => ?_) j
  · simp [put, cons, (Fin.succ_ne_zero i).symm]
  · simp [put, cons, Fin.succ_inj]
theorem halves {n} (i : Fin n) (g : World n → Nat) : total n (fun w => g (put i false w)) + total n (fun w => g (put i true w)) = 2 * total n g := by
  induction n with
  | zero => exact i.elim0
  | succ n ih =>
    refine Fin.cases ?_ (fun i => ?_) i
    · simp only [total, put_zero]; omega
    · simp only [total, put_succ]
      have a := ih i (fun w => g (cons false w)); have b := ih i (fun w => g (cons true w)); omega

/-! ### the lower bound -/
/-- the way with the value of thing i known to be b -/
def Tree.given {n} (i : Fin n) (b : Bool) : Tree n → Tree n
  | say c => say c
  | ask j no yes => if j = i then (if b then yes.given i b else no.given i b) else ask j (no.given i b) (yes.given i b)
def Tree.size {n} : Tree n → Nat
  | say _ => 0
  | ask _ no yes => no.size + yes.size + 1
theorem given_result {n} (i : Fin n) (b) (t : Tree n) (w) : (t.given i b).result w = t.result (put i b w) := by
  induction t with
  | say c => rfl
  | ask j no yes hn hy =>
    by_cases h : j = i
    · subst h; cases b <;> simp [Tree.given, Tree.result, put, hn, hy] <;> rfl
    · simp only [Tree.given, h, ite_false, Tree.result, hn, hy]; simp [put, h]
theorem given_asked {n} (i : Fin n) (b) (t : Tree n) (w) : (t.given i b).asked w ≤ t.asked (put i b w) := by
  induction t with
  | say c => exact Nat.le_refl _
  | ask j no yes hn hy =>
    by_cases h : j = i
    · have p : put i b w i = b := by simp [put]
      simp only [Tree.given, h, ite_true, Tree.asked, p]; cases b <;> simp <;> omega
    · simp only [Tree.given, h, ite_false, Tree.asked]
      have : put i b w j = w j := by simp [put, h]
      rw [this]; split <;> omega
theorem given_size {n} (i : Fin n) (b) (t : Tree n) : (t.given i b).size ≤ t.size := by
  induction t with
  | say c => exact Nat.le_refl _
  | ask j no yes hn hy => simp only [Tree.given]; split <;> (try split) <;> simp only [Tree.size] <;> omega

theorem count_const {n} (b : Bool) : count (n := n) (fun _ => b) = if b then 2 ^ n else 0 := by
  cases b <;> simp [count, total_const]

theorem lower {n} : ∀ (k : Nat) (t : Tree n) (u : Nat), t.size ≤ k → ¬ 2 ^ (u + 1) ∣ count t.result → 2 ^ (n + 1) ≤ total n t.asked + 2 ^ (u + 1) := by
  intro k; induction k with
  | zero =>
    intro t u hs hd
    cases t with
    | ask => simp [Tree.size] at hs
    | say b =>
      have e : count (Tree.say (n := n) b).result = if b then 2 ^ n else 0 := count_const b
      rw [e] at hd
      cases b with
      | false => exact absurd (Nat.dvd_zero _) hd
      | true =>
        have : n < u + 1 := Nat.lt_of_not_le fun h => hd (Nat.pow_dvd_pow 2 h)
        have := Nat.pow_le_pow_right (n := 2) (by omega) (show n + 1 ≤ u + 1 by omega); omega
  | succ k ih =>
    intro t u hs hd
    cases t with
    | say b => exact ih _ u (by simp [Tree.size]) hd
    | ask i no yes =>
      let a := no.given i false; let c := yes.given i true
      have ra : ∀ w, a.result w = (Tree.ask i no yes).result (put i false w) := fun w => by
        rw [given_result]; simp [Tree.result, put]
      have rc : ∀ w, c.result w = (Tree.ask i no yes).result (put i true w) := fun w => by
        rw [given_result]; simp [Tree.result, put]
      have ca : ∀ w, 1 + a.asked w ≤ (Tree.ask i no yes).asked (put i false w) := fun w => by
        have := given_asked i false no w; simp only [Tree.asked]; simp [put] at this ⊢; exact this
      have cc : ∀ w, 1 + c.asked w ≤ (Tree.ask i no yes).asked (put i true w) := fun w => by
        have := given_asked i true yes w; simp only [Tree.asked]; simp [put] at this ⊢; exact this
      have h1 := halves i (Tree.ask i no yes).asked
      have h2 := halves i fun w => if (Tree.ask i no yes).result w then 1 else 0
      have h3 := total_le ca; have h4 := total_le cc
      rw [total_add, total_const] at h3 h4
      have e : count a.result + count c.result = 2 * count (Tree.ask i no yes).result := by
        simp only [count, ra, rc]; exact h2
      have sa : a.size ≤ k := by have := given_size i false no; simp only [Tree.size] at hs; show (no.given i false).size ≤ k; omega
      have sc : c.size ≤ k := by have := given_size i true yes; simp only [Tree.size] at hs; show (yes.given i true).size ≤ k; omega
      have p1 : 2 ^ (u + 1 + 1) = 2 * 2 ^ (u + 1) := by rw [Nat.pow_succ]; omega
      have p2 : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [Nat.pow_succ]; omega
      have : ¬ 2 ^ (u + 1 + 1) ∣ count a.result ∨ ¬ 2 ^ (u + 1 + 1) ∣ count c.result := by
        apply Classical.byContradiction; intro h
        have ⟨x, y⟩ : 2 ^ (u + 1 + 1) ∣ count a.result ∧ 2 ^ (u + 1 + 1) ∣ count c.result := by
          constructor <;> apply Classical.byContradiction <;> intro z <;> exact h (by simp [z])
        have z := Nat.dvd_add x y; rw [e, p1] at z
        exact hd (Nat.dvd_of_mul_dvd_mul_left (by omega) z)
      -- the half that is not divisible costs its full bound; the other half costs at least its first question
      have p3 : 2 ^ (n + 1 + 1) = 2 * 2 ^ (n + 1) := by rw [Nat.pow_succ]; omega
      rcases this with h | h
      · have := ih a (u + 1) sa h; omega
      · have := ih c (u + 1) sc h; omega

/-! ### worlds as a list, and renamings -/
def worlds : (n : Nat) → List (World n)
  | 0 => [fun i => i.elim0]
  | n + 1 => (worlds n).map (cons false) ++ (worlds n).map (cons true)
theorem total_list {n} (g : World n → Nat) : total n g = ((worlds n).map g).sum := by
  induction n with
  | zero => simp [total, worlds]
  | succ n ih => simp [total, worlds, ih, Function.comp_def]
theorem cons_eta {n} (w : World (n + 1)) : cons (w 0) (fun i => w i.succ) = w := by
  funext j; refine Fin.cases ?_ (fun j => ?_) j <;> simp [cons]
theorem cons_inj {n b c} {v w : World n} (h : cons b v = cons c w) : b = c ∧ v = w :=
  ⟨by simpa [cons] using congrFun h 0, by funext i; simpa [cons] using congrFun h i.succ⟩
theorem mem_worlds {n} (w : World n) : w ∈ worlds n := by
  induction n with
  | zero => simp only [worlds, List.mem_singleton]; funext i; exact i.elim0
  | succ n ih =>
    rw [← cons_eta w]; simp only [worlds, List.mem_append, List.mem_map]
    cases w 0
    · exact .inl ⟨_, ih _, rfl⟩
    · exact .inr ⟨_, ih _, rfl⟩
theorem nodup_worlds : ∀ n, (worlds n).Nodup
  | 0 => by simp [worlds]
  | n + 1 => by
    have m : ∀ b, ((worlds n).map (cons b)).Nodup := fun b =>
      List.pairwise_map.mpr ((nodup_worlds n).imp fun ne h => ne (cons_inj h).2)
    refine List.nodup_append.mpr ⟨m _, m _, fun a ha b hb e => ?_⟩
    obtain ⟨x, _, rfl⟩ := List.mem_map.mp ha; obtain ⟨y, _, rfl⟩ := List.mem_map.mp hb
    exact Bool.noConfusion (cons_inj e).1
theorem total_rename {n} (s : Renaming n) (g : World n → Nat) : total n (fun w => g (s.to w)) = total n g := by
  have p : ((worlds n).map s.to).Perm (worlds n) := by
    refine (List.perm_ext_iff_of_nodup ?_ (nodup_worlds n)).mpr fun w => ⟨fun _ => mem_worlds w, fun _ => ?_⟩
    · exact List.pairwise_map.mpr ((nodup_worlds n).imp fun {a b} ne h => ne (by rw [← s.back_to a, h, s.back_to b]))
    · exact List.mem_map.mpr ⟨s.back w, mem_worlds _, s.to_back w⟩
  have := (p.map g).sum_nat
  rw [total_list, total_list, ← this, List.map_map]; rfl
theorem count_rename {n} (s : Renaming n) (f : World n → Bool) : count (fun w => f (s.to w)) = count f :=
  total_rename s fun w => if f w then 1 else 0

/-- the yes worlds of f first, then the others -/
def sorted {n} (f : World n → Bool) : List (World n) := (worlds n).filter f ++ (worlds n).filter fun w => !f w
theorem sorted_perm {n} (f : World n → Bool) : (sorted f).Perm (worlds n) := List.filter_append_perm _ _
theorem count_filter {n} (f : World n → Bool) : count f = ((worlds n).filter f).length := by
  rw [count, total_list]; induction worlds n with
  | nil => rfl
  | cons w l ih => simp only [List.map_cons, List.sum_cons, ih, List.filter_cons]; split <;> simp <;> omega
theorem sorted_get {n} (f : World n → Bool) (i : Nat) (h : i < (sorted f).length) : f (sorted f)[i] = decide (i < count f) := by
  rw [count_filter]; simp only [sorted]
  rw [List.getElem_append]; split
  · next k => simp only [k, decide_true]; exact (List.mem_filter.mp (List.getElem_mem k)).2
  · next k => simp only [k, decide_false]; simpa using (List.mem_filter.mp (List.getElem_mem (l := (worlds n).filter fun w => !f w) (n := i - _) (by simp only [sorted, List.length_append] at h; omega))).2
theorem place {n} (f : World n → Bool) (w : World n) : (sorted f).idxOf w < (sorted f).length :=
  List.idxOf_lt_length_of_mem ((sorted_perm f).mem_iff.mpr (mem_worlds w))
theorem len {n} (f g : World n → Bool) : (sorted f).length = (sorted g).length := by rw [(sorted_perm f).length_eq, (sorted_perm g).length_eq]
theorem nodup_sorted {n} (f : World n → Bool) : (sorted f).Nodup := (sorted_perm f).nodup_iff.mpr (nodup_worlds n)

/-- equally many yes worlds: one question is the other after a renaming -/
theorem same_count {n} {f g : World n → Bool} (h : count f = count g) : ∃ s : Renaming n, ∀ w, g w = f (s.to w) := by
  have at_ : ∀ (f g : World n → Bool) (w : World n), (sorted g).idxOf w < (sorted f).length := fun f g w => len g f ▸ place g w
  have bk : ∀ (f g : World n → Bool) (w : World n), (sorted g)[(sorted f).idxOf ((sorted f)[(sorted g).idxOf w]'(at_ f g w))]'(at_ g f _) = w := by
    intro f g w
    have e : (sorted f).idxOf ((sorted f)[(sorted g).idxOf w]'(at_ f g w)) = (sorted g).idxOf w := (nodup_sorted f).idxOf_getElem _ _
    simp only [e]; exact List.getElem_idxOf _
  refine ⟨⟨fun w => (sorted f)[(sorted g).idxOf w]'(at_ f g w), fun w => (sorted g)[(sorted f).idxOf w]'(at_ g f w), bk f g, bk g f⟩, fun w => ?_⟩
  have a := sorted_get f _ (at_ f g w); have b := sorted_get g _ (place g w)
  rw [List.getElem_idxOf] at b; exact b.trans (h ▸ a.symm)

/-! ### a cheap way for every number of yes worlds -/
def Tree.lift {n} : Tree n → Tree (n + 1)
  | say b => say b
  | ask i no yes => ask i.succ no.lift yes.lift
theorem lift_result {n} (t : Tree n) (c w) : t.lift.result (cons c w) = t.result w := by
  induction t with
  | say b => rfl
  | ask i no yes hn hy => simp [Tree.lift, Tree.result, hn, hy, cons]
theorem lift_asked {n} (t : Tree n) (c w) : t.lift.asked (cons c w) = t.asked w := by
  induction t with
  | say b => rfl
  | ask i no yes hn hy => simp [Tree.lift, Tree.asked, hn, hy, cons]
theorem step {n} (b : Bool) (t : Tree n) : let u : Tree (n + 1) := .ask 0 (.say b) t.lift
    count u.result = (if b then 2 ^ n else 0) + count t.result ∧ total (n + 1) u.asked = 2 ^ (n + 1) + total n t.asked := by
  refine ⟨?_, ?_⟩
  · have a : ∀ w : World n, (Tree.ask 0 (.say b) t.lift).result (cons false w) = b := fun w => by simp [Tree.result, cons]
    have c : ∀ w : World n, (Tree.ask 0 (.say b) t.lift).result (cons true w) = t.result w := fun w => by
      rw [Tree.result, lift_result]; simp [cons]
    simp only [count, total, a, c]; congr 1; exact count_const b
  · have a : ∀ w : World n, (Tree.ask 0 (.say b) t.lift).asked (cons false w) = 1 := fun w => by simp [Tree.asked, cons]
    have c : ∀ w : World n, (Tree.ask 0 (.say b) t.lift).asked (cons true w) = 1 + t.asked w := fun w => by
      rw [Tree.asked, lift_asked]; simp [cons]
    simp only [total, a, c, total_add, total_const, Nat.pow_succ]; omega
theorem cheap : ∀ (n m v : Nat), 0 < m → m < 2 ^ n → 2 ^ v ∣ m → ¬ 2 ^ (v + 1) ∣ m → ∃ t : Tree n, count t.result = m ∧ total n t.asked + 2 ^ (v + 1) = 2 ^ (n + 1)
  | 0, m, v, h0, h1, _, _ => by simp at h1; omega
  | n + 1, m, v, h0, h1, hd, hn => by
    have p : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [Nat.pow_succ]; omega
    have p' : 2 ^ (n + 1 + 1) = 2 * 2 ^ (n + 1) := by rw [Nat.pow_succ]; omega
    by_cases e : m = 2 ^ n
    · subst e
      have : v = n := by
        have a := (Nat.pow_dvd_pow_iff_le_right (by omega : 1 < 2)).mp hd
        have b : ¬ v + 1 ≤ n := fun h => hn (Nat.pow_dvd_pow 2 h)
        omega
      subst this
      refine ⟨.ask 0 (.say true) (Tree.say (n := v) false).lift, ?_, ?_⟩
      · rw [(step true (.say false)).1]; simp [show (Tree.say (n := v) false).result = fun _ => false from rfl, count_const]
      · rw [(step true (.say false)).2]; simp [show (Tree.say (n := v) false).asked = fun _ => 0 from rfl, total_const]; omega
    · by_cases lt : m < 2 ^ n
      · obtain ⟨t, a, b⟩ := cheap n m v h0 lt hd hn
        exact ⟨_, by rw [(step false t).1, a]; simp, by rw [(step false t).2]; omega⟩
      · have vn : v < n := by
          apply Nat.lt_of_not_le; intro h
          obtain ⟨c, rfl⟩ := Nat.dvd_trans (Nat.pow_dvd_pow 2 h) hd
          have : c < 2 := Nat.lt_of_mul_lt_mul_left (a := 2 ^ n) (by omega)
          have : c = 0 ∨ c = 1 := by omega
          rcases this with rfl | rfl <;> simp_all
        have d1 : 2 ^ v ∣ 2 ^ n := Nat.pow_dvd_pow 2 (by omega)
        have d2 : 2 ^ (v + 1) ∣ 2 ^ n := Nat.pow_dvd_pow 2 vn
        have eq : m = m - 2 ^ n + 2 ^ n := by omega
        obtain ⟨t, a, b⟩ := cheap n (m - 2 ^ n) v (by omega) (by omega) (Nat.dvd_sub hd d1) fun h => hn (by rw [eq]; exact Nat.dvd_add h d2)
        exact ⟨_, by rw [(step true t).1, a]; simp; omega, by rw [(step true t).2]; omega⟩

/-! ### the three statements -/
def Renaming.then {n} (s r : Renaming n) : Renaming n := ⟨fun w => r.to (s.to w), fun w => s.back (r.back w), fun w => by rw [r.back_to, s.back_to], fun w => by rw [s.to_back, r.to_back]⟩
theorem can_same {n P} {f g : World n → Bool} (h : count f = count g) (H : CanDo f P) : CanDo g P := by
  obtain ⟨s, t, r, e⟩ := H; obtain ⟨q, hq⟩ := same_count h.symm
  exact ⟨s.then q, t, fun w => by rw [r]; exact hq _, e⟩

theorem only_count_matters : OnlyCountMatters := fun _ _ _ _ h =>
  ⟨fun ⟨a, b⟩ => ⟨can_same h a, fun Q q => b Q (can_same h.symm q)⟩, fun ⟨a, b⟩ => ⟨can_same h.symm a, fun Q q => b Q (can_same h q)⟩⟩

theorem price_formula : PriceFormula := by
  intro n v f h0 h1 hd hn
  constructor
  · obtain ⟨t, a, b⟩ := cheap n (count f) v h0 h1 hd hn
    obtain ⟨s, hs⟩ := same_count (f := f) (g := t.result) a.symm
    exact ⟨s, t, hs, by omega⟩
  · rintro Q ⟨s, t, r, rfl⟩
    have e : count t.result = count f := by rw [show t.result = fun w => f (s.to w) from funext r, count_rename]
    have := lower t.size t v (Nat.le_refl _) (e ▸ hn); omega

theorem constants_free : ConstantsFree := by
  intro n f h
  refine ⟨?_, fun Q _ => Nat.zero_le Q⟩
  obtain ⟨b, hb⟩ : ∃ b, count f = count (n := n) fun _ => b := by
    rcases h with h | h
    · exact ⟨false, by rw [h, count_const]; rfl⟩
    · exact ⟨true, by rw [h, count_const]; rfl⟩
  obtain ⟨s, hs⟩ := same_count hb
  exact ⟨s, .say b, hs, by simp [show (Tree.say (n := n) b).asked = fun _ => 0 from rfl, total_const]⟩

end AxiomViews

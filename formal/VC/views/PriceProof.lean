import PriceSpec
import AlikeProof
/- Proofs of the statements in PriceSpec.lean. Std only. -/
namespace AxiomViews
open Classical

/-- the price of a way under phi, added up over all worlds -/
def Tree.price {n} (phi : Nat → Nat) (t : Tree n) : Nat := total n fun w => phi (t.asked w)
theorem rising_le {phi} (h : Rising phi) {a b : Nat} (k : a ≤ b) : phi a ≤ phi b := by
  induction k with
  | refl => exact Nat.le_refl _
  | step _ ih => exact Nat.le_trans ih (h _)
def next (phi : Nat → Nat) : Nat → Nat := fun d => phi (d + 1)
theorem next_rising {phi} (h : Rising phi) : Rising (next phi) := fun d => h (d + 1)

/-- the price of the comb: as long as more than one block of 2^v worlds is undecided, half of the worlds are settled by the next question -/
def comb (phi : Nat → Nat) : (n v : Nat) → Nat
  | 0, _ => phi 0
  | n + 1, v => if n + 1 ≤ v then phi 0 * 2 ^ (n + 1) else phi 1 * 2 ^ n + comb (next phi) n v
theorem comb_flat (phi) (n) : comb phi n n = phi 0 * 2 ^ n := by cases n <;> simp [comb]
theorem floor {n phi} (h : Rising phi) (t : Tree n) : phi 0 * 2 ^ n ≤ t.price phi := by
  rw [← total_const]; exact total_le fun w => rising_le h (Nat.zero_le _)

/-- no way is cheaper than the comb, whatever the rising price -/
theorem comb_low : ∀ (n v : Nat) (phi : Nat → Nat) (t : Tree n), Rising phi → ¬ 2 ^ (v + 1) ∣ count t.result → comb phi n v ≤ t.price phi
  | 0, v, phi, t, h, _ => by have := floor h t; simpa [comb] using this
  | n + 1, v, phi, t, h, hd => by
    by_cases k : n + 1 ≤ v
    · simp only [comb, k, ite_true]; exact floor h t
    simp only [comb, k, ite_false]
    cases t with
    | say b =>
      exfalso; apply hd; rw [show (Tree.say (n := n + 1) b).result = fun _ => b from rfl, count_const]
      cases b
      · exact Nat.dvd_zero _
      · exact Nat.pow_dvd_pow 2 (by omega)
    | ask i no yes =>
      generalize hT : Tree.ask i no yes = T at *
      let p := Turn.front i
      let A := (no.turned p).drop false; let B := (yes.turned p).drop true
      have ra : ∀ w, T.result (p.act (cons false w)) = A.result w := fun w => by
        rw [drop_result, turned_result, ← hT, Tree.result, act_front]; rfl
      have rb : ∀ w, T.result (p.act (cons true w)) = B.result w := fun w => by
        rw [drop_result, turned_result, ← hT, Tree.result, act_front]; rfl
      have ca : ∀ w, next phi (A.asked w) ≤ phi (T.asked (p.act (cons false w))) := fun w => by
        have := drop_asked false (no.turned p) w; rw [turned_asked] at this; rw [← hT, Tree.asked, act_front]
        exact rising_le h (by simpa [Nat.add_comm] using this)
      have cb : ∀ w, next phi (B.asked w) ≤ phi (T.asked (p.act (cons true w))) := fun w => by
        have := drop_asked true (yes.turned p) w; rw [turned_asked] at this; rw [← hT, Tree.asked, act_front]
        exact rising_le h (by simpa [Nat.add_comm] using this)
      have ta := total_le ca; have tb := total_le cb
      have tt : total n (fun w => phi (T.asked (p.act (cons false w)))) + total n (fun w => phi (T.asked (p.act (cons true w)))) = T.price phi :=
        total_rename p.ren fun w => phi (T.asked w)
      have cc : count A.result + count B.result = count T.result := by
        have := count_rename p.ren T.result; rw [count_split] at this
        rw [← this, ← funext ra, ← funext rb]; rfl
      have fa := floor (next_rising h) A; have fb := floor (next_rising h) B
      change A.price (next phi) ≤ _ at ta; change B.price (next phi) ≤ _ at tb
      simp only [next, Nat.zero_add] at fa fb
      by_cases d : 2 ^ (v + 1) ∣ count B.result
      · have := comb_low n v _ A (next_rising h) fun e => hd (by rw [← cc]; exact Nat.dvd_add e d); simp only [next] at *; omega
      · have := comb_low n v _ B (next_rising h) d; simp only [next] at *; omega

/-- the comb exists, one and the same for all prices -/
theorem step_price {n} (phi) (b : Bool) (t : Tree n) : (Tree.ask 0 (.say b) t.lift).price phi = phi 1 * 2 ^ n + t.price (next phi) := by
  have a : ∀ w : World n, (Tree.ask 0 (.say b) t.lift).asked (cons false w) = 1 := fun w => by simp [Tree.asked, cons]
  have c : ∀ w : World n, (Tree.ask 0 (.say b) t.lift).asked (cons true w) = t.asked w + 1 := fun w => by
    rw [Tree.asked, lift_asked]; simp [cons, Nat.add_comm]
  simp only [Tree.price, total, a, c, total_const]; rfl
theorem comb_there : ∀ (n m v : Nat), 0 < m → m < 2 ^ n → 2 ^ v ∣ m → ¬ 2 ^ (v + 1) ∣ m → ∃ t : Tree n, count t.result = m ∧ ∀ phi, t.price phi = comb phi n v
  | 0, m, v, h0, h1, _, _ => by simp at h1; omega
  | n + 1, m, v, h0, h1, hd, hn => by
    have p : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [Nat.pow_succ]; omega
    have vn : v < n + 1 := (Nat.pow_lt_pow_iff_right (by omega : 1 < 2)).mp (Nat.lt_of_le_of_lt (Nat.le_of_dvd h0 hd) h1)
    have c : ∀ phi, comb phi (n + 1) v = phi 1 * 2 ^ n + comb (next phi) n v := fun phi => by simp only [comb]; rw [ite_eq_right (by omega)]
    by_cases e : m = 2 ^ n
    · subst e
      have : v = n := by
        have b : ¬ v + 1 ≤ n := fun h => hn (Nat.pow_dvd_pow 2 h)
        omega
      subst this
      refine ⟨.ask 0 (.say true) (Tree.say (n := v) false).lift, ?_, fun phi => ?_⟩
      · rw [(step true (.say false)).1]; simp [show (Tree.say (n := v) false).result = fun _ => false from rfl, count_const]
      · rw [step_price, c, comb_flat]; simp [Tree.price, Tree.asked, total_const]
    · by_cases lt : m < 2 ^ n
      · obtain ⟨t, a, b⟩ := comb_there n m v h0 lt hd hn
        exact ⟨_, by rw [(step false t).1, a]; simp, fun phi => by rw [step_price, c, b]⟩
      · have vn' : v < n := by
          apply Nat.lt_of_le_of_ne (by omega); rintro rfl
          obtain ⟨c, rfl⟩ := hd
          have : c < 2 := Nat.lt_of_mul_lt_mul_left (a := 2 ^ v) (by omega)
          have : c = 0 ∨ c = 1 := by omega
          rcases this with rfl | rfl <;> simp_all
        have d1 : 2 ^ v ∣ 2 ^ n := Nat.pow_dvd_pow 2 (by omega)
        have d2 : 2 ^ (v + 1) ∣ 2 ^ n := Nat.pow_dvd_pow 2 vn'
        have eq : m = m - 2 ^ n + 2 ^ n := by omega
        obtain ⟨t, a, b⟩ := comb_there n (m - 2 ^ n) v (by omega) (by omega) (Nat.dvd_sub hd d1) fun h => hn (by rw [eq]; exact Nat.dvd_add h d2)
        exact ⟨_, by rw [(step true t).1, a]; simp; omega, fun phi => by rw [step_price, c, b]⟩

/-- one way beats all others for every rising price at once -/
theorem champion {n} (f : World n → Bool) : ∃ (s : Renaming n) (t : Tree n), (∀ w, t.result w = f (s.to w)) ∧ ∀ phi, Rising phi → LeastAt phi f (t.price phi) := by
  have ⟨t, ct, low⟩ : ∃ t : Tree n, count t.result = count f ∧ ∀ phi, Rising phi → ∀ u : Tree n, count u.result = count f → t.price phi ≤ u.price phi := by
    have flat : ∀ b : Bool, count f = (if b then 2 ^ n else 0) → ∃ t : Tree n, count t.result = count f ∧ ∀ phi, Rising phi → ∀ u : Tree n, count u.result = count f → t.price phi ≤ u.price phi := fun b h =>
      ⟨.say b, by rw [h]; exact count_const b, fun phi hp u _ => by have := floor hp u; simpa [Tree.price, Tree.asked, total_const] using this⟩
    by_cases z : count f = 0
    · exact flat false (by simp [z])
    by_cases o : count f = 2 ^ n
    · exact flat true (by simp [o])
    have := count_not f
    obtain ⟨v, a, b⟩ := exact_power (count f) (by omega)
    obtain ⟨t, x, y⟩ := comb_there n (count f) v (by omega) (by omega) a b
    exact ⟨t, x, fun phi hp u hu => by rw [y]; exact comb_low n v phi u hp (hu ▸ b)⟩
  obtain ⟨s, hs⟩ := same_count (f := f) (g := t.result) ct.symm
  refine ⟨s, t, hs, fun phi hp => ⟨⟨s, t, hs, rfl⟩, ?_⟩⟩
  rintro Q ⟨r, u, hu, rfl⟩
  exact low phi hp u (by rw [funext hu, count_rename])

/-! ### the five statements -/
theorem rising_id : Rising fun d => d := fun d => Nat.le_succ d
theorem best_for_all : BestForAll := by
  intro n phi f s hp hs
  obtain ⟨r, t, ht, l⟩ := champion f
  obtain ⟨p, q, hq, h⟩ := all_best_alike n f r s ⟨t, ht, l _ rising_id⟩ hs
  refine ⟨t.turned p.inv, fun w => ?_, ?_⟩
  · rw [turned_result, ht, ← hq, ← h, act_inv]
  · rw [show (fun w => phi ((t.turned p.inv).asked w)) = fun w => phi (t.asked (p.inv.act w)) from funext fun w => by rw [turned_asked]]
    exact (total_rename p.inv.ren fun w => phi (t.asked w)).symm ▸ l phi hp

theorem same_for_strict : SameForStrict := by
  intro n phi f s hp
  have r : Rising phi := fun d => Nat.le_of_lt (hp d)
  refine ⟨?_, best_for_all n phi f s r⟩
  rintro ⟨u, hu, lu⟩
  -- phi = the number of questions + something rising: a loss in one part cannot be made up in the other
  have ge : ∀ d, d ≤ phi d := fun d => by induction d with
    | zero => exact Nat.zero_le _
    | succ d ih => exact Nat.lt_of_le_of_lt ih (hp d)
  have rest : Rising fun d => phi d - d := fun d => by have := hp d; have := ge d; show phi d - d ≤ phi (d + 1) - (d + 1); omega
  have split : ∀ t : Tree n, t.price phi = total n t.asked + t.price fun d => phi d - d := fun t => by
    rw [Tree.price, Tree.price, ← total_add]; congr 1; funext w; have := ge (t.asked w); omega
  obtain ⟨s', t, ht, l⟩ := champion f
  have e : u.price phi ≤ t.price phi := lu.2 _ ⟨s', t, ht, rfl⟩
  have a : (t.price fun d => phi d - d) ≤ u.price fun d => phi d - d := (l _ rest).2 _ ⟨s, u, hu, rfl⟩
  have b : total n t.asked ≤ total n u.asked := (l _ rising_id).2 _ ⟨s, u, hu, rfl⟩
  rw [split, split] at e
  have : total n u.asked = total n t.asked := by omega
  exact ⟨u, hu, this ▸ l _ rising_id⟩

theorem one_idea_for_all_prices : OneIdeaForAllPrices := fun n phi psi f s r hp hq a b =>
  all_best_alike n f s r ((same_for_strict n phi f s hp).mp a) ((same_for_strict n psi f r hq).mp b)

theorem zero_all {n} {g : World n → Nat} (h : total n g = 0) (w) : g w = 0 := by
  rw [total_list] at h; exact List.sum_eq_zero_iff_forall_eq_nat.mp h _ (List.mem_map_of_mem (mem_worlds w))
theorem best_in_worst : BestInWorst := by
  rintro n K f s hs ⟨r, u, hu, k⟩
  -- the price "1 if more than K questions are asked" is rising, and u pays nothing
  let phi : Nat → Nat := fun d => if d ≤ K then 0 else 1
  have hp : Rising phi := fun d => by simp only [phi]; split <;> split <;> omega
  obtain ⟨t, ht, l⟩ := best_for_all n phi f s hp hs
  have z : total n (fun w => phi (u.asked w)) = 0 := by simp [phi, k, total_const]
  have := l.2 0 ⟨r, u, hu, z⟩
  refine ⟨t, ht, fun w => ?_⟩
  have := zero_all (Nat.le_zero.mp this) w; simp only [phi] at this; split at this <;> first | assumption | contradiction

/-- every table has some way to answer it -/
theorem some_way : ∀ (n : Nat) (g : World n → Bool), ∃ t : Tree n, ∀ w, t.result w = g w
  | 0, g => ⟨.say (g fun i => i.elim0), fun w => by simp only [Tree.result]; congr; funext i; exact i.elim0⟩
  | n + 1, g => by
    obtain ⟨a, ha⟩ := some_way n fun w => g (cons false w); obtain ⟨b, hb⟩ := some_way n fun w => g (cons true w)
    refine ⟨.ask 0 a.lift b.lift, fun w => ?_⟩
    rw [← cons_eta w]; cases w 0
    · rw [Tree.result, lift_result, lift_result, ha]; simp [cons]
    · rw [Tree.result, lift_result, lift_result, hb]; simp [cons]
theorem rising_not_enough : RisingNotEnough := by
  -- the price that is always 0, and the two representations of not_all_alike
  obtain ⟨n, f, s, r, _, no⟩ := not_all_alike
  have free : ∀ s : Renaming n, BestAt (fun _ => 0) f s := fun s => by
    obtain ⟨t, ht⟩ := some_way n fun w => f (s.to w)
    exact ⟨t, ht, ⟨s, t, ht, rfl⟩, fun Q _ => by simp [total_const]⟩
  exact ⟨n, _, f, s, r, fun _ => Nat.le_refl _, free s, free r, no⟩

end AxiomViews

import AlikeSpec
import Proof
/- Proofs of the statements in AlikeSpec.lean. Std only. -/
namespace AxiomViews
open Classical

/-! ### turns -/
/-- a turn is a renaming of the worlds -/
def Turn.ren {n} (p : Turn n) : Renaming n where
  to := p.act
  back w := fun i => xor (w (p.back i)) (p.flip (p.back i))
  back_to w := by funext i; simp [Turn.act, p.order_back]
  to_back w := by funext i; simp [Turn.act, p.back_order]
/-- the turn that undoes p -/
def Turn.inv {n} (p : Turn n) : Turn n := ⟨p.back, p.order, p.order_back, p.back_order, fun i => p.flip (p.back i)⟩
theorem act_inv {n} (p : Turn n) (w) : p.act (p.inv.act w) = w := p.ren.to_back w
theorem inv_act {n} (p : Turn n) (w) : p.inv.act (p.act w) = w := p.ren.back_to w
/-- first p, then q -/
def Turn.then {n} (p q : Turn n) : Turn n where
  order i := p.order (q.order i)
  back i := q.back (p.back i)
  back_order i := by rw [p.back_order, q.back_order]
  order_back i := by rw [q.order_back, p.order_back]
  flip i := xor (p.flip (q.order i)) (q.flip i)
theorem act_then {n} (p q : Turn n) (w) : (p.then q).act w = q.act (p.act w) := by
  funext i; simp [Turn.act, Turn.then]
def Turn.same (n) : Turn n := ⟨id, id, fun _ => rfl, fun _ => rfl, fun _ => false⟩
theorem act_same {n} (w) : (Turn.same n).act w = w := by funext i; simp [Turn.act, Turn.same]
/-- thing 0 stays, the others turn -/
def Turn.lift {n} (p : Turn n) : Turn (n + 1) where
  order := Fin.cases 0 fun i => (p.order i).succ
  back := Fin.cases 0 fun i => (p.back i).succ
  back_order i := by refine Fin.cases ?_ (fun i => ?_) i <;> simp [p.back_order]
  order_back i := by refine Fin.cases ?_ (fun i => ?_) i <;> simp [p.order_back]
  flip := Fin.cases false p.flip
theorem act_lift {n} (p : Turn n) (b w) : p.lift.act (cons b w) = cons b (p.act w) := by
  funext i; refine Fin.cases ?_ (fun i => ?_) i <;> simp [Turn.act, Turn.lift, cons]
/-- thing 0 with yes and no swapped -/
def Turn.flip0 (n) : Turn (n + 1) := ⟨id, id, fun _ => rfl, fun _ => rfl, Fin.cases true fun _ => false⟩
theorem act_flip0 {n} (b) (w : World n) : (Turn.flip0 n).act (cons b w) = cons (!b) w := by
  funext i; refine Fin.cases ?_ (fun i => ?_) i <;> simp [Turn.act, Turn.flip0, cons]
/-- things 0 and i change places -/
def Turn.front {n} (i : Fin (n + 1)) : Turn (n + 1) where
  order j := if j = i then 0 else if j = 0 then i else j
  back j := if j = i then 0 else if j = 0 then i else j
  back_order j := by grind
  order_back j := by grind
  flip _ := false
theorem act_front {n} (i : Fin (n + 1)) (b) (w : World n) : (Turn.front i).act (cons b w) i = b := by simp [Turn.act, Turn.front, cons]

/-! ### ways to answer, turned and shortened -/
def Tree.turned {n} (p : Turn n) : Tree n → Tree n
  | say b => say b
  | ask i no yes => if p.flip i then ask (p.order i) (yes.turned p) (no.turned p) else ask (p.order i) (no.turned p) (yes.turned p)
theorem turned_result {n} (p : Turn n) (t : Tree n) (w) : (t.turned p).result w = t.result (p.act w) := by
  induction t with
  | say b => rfl
  | ask i no yes hn hy => cases h : p.flip i <;> cases k : w (p.order i) <;> simp [Tree.turned, Tree.result, Turn.act, h, k] <;> first | exact hn | exact hy
theorem turned_asked {n} (p : Turn n) (t : Tree n) (w) : (t.turned p).asked w = t.asked (p.act w) := by
  induction t with
  | say b => rfl
  | ask i no yes hn hy => cases h : p.flip i <;> cases k : w (p.order i) <;> simp [Tree.turned, Tree.asked, Turn.act, h, k] <;> first | exact hn | exact hy
/-- the way when thing 0 is known to be b, as a way over the other things -/
def Tree.drop {n} (b : Bool) : Tree (n + 1) → Tree n
  | say c => say c
  | ask i no yes => Fin.cases (if b then yes.drop b else no.drop b) (fun j => ask j (no.drop b) (yes.drop b)) i
theorem drop_result {n} (b) (t : Tree (n + 1)) (w) : (t.drop b).result w = t.result (cons b w) := by
  induction t with
  | say c => rfl
  | ask i no yes hn hy =>
    refine Fin.cases ?_ (fun j => ?_) i
    · cases b <;> simp [Tree.drop, Tree.result, cons] <;> first | exact hn | exact hy
    · simp only [Tree.drop, Fin.cases_succ, Tree.result, hn, hy]; cases h : w j <;> simp [cons, h]
theorem drop_asked {n} (b) (t : Tree (n + 1)) (w) : (t.drop b).asked w ≤ t.asked (cons b w) := by
  induction t with
  | say c => exact Nat.le_refl _
  | ask i no yes hn hy =>
    refine Fin.cases ?_ (fun j => ?_) i
    · cases b <;> simp [Tree.drop, Tree.asked, cons] <;> omega
    · simp only [Tree.drop, Fin.cases_succ, Tree.asked]
      have : cons b w j.succ = w j := by simp [cons]
      rw [this]; split <;> omega

/-! ### counting -/
theorem count_zero {n} {f : World n → Bool} (h : count f = 0) (w) : f w = false := by
  rw [count_filter, List.length_eq_zero_iff, List.filter_eq_nil_iff] at h; simpa using h w (mem_worlds w)
theorem count_not {n} (f : World n → Bool) : count f + count (fun w => !f w) = 2 ^ n := by
  have a : ∀ w, (if f w then 1 else 0) + (if !f w then 1 else 0) = 1 := fun w => by cases f w <;> rfl
  rw [count, count, ← total_add]; simp only [a, total_const]; omega
theorem count_full {n} {f : World n → Bool} (h : count f = 2 ^ n) (w) : f w = true := by
  have := count_not f; have := count_zero (f := fun w => !f w) (by omega) w; simpa using this
theorem count_split {n} (f : World (n + 1) → Bool) : count f = count (fun w => f (cons false w)) + count (fun w => f (cons true w)) := rfl
/-- a way that never asks says one thing -/
theorem free {n} (t : Tree n) (h : total n t.asked = 0) : ∃ b, ∀ w, t.result w = b := by
  cases t with
  | say b => exact ⟨b, fun _ => rfl⟩
  | ask i no yes =>
    have := total_le (g := fun _ => 1) (h := (Tree.ask i no yes).asked) fun w => by simp only [Tree.asked]; omega
    rw [total_const, h] at this; have := Nat.two_pow_pos n; omega

/-! ### the first question of a cheapest way settles one half, and the number of yes worlds says how -/
theorem shape {n v} (t : Tree (n + 1)) (h0 : 0 < count t.result) (h1 : count t.result < 2 ^ (n + 1)) (hd : ¬ 2 ^ (v + 1) ∣ count t.result)
    (hc : total (n + 1) t.asked + 2 ^ (v + 1) ≤ 2 ^ (n + 1 + 1)) :
    ∃ (p : Turn (n + 1)) (u : Tree n), (∀ w, t.result (p.act (cons false w)) = decide (2 ^ n ≤ count t.result)) ∧ (∀ w, t.result (p.act (cons true w)) = u.result w) ∧
      (count u.result = 0 ∨ ¬ 2 ^ (v + 1) ∣ count u.result ∧ total n u.asked + 2 ^ (v + 1) ≤ 2 ^ (n + 1)) := by
  cases t with
  | say b =>
    rw [show (Tree.say (n := n + 1) b).result = fun _ => b from rfl, count_const] at h0 h1; cases b <;> simp at h0 h1
  | ask i no yes =>
    generalize hT : Tree.ask i no yes = T at *
    let p := Turn.front i
    let A := (no.turned p).drop false; let B := (yes.turned p).drop true
    have ra : ∀ w, T.result (p.act (cons false w)) = A.result w := fun w => by
      rw [drop_result, turned_result, ← hT, Tree.result, act_front]; rfl
    have rb : ∀ w, T.result (p.act (cons true w)) = B.result w := fun w => by
      rw [drop_result, turned_result, ← hT, Tree.result, act_front]; rfl
    have ca : ∀ w, 1 + A.asked w ≤ T.asked (p.act (cons false w)) := fun w => by
      have := drop_asked false (no.turned p) w; rw [turned_asked] at this; rw [← hT, Tree.asked, act_front]; simpa using this
    have cb : ∀ w, 1 + B.asked w ≤ T.asked (p.act (cons true w)) := fun w => by
      have := drop_asked true (yes.turned p) w; rw [turned_asked] at this; rw [← hT, Tree.asked, act_front]; simpa using this
    have ta := total_le ca; have tb := total_le cb
    rw [total_add, total_const] at ta tb
    have tt : total n (fun w => T.asked (p.act (cons false w))) + total n (fun w => T.asked (p.act (cons true w))) = total (n + 1) T.asked := total_rename p.ren T.asked
    have cc : count A.result + count B.result = count T.result := by
      have := count_rename p.ren T.result; rw [count_split] at this
      rw [← this, ← funext ra, ← funext rb]; rfl
    have e1 : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [Nat.pow_succ]; omega
    have e2 : 2 ^ (n + 1 + 1) = 2 * 2 ^ (n + 1) := by rw [Nat.pow_succ]; omega
    -- the half X says one thing, the half Y keeps the odd part; X is seen when thing 0 is x
    have main : ∀ (X Y : Tree n) (r : Turn (n + 1)), (∀ w, T.result (r.act (cons false w)) = X.result w) → (∀ w, T.result (r.act (cons true w)) = Y.result w) →
        count X.result + count Y.result = count T.result → total n X.asked + total n Y.asked + 2 ^ (v + 1) ≤ 2 ^ (n + 1) → ¬ 2 ^ (v + 1) ∣ count Y.result →
        ∃ (p : Turn (n + 1)) (u : Tree n), (∀ w, T.result (p.act (cons false w)) = decide (2 ^ n ≤ count T.result)) ∧ (∀ w, T.result (p.act (cons true w)) = u.result w) ∧
          (count u.result = 0 ∨ ¬ 2 ^ (v + 1) ∣ count u.result ∧ total n u.asked + 2 ^ (v + 1) ≤ 2 ^ (n + 1)) := by
      intro X Y r rx ry c k nd
      have l := lower Y.size Y v (Nat.le_refl _) nd
      obtain ⟨b, hb⟩ := free X (by omega)
      have cx : count X.result = if b then 2 ^ n else 0 := by rw [funext hb]; exact count_const b
      have cy := count_not Y.result
      cases b with
      | true => exact ⟨r, Y, fun w => by rw [rx, hb]; simp at cx; symm; simp; omega, ry, .inr ⟨nd, by omega⟩⟩
      | false =>
        simp at cx
        by_cases full : count Y.result = 2 ^ n
        · refine ⟨(Turn.flip0 n).then r, X, fun w => ?_, fun w => ?_, .inl cx⟩
          · rw [act_then, act_flip0, Bool.not_false, ry, count_full full]; symm; simp; omega
          · rw [act_then, act_flip0, Bool.not_true, rx]
        · exact ⟨r, Y, fun w => by rw [rx, hb]; symm; simp; omega, ry, .inr ⟨nd, by omega⟩⟩
    by_cases h : 2 ^ (v + 1) ∣ count B.result
    · have na : ¬ 2 ^ (v + 1) ∣ count A.result := fun k => hd (by rw [← cc]; exact Nat.dvd_add k h)
      exact main B A ((Turn.flip0 n).then p) (fun w => by rw [act_then, act_flip0, Bool.not_false, rb]) (fun w => by rw [act_then, act_flip0, Bool.not_true, ra]) (by omega) (by omega) na
    · exact main A B p ra rb cc (by omega) h

/-- two cheapest ways for equally many yes worlds: one answer table is the other, turned -/
theorem one_look : ∀ (n v : Nat) (t u : Tree n), count t.result = count u.result → 0 < count t.result → count t.result < 2 ^ n → ¬ 2 ^ (v + 1) ∣ count t.result →
    total n t.asked + 2 ^ (v + 1) ≤ 2 ^ (n + 1) → total n u.asked + 2 ^ (v + 1) ≤ 2 ^ (n + 1) → ∃ p : Turn n, ∀ w, u.result (p.act w) = t.result w
  | 0, v, t, u, _, h0, h1, _, _, _ => by simp at h1; omega
  | n + 1, v, t, u, e, h0, h1, hd, ht, hu => by
    obtain ⟨p, x, pa, pb, px⟩ := shape t h0 h1 hd ht
    obtain ⟨q, y, qa, qb, qy⟩ := shape u (e ▸ h0) (e ▸ h1) (e ▸ hd) hu
    have cp : ∀ (t : Tree (n + 1)) (p : Turn (n + 1)) (x : Tree n) (b : Bool), (∀ w, t.result (p.act (cons false w)) = b) → (∀ w, t.result (p.act (cons true w)) = x.result w) →
        count t.result = (if b then 2 ^ n else 0) + count x.result := fun t p x b h k => by
      have := count_rename p.ren t.result; rw [count_split] at this
      rw [← this, ← count_const (n := n) b, ← funext h, ← funext k]; rfl
    have c1 := cp t p x _ pa pb; have c2 := cp u q y _ qa qb
    rw [← e] at c2 qa
    have cxy : count x.result = count y.result := by omega
    have r : ∃ r : Turn n, ∀ w, y.result (r.act w) = x.result w := by
      by_cases z : count x.result = 0
      · exact ⟨Turn.same n, fun w => by rw [count_zero (f := x.result) z, count_zero (f := y.result) (by omega)]⟩
      by_cases f : count x.result = 2 ^ n
      · exact ⟨Turn.same n, fun w => by rw [count_full (f := x.result) f, count_full (f := y.result) (by omega)]⟩
      have := count_not x.result
      have ⟨nx, kx⟩ := px.resolve_left z; have ⟨_, ky⟩ := qy.resolve_left (cxy ▸ z)
      exact one_look n v x y cxy (by omega) (by omega) nx kx ky
    obtain ⟨r, hr⟩ := r
    refine ⟨(p.inv.then r.lift).then q, fun w => ?_⟩
    rw [act_then, act_then]
    have back := act_inv p w
    rw [← cons_eta (p.inv.act w)] at back ⊢
    cases hb : p.inv.act w 0 with
    | false => rw [hb] at back; rw [act_lift, qa]; rw [← pa, back]
    | true => rw [hb] at back; rw [act_lift, qb, hr, ← pb, back]

/-! ### the four statements -/
theorem exact_power : ∀ m : Nat, 0 < m → ∃ v, 2 ^ v ∣ m ∧ ¬ 2 ^ (v + 1) ∣ m := by
  intro m; induction m using Nat.strongRecOn with
  | ind m ih =>
    intro h
    by_cases e : 2 ∣ m
    · obtain ⟨k, rfl⟩ := e; obtain ⟨v, a, b⟩ := ih k (by omega) (by omega)
      refine ⟨v + 1, ?_, fun c => b ?_⟩
      · rw [Nat.pow_succ, Nat.mul_comm]; exact Nat.mul_dvd_mul_left 2 a
      · rw [Nat.pow_succ, Nat.mul_comm] at c; exact Nat.dvd_of_mul_dvd_mul_left (by omega) c
    · exact ⟨0, by simp, by simpa using e⟩
theorem least_one {n P Q} {f : World n → Bool} (a : Least f P) (b : Least f Q) : P = Q := Nat.le_antisymm (a.2 _ b.1) (b.2 _ a.1)
def Renaming.undo {n} (s : Renaming n) : Renaming n := ⟨s.back, s.to, s.to_back, s.back_to⟩
theorem idea_of_look {n} {f : World n → Bool} {s r : Renaming n} (p : Turn n) (h : ∀ w, f (r.to (p.act w)) = f (s.to w)) : SameIdea f s r :=
  ⟨p, (s.undo.then p.ren).then r, fun w => (h (s.back w)).trans (by rw [s.to_back]), fun w => by
    show _ = r.to (p.act (s.back (s.to w))); rw [s.back_to]⟩

theorem all_best_alike : AllBestAlike := by
  rintro n f s r ⟨t, ht, lt⟩ ⟨u, hu, lu⟩
  have ct : count t.result = count f := by rw [funext ht, count_rename]
  have cu : count u.result = count f := by rw [funext hu, count_rename]
  have flat : ∀ b, (∀ w, f w = b) → SameIdea f s r := fun b h => idea_of_look (Turn.same n) fun w => by rw [h, h]
  by_cases z : count f = 0
  · exact flat _ (count_zero z)
  by_cases o : count f = 2 ^ n
  · exact flat _ (count_full o)
  have := count_not f
  obtain ⟨v, a, b⟩ := exact_power (count f) (by omega)
  have P := price_formula n v f (by omega) (by omega) a b
  have k : 2 ^ (v + 1) ≤ 2 ^ (n + 1) := by have := Nat.le_of_dvd (by omega) a; rw [Nat.pow_succ, Nat.pow_succ]; omega
  have e1 := least_one lt P; have e2 := least_one lu P
  obtain ⟨p, hp⟩ := one_look n v t u (by omega) (by omega) (by omega) (ct ▸ b) (by omega) (by omega)
  exact idea_of_look p fun w => by rw [← hu, hp, ht]

theorem alike_is_best : AlikeIsBest := by
  rintro n f s r ⟨t, ht, lt⟩ ⟨p, q, hq, h⟩
  refine ⟨t.turned p.inv, fun w => ?_, ?_⟩
  · rw [turned_result, ht, ← hq, ← h, act_inv]
  · rw [show (t.turned p.inv).asked = fun w => t.asked (p.inv.act w) from funext (turned_asked p.inv t)]
    exact (total_rename p.inv.ren t.asked).symm ▸ lt

theorem best_exists : BestExists := by
  intro n f
  have ⟨P, hP⟩ : ∃ P, Least f P := by
    by_cases z : count f = 0
    · exact ⟨0, constants_free n f (.inl z)⟩
    by_cases o : count f = 2 ^ n
    · exact ⟨0, constants_free n f (.inr o)⟩
    have := count_not f
    obtain ⟨v, a, b⟩ := exact_power (count f) (by omega)
    exact ⟨_, price_formula n v f (by omega) (by omega) a b⟩
  obtain ⟨s, t, h, e⟩ := hP.1
  exact ⟨s, t, h, e ▸ hP⟩

/-- on two things: the question "is thing 0 true" as it stands, and with thing 0 renamed to "exactly one of the two" -/
def mixed : Renaming 2 where
  to w := fun i => if i = 0 then xor (w 0) (w 1) else w 1
  back w := fun i => if i = 0 then xor (w 0) (w 1) else w 1
  back_to w := by funext i; by_cases h : i = 0 <;> simp [h]; congr; omega
  to_back w := by funext i; by_cases h : i = 0 <;> simp [h]; congr; omega
theorem not_all_alike : NotAllAlike := by
  refine ⟨2, fun w => w 0, ⟨id, id, fun _ => rfl, fun _ => rfl⟩, mixed, ⟨.ask 0 (.say false) (.say true), fun w => ?_, ?_⟩, ?_⟩
  · cases h : w 0 <;> simp [Tree.result, h]
  · exact price_formula 2 1 (fun w => w 0) (by decide) (by decide) (by decide) (by decide)
  · rintro ⟨p, q, hq, h⟩
    have k : ∀ w : World 2, xor (p.act w 0) (p.act w 1) = w 0 := fun w => by
      have := congrFun (h w) 0; have := hq w; simp_all [mixed]
    have ne : p.order 0 ≠ p.order 1 := fun e => by have := congrArg p.back e; rw [p.back_order, p.back_order] at this; exact absurd this (by decide)
    have a := k fun _ => false; have b := k fun i => decide (i = 1)
    simp only [Turn.act] at a b
    have : (p.order 0 = 0 ∧ p.order 1 = 1) ∨ (p.order 0 = 1 ∧ p.order 1 = 0) := by omega
    rcases this with ⟨x, y⟩ | ⟨x, y⟩ <;> simp [x, y] at a b <;> cases c : p.flip 0 <;> cases d : p.flip 1 <;> simp_all

end AxiomViews

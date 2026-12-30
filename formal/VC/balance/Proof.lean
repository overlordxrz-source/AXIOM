import Spec
namespace AxiomBalance
open Grp
variable {V G : Type} [Grp G]

theorem mul_inv (a : G) : mul a (inv a) = one := by
  have h : mul (inv (inv a)) (inv a) = one := inv_mul (inv a)
  calc mul a (inv a) = mul one (mul a (inv a)) := (one_mul _).symm
    _ = mul (mul (inv (inv a)) (inv a)) (mul a (inv a)) := by rw [h]
    _ = mul (inv (inv a)) (mul (mul (inv a) a) (inv a)) := by rw [assoc, assoc]
    _ = one := by rw [inv_mul, one_mul, h]

theorem mul_one (a : G) : mul a one = a := by rw [← inv_mul a, ← assoc, mul_inv, one_mul]

theorem cancel {c a b : G} (h : mul c a = mul c b) : a = b := by
  have := congrArg (mul (inv c)) h
  rwa [← assoc, ← assoc, inv_mul, one_mul, one_mul] at this

theorem eq_of_mul_inv {a b : G} (h : mul a (inv b) = one) : a = b := by
  have := congrArg (fun x => mul x b) h
  simpa only [assoc, inv_mul, mul_one, one_mul] using this

theorem inv_eq {a b : G} (h : mul a b = one) : b = inv a :=
  cancel (c := a) (h.trans (mul_inv a).symm)

variable {E : V → V → Prop} {r : V → V → G}

def Walk.append : {a b c : V} → Walk E a b → Walk E b c → Walk E a c
  | _, _, _, .nil _, w => w
  | _, _, _, .cons h v, w => .cons h (v.append w)

theorem prod_append : {a b c : V} → (v : Walk E a b) → (w : Walk E b c) → prod r (v.append w) = mul (prod r v) (prod r w)
  | _, _, _, .nil _, w => (one_mul _).symm
  | _, _, _, .cons h v, w => by simp only [Walk.append, prod, prod_append v w, assoc]

theorem back_walk (S : Setting E r) : {a b : V} → (w : Walk E a b) → ∃ v : Walk E b a, prod r v = inv (prod r w)
  | a, _, .nil _ => ⟨.nil a, inv_eq (one_mul one)⟩
  | a, _, .cons (b := b) h w => by
      obtain ⟨v, hv⟩ := back_walk S w
      refine ⟨v.append (.cons (S.symm _ _ h) (.nil a)), inv_eq ?_⟩
      rw [prod_append, hv]
      simp only [prod, S.back _ _ h, mul_one]
      rw [assoc, ← assoc (prod r w), mul_inv, one_mul, mul_inv]

theorem along {p : V → G} (hp : Weights E r p) : {a b : V} → (w : Walk E a b) → p b = mul (p a) (prod r w)
  | _, _, .nil _ => (mul_one _).symm
  | _, _, .cons h w => by rw [along hp w, hp _ _ h, prod, assoc]

theorem loop_test : LoopTest := by
  intro V G _ E r ⟨o⟩ S
  constructor
  · intro ⟨p, hp⟩ a w
    exact cancel (c := p a) ((along hp w).symm.trans (mul_one _).symm)
  · intro H
    refine ⟨fun v => prod r (Classical.choice (S.conn o v)), fun a b h => ?_⟩
    obtain ⟨v, hv⟩ := back_walk S (Classical.choice (S.conn o b))
    have := H o ((Classical.choice (S.conn o a)).append (.cons h v))
    rw [prod_append, prod, hv, ← assoc] at this
    exact (eq_of_mul_inv this).symm

theorem one_scale : OneScale := by
  intro V G _ E r S p q hp hq
  rcases Classical.em (Nonempty V) with ⟨⟨o⟩⟩ | h
  · refine ⟨mul (q o) (inv (p o)), fun v => ?_⟩
    obtain ⟨w⟩ := S.conn o v
    rw [along hq w, along hp w, assoc, ← assoc (inv (p o)), inv_mul, one_mul]
  · exact ⟨one, fun v => (h ⟨v⟩).elim⟩

theorem has_weights (x : G) : ∃ p, Weights (fun a b : Bool => a ≠ b) (fun a _ => bif a then inv x else x) p := by
  refine ⟨fun b => bif b then x else one, ?_⟩
  intro a b h
  cases a <;> cases b
  · exact absurd rfl h
  · exact (one_mul x).symm
  · exact (mul_inv x).symm
  · exact absurd rfl h

theorem bridge_matters : BridgeMatters := by
  intro G _ x y hxy
  refine ⟨_, _, rfl, rfl, has_weights x, has_weights y, ?_⟩
  intro p q hp hq ⟨c, hc⟩
  have h1 : p true = mul (p false) x := hp false true (by decide)
  have h2 : q true = mul (q false) y := hq false true (by decide)
  rw [hc, hc, h1, ← assoc] at h2
  exact hxy (cancel h2)

/-- Added after a blind reading of the statement: connection alone is enough; no return edge or inverse ratio is needed. -/
theorem loop_test_conn (V G : Type) [Grp G] (E : V → V → Prop) (r : V → V → G) (o : V) (conn : ∀ a b, Nonempty (Walk E a b)) :
    (∃ p, Weights E r p) ↔ ∀ (a : V) (w : Walk E a a), prod r w = one := by
  constructor
  · intro ⟨p, hp⟩ a w
    exact cancel (c := p a) ((along hp w).symm.trans (mul_one _).symm)
  · intro H
    refine ⟨fun v => prod r (Classical.choice (conn o v)), fun a b h => ?_⟩
    obtain ⟨v⟩ := conn b o
    have h1 := H o ((Classical.choice (conn o a)).append (.cons h v))
    have h2 := H o ((Classical.choice (conn o b)).append v)
    rw [prod_append, prod, ← assoc] at h1
    rw [prod_append] at h2
    have h3 := congrArg (fun x => mul x (inv (prod r v))) (h2.trans h1.symm)
    simpa only [assoc, mul_inv, mul_one] using h3

end AxiomBalance
#print axioms AxiomBalance.loop_test
#print axioms AxiomBalance.one_scale
#print axioms AxiomBalance.bridge_matters
#print axioms AxiomBalance.loop_test_conn

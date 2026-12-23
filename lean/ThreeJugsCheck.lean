import Mathlib.Tactic

/-!
Machine-checked parts of the three-jug paper: the two-pour lemma, the first steps of the
six corner paths, and the case arithmetic of the upper bound. The graph argument that joins
these parts (counting states on a path) is NOT formalized here.
States are triples of integers, `pour` is the pouring rule.
-/

namespace ThreeJugs

/-- amount moved when pouring content `x` into a jug with content `y` and capacity `c` -/
def amt (x y c : ℤ) : ℤ := min x (c - y)

/-- Pour from the first jug of a pair to the second: new contents. -/
def pour (x y c : ℤ) : ℤ × ℤ := (x - amt x y c, y + amt x y c)

/-- Two-pour lemma. Jugs x, y, z with capacities X, Y, Z; the target has x empty, y full, z = w.
First pour x→y; then either x is empty and z→y gives the target, or y is full and x→z does. -/
theorem two_pours {X Y Z x y z w : ℤ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (hxX : x ≤ X) (hyY : y ≤ Y) (hzZ : z ≤ Z) (hw : 0 ≤ w) (hwZ : w ≤ Z)
    (hsum : x + y + z = Y + w) :
    (x - amt x y Y = 0 ∧ pour z (y + amt x y Y) Y = (w, Y)) ∨
    (y + amt x y Y = Y ∧ pour (x - amt x y Y) z Z = (0, w)) := by
  unfold pour amt
  rcases le_total x (Y - y) with h | h
  · left
    rw [min_eq_left h]
    refine ⟨by ring, ?_⟩
    have : min z (Y - (y + x)) = Y - (y + x) := min_eq_right (by omega)
    rw [this]; ext <;> simp <;> omega
  · right
    rw [min_eq_right h]
    refine ⟨by ring, ?_⟩
    have : min (x - (Y - y)) (Z - z) = x - (Y - y) := min_eq_left (by omega)
    rw [this]; ext <;> simp <;> omega

/-- Number of states on small cycles (contents integer). -/
def small (S C T : ℤ) : ℤ := 3 * max 0 (2 * C - T - 1) + 3 * max 0 (2 * C - (S - T) - 1)

/-- Inequality (*): 3 E ≤ 4 (A+B) + 2. -/
theorem E_bound (A B C T : ℤ) :
    3 * (A + B + C - small (A + B + C) C T) ≤ 4 * (A + B) + 2 := by
  unfold small; omega

section regular
variable {A B C T : ℤ} (hAB : B < A) (hBC : C < B) (hC : 1 ≤ C) (h1 : A < T) (h2 : T < B + C)
include hAB hBC hC h1 h2

/-- c1 = (0,B,T-B) → (B,0,T-B) → (B,T-B,0) → (B-C,T-B,C); all but c1 have one extreme jug. -/
theorem path_c1 (hd : 2 * T ≤ A + B + C) :
    pour B 0 A = (0, B) ∧ pour (T - B) 0 B = (0, T - B) ∧ pour B 0 C = (B - C, C) ∧
    (0 < B ∧ B < A) ∧ (0 < T - B ∧ T - B < C ∧ T - B < B) ∧ (0 < B - C ∧ B - C < A) := by
  unfold pour amt
  refine ⟨?_, ?_, ?_, by omega, by omega, by omega⟩ <;> ext <;> simp <;> omega

/-- c4 = (A,0,T-A) → (A-B,B,T-A) → (A-B,B+T-A-C,C) → (A-B+C,B+T-A-C,0). -/
theorem path_c4 (hd : 2 * T ≤ A + B + C) :
    pour A 0 B = (A - B, B) ∧ pour B (T - A) C = (B + T - A - C, C) ∧
    pour C (A - B) A = (0, A - B + C) ∧
    (0 < A - B ∧ A - B < A) ∧ (0 < T - A ∧ T - A < C) ∧
    (0 < B + T - A - C ∧ B + T - A - C < B) ∧ (0 < A - B + C ∧ A - B + C < A) := by
  unfold pour amt
  refine ⟨?_, ?_, ?_, by omega, by omega, by omega, by omega⟩ <;> ext <;> simp <;> omega

/-- second states of the paths from c0, c5, c2, c3 are regular. -/
theorem second_states (hd : 2 * T ≤ A + B + C) :
    pour C 0 A = (0, C) ∧ pour C 0 B = (0, C) ∧ pour B 0 C = (B - C, C) ∧ pour A 0 C = (A - C, C) ∧
    (0 < T - C ∧ T - C < B) ∧ (0 < T - B ∧ T - B < A) ∧ (0 < T - A ∧ T - A < B) ∧
    (0 < A - C ∧ A - C < A) := by
  unfold pour amt
  refine ⟨?_, ?_, ?_, ?_, by omega, by omega, by omega, by omega⟩ <;> ext <;> simp <;> omega
end regular

/-- The bound of Theorem 1. -/
def bd (A : ℤ) : ℤ := max (2 * ((A + 1) / 2)) (2 * ((2 * A - 4) / 3))

/-- Case arithmetic of the hexagon case `A > B > C`. `o` is the number of states on the two other
paths, `p`, `q` the numbers of states on the two paths that do not contain c1 or c4 when the target
lies on the path c1c4. The hypotheses are exactly the facts proved by tracing. -/
theorem hexagon_arith {A B C T n o : ℤ} (hAB : B < A) (hBC : C < B) (hC : 1 ≤ C)
    (h1 : A < T) (h2 : T < B + C) (hd : 2 * T ≤ A + B + C)
    (hn : 2 * n ≤ (A + B + C - small (A + B + C) C T) - o + 3)
    (ho : 8 ≤ o ∧ (2 * C - T ≥ 1 → 9 ≤ o) ∨
      ∃ p q, o = p + q ∧ 3 ≤ p ∧ 3 ≤ q ∧ (T ≠ 2 * C → 4 ≤ p) ∧ (T < 2 * C → 6 ≤ p) ∧
        (A + B + C - T ≠ 2 * C → 4 ≤ q) ∧ (A + B + C - T < 2 * C → 6 ≤ q) ∧
        (T = 2 * C → B = A - 1 → A + B + C - T = 2 * C + 2 → 5 ≤ q)) :
    n ≤ bd A := by
  unfold bd; unfold small at hn
  rcases ho with ⟨h8, h9⟩ | ⟨p, q, rfl, hp, hq, h3, h4, h5, h6, h7⟩ <;> omega

end ThreeJugs

import Std

namespace LawfulHistory

/-- A surviving old logical index cannot alias the slot written by append. -/
theorem surviving_slot_ne_write {k n j : Nat} (_hk : 0 < k)
    (hlo : n + 1 - k ≤ j) (hjn : j < n) : j % k ≠ n % k := by
  intro heq
  have hdiff : n - j < k := by omega
  have hzero : (n - j) % k = 0 :=
    Nat.sub_mod_eq_zero_of_mod_eq heq.symm
  rw [Nat.mod_eq_of_lt hdiff] at hzero
  omega

/-- A retained window of at most k consecutive indices has no slot aliases. -/
theorem retained_slots_injective {k n i j : Nat} (_hk : 0 < k)
    (hiLo : n - k ≤ i) (hiHi : i < n)
    (hjLo : n - k ≤ j) (hjHi : j < n)
    (heq : i % k = j % k) : i = j := by
  have hij : i - j < k := by omega
  have hji : j - i < k := by omega
  have hz1 : (i - j) % k = 0 := Nat.sub_mod_eq_zero_of_mod_eq heq
  have hz2 : (j - i) % k = 0 := Nat.sub_mod_eq_zero_of_mod_eq heq.symm
  rw [Nat.mod_eq_of_lt hij] at hz1
  rw [Nat.mod_eq_of_lt hji] at hz2
  omega

end LawfulHistory

#print axioms LawfulHistory.surviving_slot_ne_write
#print axioms LawfulHistory.retained_slots_injective

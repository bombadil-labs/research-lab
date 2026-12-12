import Std

namespace LawfulParity

def parity (n : Int) : Int := n % 2
def SameParity (a b : Int) : Prop := parity a = parity b

theorem parity_add (a b : Int) :
    parity (a + b) = parity (parity a + parity b) := by
  exact Int.add_emod a b 2

theorem parity_mul (a b : Int) :
    parity (a * b) = parity (parity a * parity b) := by
  exact Int.mul_emod a b 2

theorem addition_respects {a a' b b' : Int}
    (ha : SameParity a a') (hb : SameParity b b') :
    SameParity (a + b) (a' + b') := by
  change parity a = parity a' at ha
  change parity b = parity b' at hb
  change parity (a + b) = parity (a' + b')
  rw [parity_add a b, parity_add a' b', ha, hb]

theorem multiplication_respects {a a' b b' : Int}
    (ha : SameParity a a') (hb : SameParity b b') :
    SameParity (a * b) (a' * b') := by
  change parity a = parity a' at ha
  change parity b = parity b' at hb
  change parity (a * b) = parity (a' * b')
  rw [parity_mul a b, parity_mul a' b', ha, hb]

theorem halving_counterexample :
    SameParity 0 2 ∧ ¬ SameParity (0 / 2) (2 / 2) := by
  unfold SameParity parity
  decide

/-- Even an arbitrary operation on integer-coded parity states cannot implement halving. -/
theorem no_exact_halving :
    ¬ ∃ f : Int → Int, ∀ n : Int, f (parity n) = parity (n / 2) := by
  rintro ⟨f, hf⟩
  have hzero : f 0 = 0 := hf 0
  have hone : f 0 = 1 := hf 2
  omega

end LawfulParity

#print axioms LawfulParity.addition_respects
#print axioms LawfulParity.multiplication_respects
#print axioms LawfulParity.halving_counterexample
#print axioms LawfulParity.no_exact_halving

import Std
import Modulo

namespace LawfulHistory

/- The reference is an indexed suffix: Valid says precisely which indices
   contain values. The implementation stores exactly k optional array cells. -/
structure Ref (α : Type) where
  count : Nat
  values : Nat → Option α

structure Ring (α : Type) (k : Nat) where
  count : Nat
  cells : Vector (Option α) k

inductive Reply (α : Type) where
  | expired
  | available (value : α)
  | notYet
  deriving DecidableEq, Repr

def Valid (k : Nat) (s : Ref α) : Prop :=
  ∀ j, s.values j ≠ none ↔ s.count - k ≤ j ∧ j < s.count

def refInit : Ref α := ⟨0, fun _ => none⟩
def ringInit (k : Nat) : Ring α k := ⟨0, Vector.replicate k none⟩

def refAppend (k : Nat) (s : Ref α) (v : α) : Ref α :=
  ⟨s.count + 1, fun j =>
    if j = s.count then some v
    else if s.count + 1 - k ≤ j then s.values j else none⟩

def ringAppend (hk : 0 < k) (s : Ring α k) (v : α) : Ring α k :=
  ⟨s.count + 1, s.cells.set (s.count % k) (some v) (Nat.mod_lt _ hk)⟩

def readAt (k n : Nat) (values : Nat → Option α) (j : Nat) : Reply α :=
  if j < n - k then .expired
  else if n ≤ j then .notYet
  else match values j with
    | some v => .available v
    | none => .notYet -- Unreachable on a valid retained index.

def refRead (k : Nat) (s : Ref α) (j : Nat) := readAt k s.count s.values j
def ringRead (hk : 0 < k) (s : Ring α k) (j : Nat) :=
  readAt k s.count (fun i => s.cells[i % k]'(Nat.mod_lt _ hk)) j

def Related (hk : 0 < k) (a : Ref α) (r : Ring α k) : Prop :=
  a.count = r.count ∧ ∀ j, a.count - k ≤ j → j < a.count →
    a.values j = r.cells[j % k]'(Nat.mod_lt _ hk)

theorem initial_valid : Valid k (refInit : Ref α) := by
  intro j
  simp [refInit]

theorem initial_related (hk : 0 < k) :
    Related hk (refInit : Ref α) (ringInit k) := by
  constructor
  · rfl
  · intro j _ hj
    simp [refInit] at hj

theorem append_valid {a : Ref α} (hk : 0 < k) (hv : Valid k a) (v : α) :
    Valid k (refAppend k a v) := by
  intro j
  by_cases he : j = a.count
  · subst j
    simp [refAppend]
    omega
  · by_cases hl : a.count + 1 - k ≤ j
    · simp only [refAppend, ite_eq_right he, ite_eq_left hl]
      rw [hv j]
      omega
    · simp only [refAppend, ite_eq_right he, ite_eq_right hl]
      simp only [ne_eq, not_true_eq_false, false_iff, not_and]
      omega

theorem append_related {a : Ref α} {r : Ring α k}
    (hk : 0 < k) (hr : Related hk a r) (v : α) :
    Related hk (refAppend k a v) (ringAppend hk r v) := by
  rcases hr with ⟨hc, hr⟩
  constructor
  · simp [refAppend, ringAppend, hc]
  · intro j hlo hhi
    change a.count + 1 - k ≤ j at hlo
    change j < a.count + 1 at hhi
    by_cases he : j = a.count
    · subst j
      simp [refAppend, ringAppend, hc]
    · have hold : j < a.count := by omega
      have hloOld : a.count - k ≤ j := by omega
      have hm : r.count % k ≠ j % k := by
        rw [← hc]
        exact Ne.symm (surviving_slot_ne_write hk hlo hold)
      simp only [refAppend, ite_eq_right he, ite_eq_left hlo, ringAppend,
        Vector.getElem_set, ite_eq_right hm]
      exact hr j hloOld hold

theorem read_related (hk : 0 < k) (hr : Related hk a r) (j : Nat) :
    refRead k a j = ringRead hk r j := by
  rcases hr with ⟨hc, hr⟩
  unfold refRead ringRead readAt
  by_cases hlo : j < a.count - k
  · simp [← hc, hlo]
  · by_cases hhi : a.count ≤ j
    · simp [← hc, hlo, hhi]
    · have hval := hr j (by omega) (by omega)
      simp [← hc, hlo, hhi, hval]

theorem appended_available (hk : 0 < k) (s : Ref α) (v : α) :
    refRead k (refAppend k s v) s.count = .available v := by
  have hlow : ¬s.count < s.count + 1 - k := by omega
  simp [refRead, readAt, refAppend, hlow]

theorem expired_read (s : Ref α) (hj : j < s.count - k) :
    refRead k s j = .expired := by
  simp [refRead, readAt, hj]

theorem future_read (s : Ref α) (hj : s.count ≤ j) :
    refRead k s j = .notYet := by
  have hlo : ¬j < s.count - k := by omega
  simp [refRead, readAt, hlo, hj]

theorem retained_available (s : Ref α) (hv : Valid k s)
    (hlo : s.count - k ≤ j) (hhi : j < s.count) :
    ∃ v, refRead k s j = .available v := by
  have hs := (hv j).2 ⟨hlo, hhi⟩
  cases he : s.values j with
  | none => exact False.elim (hs he)
  | some v =>
    exact ⟨v, by simp [refRead, readAt, Nat.not_lt.mpr hlo,
      Nat.not_le.mpr hhi, he]⟩

theorem retained_old_value (s : Ref α)
    (hlo : s.count + 1 - k ≤ j) (hhi : j < s.count) (v : α) :
    (refAppend k s v).values j = s.values j := by
  have he : j ≠ s.count := by omega
  simp only [refAppend, ite_eq_right he, ite_eq_left hlo]

theorem retained_count_le_capacity (n k : Nat) :
    (List.range' (n-k) (min n k)).length ≤ k := by
  simp only [List.length_range']
  exact Nat.min_le_right _ _

inductive Action (α : Type) where
  | append (value : α)
  | poll
  deriving Repr

inductive Event (α : Type) where
  | value (index : Nat) (value : α)
  | gap (index : Nat)
  deriving DecidableEq, Repr

inductive Observation (α : Type) where
  | assigned (index : Nat)
  | polled (event : Option (Event α))
  deriving DecidableEq, Repr

def advance (j : Nat) : Reply α → Nat × Option (Event α)
  | .expired => (j+1, some (.gap j))
  | .available v => (j+1, some (.value j v))
  | .notYet => (j, none)

def stepRef (k : Nat) (s : Ref α × Nat) : Action α →
    (Ref α × Nat) × Observation α
  | .append v => ((refAppend k s.1 v, s.2), .assigned s.1.count)
  | .poll => let p := advance s.2 (refRead k s.1 s.2)
             ((s.1, p.1), .polled p.2)

def stepRing (hk : 0 < k) (s : Ring α k × Nat) : Action α →
    (Ring α k × Nat) × Observation α
  | .append v => ((ringAppend hk s.1 v, s.2), .assigned s.1.count)
  | .poll => let p := advance s.2 (ringRead hk s.1 s.2)
             ((s.1, p.1), .polled p.2)

def Connected (hk : 0 < k) (a : Ref α × Nat) (r : Ring α k × Nat) :=
  Related hk a.1 r.1 ∧ a.2 = r.2

theorem step_agreement {a : Ref α × Nat} {r : Ring α k × Nat}
    (hk : 0 < k) (h : Connected hk a r) (act : Action α) :
    Connected hk (stepRef k a act).1 (stepRing hk r act).1 ∧
      (stepRef k a act).2 = (stepRing hk r act).2 := by
  rcases h with ⟨hr, hj⟩
  cases act with
  | append v =>
    exact ⟨⟨append_related hk hr v, hj⟩, congrArg Observation.assigned hr.1⟩
  | poll =>
    have he : advance a.2 (refRead k a.1 a.2) =
        advance r.2 (ringRead hk r.1 r.2) := by
      rw [read_related hk hr, hj]
    exact ⟨⟨hr, congrArg Prod.fst he⟩,
      congrArg (fun p : Nat × Option (Event α) => Observation.polled p.2) he⟩

def runRef (k : Nat) (s : Ref α × Nat) : List (Action α) →
    (Ref α × Nat) × List (Observation α)
  | [] => (s, [])
  | a :: rest =>
    let p := stepRef k s a
    let q := runRef k p.1 rest
    (q.1, p.2 :: q.2)

def runRing (hk : 0 < k) (s : Ring α k × Nat) : List (Action α) →
    (Ring α k × Nat) × List (Observation α)
  | [] => (s, [])
  | a :: rest =>
    let p := stepRing hk s a
    let q := runRing hk p.1 rest
    (q.1, p.2 :: q.2)

theorem run_agreement {a : Ref α × Nat} {r : Ring α k × Nat}
    (hk : 0 < k) (acts : List (Action α))
    (h : Connected hk a r) :
    Connected hk (runRef k a acts).1 (runRing hk r acts).1 ∧
      (runRef k a acts).2 = (runRing hk r acts).2 := by
  induction acts generalizing a r with
  | nil => exact ⟨h, rfl⟩
  | cons act rest ih =>
    obtain ⟨hs, ho⟩ := step_agreement hk h act
    obtain ⟨hf, ht⟩ := ih hs
    exact ⟨hf, by simp only [runRef, runRing, ho, ht]⟩

theorem initial_trace_agreement (hk : 0 < k) (acts : List (Action α)) :
    (runRef k (refInit, 0) acts).2 =
      (runRing hk (ringInit k, 0) acts).2 :=
  (run_agreement hk acts ⟨initial_related hk, rfl⟩).2

theorem run_valid (hk : 0 < k) (s : Ref α × Nat)
    (hv : Valid k s.1) (acts : List (Action α)) :
    Valid k (runRef k s acts).1.1 := by
  induction acts generalizing s with
  | nil => exact hv
  | cons act rest ih =>
    apply ih
    cases act with
    | append v => exact append_valid hk hv v
    | poll => exact hv

theorem initial_run_valid (hk : 0 < k) (acts : List (Action α)) :
    Valid k (runRef k (refInit, 0) acts).1.1 :=
  run_valid hk _ initial_valid acts

theorem initial_ring_retained_available (hk : 0 < k)
    (acts : List (Action α)) (j : Nat)
    (hlo : (runRing hk (ringInit k, 0) acts).1.1.count - k ≤ j)
    (hhi : j < (runRing hk (ringInit k, 0) acts).1.1.count) :
    ∃ v, ringRead hk (runRing hk (ringInit k, 0) acts).1.1 j = .available v := by
  have hr := (run_agreement (a := (refInit, 0)) (r := (ringInit k, 0))
    hk acts ⟨initial_related hk, rfl⟩).1.1
  obtain ⟨v, hv⟩ := retained_available _ (initial_run_valid hk acts)
    (by simpa only [hr.1] using hlo) (by simpa only [hr.1] using hhi)
  exact ⟨v, (read_related hk hr j).symm.trans hv⟩

end LawfulHistory

#print axioms LawfulHistory.initial_trace_agreement
#print axioms LawfulHistory.append_valid
#print axioms LawfulHistory.appended_available
#print axioms LawfulHistory.initial_run_valid
#print axioms LawfulHistory.initial_ring_retained_available

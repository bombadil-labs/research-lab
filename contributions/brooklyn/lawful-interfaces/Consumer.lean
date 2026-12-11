import Main

namespace LawfulHistory

/-- Only consumer Value/Gap reports contribute an index. -/
def reportIndex : Observation α → Option Nat
  | .assigned _ => none
  | .polled none => none
  | .polled (some (.value j _)) => some j
  | .polled (some (.gap j)) => some j

def reportIndices (trace : List (Observation α)) : List Nat :=
  trace.filterMap reportIndex

theorem reportIndices_cons (o : Observation α) (os : List (Observation α)) :
    reportIndices (o :: os) = reportIndices [o] ++ reportIndices os := by
  simp only [reportIndices, List.filterMap_cons, List.filterMap_nil]
  cases reportIndex o <;> rfl

/-- A single action either preserves the cursor or reports it and increments. -/
theorem step_report_range (k : Nat) (s : Ref α × Nat) (act : Action α) :
    List.range s.2 ++ reportIndices [(stepRef k s act).2] =
      List.range (stepRef k s act).1.2 := by
  cases act with
  | append v => simp [stepRef, reportIndices, reportIndex]
  | poll =>
    cases hr : refRead k s.1 s.2 <;>
      simp [stepRef, hr, advance, reportIndices, reportIndex, List.range_succ]

/-- General-start invariant avoids subtracting cursors or reasoning about gaps. -/
theorem run_report_range (k : Nat) (s : Ref α × Nat) (acts : List (Action α)) :
    List.range s.2 ++ reportIndices (runRef k s acts).2 =
      List.range (runRef k s acts).1.2 := by
  induction acts generalizing s with
  | nil => simp [runRef, reportIndices]
  | cons act rest ih =>
    change List.range s.2 ++
      reportIndices ((stepRef k s act).2 :: (runRef k (stepRef k s act).1 rest).2) = _
    rw [reportIndices_cons, ← List.append_assoc, step_report_range]
    exact ih (stepRef k s act).1

theorem initial_report_range (k : Nat) (acts : List (Action α)) :
    reportIndices (runRef k (refInit, 0) acts).2 =
      List.range (runRef k (refInit, 0) acts).1.2 := by
  simpa using run_report_range k (refInit, 0) acts

theorem initial_report_strictly_increasing (k : Nat) (acts : List (Action α)) :
    (reportIndices (runRef k (refInit, 0) acts).2).Pairwise (· < ·) := by
  rw [initial_report_range]
  exact List.pairwise_lt_range

theorem initial_report_unique (k : Nat) (acts : List (Action α)) :
    (reportIndices (runRef k (refInit, 0) acts).2).Nodup := by
  rw [initial_report_range]
  exact List.nodup_range

theorem ring_initial_report_range (hk : 0 < k) (acts : List (Action α)) :
    reportIndices (runRing hk (ringInit k, 0) acts).2 =
      List.range (runRing hk (ringInit k, 0) acts).1.2 := by
  have h := run_agreement hk acts
    (a := (refInit, 0)) (r := (ringInit k, 0)) ⟨initial_related hk, rfl⟩
  rw [← h.2, ← h.1.2]
  exact initial_report_range k acts

theorem ring_initial_report_strictly_increasing (hk : 0 < k)
    (acts : List (Action α)) :
    (reportIndices (runRing hk (ringInit k, 0) acts).2).Pairwise (· < ·) := by
  rw [ring_initial_report_range]
  exact List.pairwise_lt_range

theorem ring_initial_report_unique (hk : 0 < k) (acts : List (Action α)) :
    (reportIndices (runRing hk (ringInit k, 0) acts).2).Nodup := by
  rw [ring_initial_report_range]
  exact List.nodup_range

end LawfulHistory

#print axioms LawfulHistory.initial_report_range
#print axioms LawfulHistory.initial_report_strictly_increasing
#print axioms LawfulHistory.initial_report_unique
#print axioms LawfulHistory.ring_initial_report_range
#print axioms LawfulHistory.ring_initial_report_unique

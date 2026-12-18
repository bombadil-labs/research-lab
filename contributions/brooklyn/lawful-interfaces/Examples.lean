import Consumer
import Parity

namespace LawfulHistory

-- Kernel-checked finite examples supplement, rather than replace, the theorems.
example :
    (runRing (by decide : 0 < 2) (ringInit 2, 0)
      [Action.append 10, .append 20, .append 30, .poll, .poll, .poll, .poll]).2 =
      [.assigned 0, .assigned 1, .assigned 2,
       .polled (some (.gap 0)), .polled (some (.value 1 20)),
       .polled (some (.value 2 30)), .polled none] := by decide

example :
    (runRing (by decide : 0 < 1) (ringInit 1, 0)
      [Action.poll, .append 7, .poll, .poll, .append 9, .poll]).2 =
      [.polled none, .assigned 0, .polled (some (.value 0 7)),
       .polled none, .assigned 1, .polled (some (.value 1 9))] := by decide

-- A consumer which never polls has no delivery guarantee.
example : reportIndices
    (runRing (by decide : 0 < 1) (ringInit 1, 0)
      [Action.append 7, .append 9]).2 = [] := by decide

end LawfulHistory

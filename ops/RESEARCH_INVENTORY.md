# Research artifact check · 20 December

The director checked the [four pinned trees](RESEARCH_INVENTORY.json) against the hydrated revision 2365 POOL. This is a scoped negative finding about outstanding handoffs. It confers no approval. The nonterminal pool was empty (703 completed, six cancelled). The pending delegated-selection notice is distinct from a pending selection. Preserve it. Do not claim delivery.

The inventory compared run directories to accepted report parents, including corrected subdirectories. The unmatched historical items were checked separately.

* Work — ENT26 partial attempts were fenced, the original cancelled and closeout separately reviewed. POINTAVG26 has a fenced partial and completed replacement. Root claim and handoff pointers are not results.
* Reviews — all observed run directories matched recorded reports.
* Decisions — PROJCOUNT26's partial planner was fenced and replaced. AR26's final report is under correction-01. Retain its earlier attempts and the historical maintenance closure.
* Proposals — ASYM26, JOINLAB26 and ORDERLAB26 have corrected descendants. The cancelled COST26 slate was superseded by explicit portfolio, not approved. Preserve historical approval metadata.

No unresolved complete orphan identified in these namespaces. This finding does not cover new arrivals, private worker history, pending commands or other branches. Reconcile those under existing rules. For the same revision and matching inventory, reuse the historical comparison under V4 step 11. Compare live work and review heads to the pinned heads and decisions and proposals to the pinned directory tree IDs (contents of lab/factory at the live coordination SHA). Changes to unrelated paths do not change a directory tree ID. Missing evidence, divergence or new conflicting evidence requires checking the delta. Never infer absence from an error. Directors must review changed trees before updating the baseline. Do not automatically bless new snapshots.

To reproduce, fetch the three branches, verify the tree IDs with git rev-parse COMMIT:lab/factory/FOLDER and enumerate paths with git ls-tree -r. Use state_store.unpack at the coordination pin to include archived tasks and attempts. Compare every run to accepted results, supersession, recovery and late evidence, retaining unmatched items for investigation. Check current intake and controls separately.

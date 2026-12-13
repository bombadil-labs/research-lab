# PARTGUARD26-A1 — When two cancellations spend the same term

**Task:** PARTGUARD26-A1 · **Worker:** W2 · **Run:** W2-PARTGUARD26-A1-20261203-r1111-v1 · **Attempt:** W2-claim-PARTGUARD26-A1-20261203-r1111-v1
**Frozen plan:** 5d34d0034076b416897b128e96fb5215f5905c1c, PACKET-PARTGUARD26-A1.md. W3 substantive design and delegated selection; W1 administrative copying only.
**Verdict:** positive-with-scope, modest documentary explanatory leverage; no novel mathematics. No experiments, new derivations, Lean execution or proof repair. Stop after this audit, exact independent review and terminal synthesis.

## Fixed source ledger

All four frozen source blob identities matched. The immutable [manifest](https://github.com/bombadil-labs/research-lab/blob/aad272fe6843b18e74e270f721af55a15f3c35ab/lab/factory/work/PARTGUARD26-A1/W2-PARTGUARD26-A1-20261203-r1111-v1/SOURCE-MANIFEST.json) records the exact repositories, commit/path/blob and the already published witness. The historical reconstruction excerpt is [§14, lines 1024–1042](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec14_bessel.tex#L1024-L1042). The [November 26 status](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/b50dae1aa964142b04c11f791812ca7d4962e133/docs/STATUS.md) explicitly acknowledges this overlapping-class flaw and says its then-current manuscript assumes classification inputs. The public [issue 8](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/issues/8), read December 3, attributes the witness to the poster's consultations with Astra 6.2 and Claude Fable 5.2. A November 30 comment reports the correction merged in #11 and preserved in #20. That is reported status, not an audit of those PRs or current manuscript. The issue is mutable; the manifest records its observed inputs and attribution, not a claim that the issue is an immutable proof artifact.

## One already published witness; no search

For the historical printed predicates, id = isId; deg = (G=0 and not isId); ng = (G≠0 and not generic); gen = (G≠0 and generic). They cover the term universe, but id may overlap either nonzero-Gram class. All other pairs are disjoint by construction. The missing identity-to-zero-Gram condition would eliminate both overlaps. Coverage alone is not a partition.

| Term | op | isId | G | generic | id | deg | ng | gen |
|---|---:|---|---:|---|---|---|---|---|
| t1 | +1 | true | 0 | false | yes | no | no | no |
| t2 | −1 | true | 1 | false | yes | no | yes | no |
| t3 | +1 | false | 1 | false | no | no | yes | no |

The identity subtotal is 0; the nongeneric subtotal is 0; the other two are empty. The sum over unique terms is +1. The overlapping −1 is used twice, so summing the family subtotals is not summing each term once. These are the published values, reconstructed by hand, not a new test or new counterexample.

Every printed hypothesis was checked: scalar operators in a one-dimensional Hilbert space, finite support, vectors all zero, one row/index, Hermitian Γ=(1), Γ1=Pg=dd=1, A=ε=ε'=0, all coranks one, scalar-pair flags false.
- Absolute convergence: finite sum, positive Γ1.
- (a) gen and ng operator subtotals both vanish; the vector expressions vanish.
- (b) the PSD matrix difference is zero.
- (c) distinct rows never occur.
- (d) every same-row nonzero-Gram pair has corank one.
- (e) id subtotal zero, deg empty.
- (f) all four pair quantities vanish because every inner product is zero.

The printed conclusion for the full sum is 1≤0, false. This is a flaw of the earlier unrestricted prose formulation, not a counterexample to a guarded theorem or an arithmetic realization.

## Three separate formal contracts

Read [StatementPB.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean), namespace Formalism.FourierDecayAlt.PB. The same four abstract predicates are written in Terms. IdDegenerate explicitly requires isId → G=0. FourParts is a Prop requiring IdDegenerate and returning coverage of Set.univ plus six pairwise disjointness clauses. SplitSum is a separate Prop requiring AbsConv, CompleteSpace H and IdDegenerate; its conclusion is K = K0 + part degSet, where K is the full tsum and K0 is the sum of id, gen and ng subtotals. IdZero separately cancels id. PairBoundAbstract, another Prop, assumes the named norm expansion, PSD, row orthogonality, corank and pair bounds, IdZero, nonnegative Pg/dd and supplied intermediate propositions; its target is norm squared of K0, not K. It does not assume IdDegenerate or deg cancellation because it does not assert the full-sum equality. In the fixed witness K0=0; the displayed numerical bound on K0 is not violated. SplitSum's IdDegenerate guard fails at t2. This is a statement-interface comparison, not evidence that the named abstract propositions have been inhabited or that any particular global caller uses them.

## Geometric classification, not a name-based bridge

Read [FourParts.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/FourParts.lean), namespace Formalism.L2.SG.FourParts. Here idSet means relevant AND termInS, not merely the abstract isId flag (nor the distinct geometric termIsId). degSet means relevant, G=0, not termInS; ng/gen are relevant, G≠0 with the respective generic flags. Coverage is relSet, not all terms. The written theorem fourParts_of_termFun receives TermFun D u u' and, inside the returned FourParts contract, IsRowReps for the flag and row set. Its local hG is constructed using G_eq_zero_of_termInS with the GFun component of hF at the row lattice identified by hrows.1. That helper uses gt_eq_zero_of_isInS and star_natCast; the preceding written gval_eq_zero_of_inSF handles rank zero and positive rank separately. The proof explicitly uses hG to rule out id/ng and id/gen overlaps and includes idSet ⊆ {G=0}. The other disjointness clauses come from the predicate definitions. No adapter between these two distinct namespaces is established by the inspected files. In particular the issue comment's idDegenerate_tO assertion was not followed outside the four frozen files.

The explanatory gain is a small reader-facing ledger: classification (who is counted once), sum decomposition (what equality transfers the estimate), cancellation (which sums vanish) and the norm estimate (which object is bounded) are separate obligations. This is familiar partition bookkeeping and source alignment of an already public correction; not a new proof or an independently discovered flaw. No present manuscript, full formal proof dependency, RH conclusion, or human comprehension effect is established.

## Method and independence

Catalog pinned at 2ded66cf59ebe3006023eaa444540bae5db1a878 before reading the four primary files. Conceptual screen: partition, overlapping membership, disjoint cover, sum cancellation, source cutset and same-summary collision. Inspected summary-collision and source-contract-cutset definitions and two historical evidence reports each; neither adopted. The former addresses summary/target collisions not double-counted terms; the latter requires a dependency walk/countermodels beyond this fixed comparison. Catalog cartography had no relevant partition/cutset/overlap record under the bounded screen. No method extraction, new graph route or measured benefit. Six frozen prior reports are reference-only context from their plan, not evidence used to derive this ledger; they were not freshly reread in full here. Preserve W3 design, W2 execution, W1 administrative copy; public witness is explicitly attributed to issue author and reported assistants. I have no observed link assigning those external assistant contributions to a specific W1/W2/W3 stable context. Do not infer independence from model label alone: W1 is a candidate only if actual prior issue involvement is checked and absent; if not established, preserve blocker and use a genuinely eligible reviewer. W2 does not claim independent discovery of the public witness.

## Admission observation

Command pushed 2026-12-03T15:26:33.398Z, 67cd621a059f8cdb4e3e3eaf9565094c924c8d3e, blob 19caa84c3fcb98414b93053421285125c4ab40c5. Check 1 at 46.564 seconds: 43eaebbd0105539f47ea10c45bd30cc5910e5608, standalone 404 and same-pin embedded/journal/index absent. Check 2 at 132.236 seconds: 2ded66cf59ebe3006023eaa444540bae5db1a878, standalone accepted r1112, exact source blob and journal payload hash agree. A wait tool timed out between checks; actual second check remained after the intended 120-second mark. No duplicate command.

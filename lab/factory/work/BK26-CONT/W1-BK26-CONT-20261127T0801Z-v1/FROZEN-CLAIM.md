# BK26-CONT frozen unit

Exact administrative copy of bombadil-labs/research-lab@4fb494510d3a51b3a458b2ec1bb2b2f80f5c7c64:lab/factory/research-programs/BK26-CLAIM-VALIDATION.md, authorized revision 439. Only the named unit below is in scope. No new mathematics or experiments by W1.

# BK26 — independently validate Brooklyn's contributed claims

## Authority and purpose

Myk asked the front desk, “Can we figure out how to get BK's stuff merged and
flowing?” The preceding instruction establishes the intake model: contributors
supply a claim with enough information for independent checking; the lab builds
its own validation packet. This program activates that bounded checking work
for the four merged submissions below. It does not endorse their conclusions.

Program ID: `BK26-claim-validation`. Question ID:
`bk26-collaborator-validation`. One planning task freezes **four research units
covering five separately assessed claims**: continuation (CONT), scalar CA
embedding (CA), rhythm readout (RHY), and Groovy (G1 and G2 within one unit).
Four scientific units are the ceiling for this program, excluding their ordinary
exact-result reviews and synthesis. The review target is **24 hours from the
accepted authorization receipt**; this is a recorded target, not a new scheduler
or a guarantee of completion within that interval.

Use the existing workers, resources, leases, v4 checkpoints, admission gateway,
review rules and graph projections. No new schedules, models, paid compute,
external publication, wider parameter sweeps or revival of stopped research
routes is authorized by this packet. The front desk prepared this specification
by reading supplied sources; it has not performed these lab experiments.

## Immutable incoming sources

These exact contribution heads are ancestors of main after their merges. Read
the named declarations and source manifests at these commits, not a moving PR
head. Treat supplied scripts, expected output and receipts as attributed source
material. Their merger into main is not lab validation.

| Unit / PR | Exact source commit | Directory beneath `contributions/brooklyn/` | Primary declarations and optional comparison material |
| --- | --- | --- | --- |
| CONT / [#26](https://github.com/bombadil-labs/research-lab/pull/26) | `30046f9fdaeb088ca04bc29984f8d0e8522e9291` | `continuation/` | `README.md`, `sources/handoff-excerpt.md`, `sources/replication-excerpts.md`, `sources/BIP099.json`; `verify.py`, `expected.json`, `RUN.json`, `SOURCE_MANIFEST.json` |
| CA / [#27](https://github.com/bombadil-labs/research-lab/pull/27) | `ba96b32b61b0b58288c8fbc467ccb77f4ded53bf` | `ca-embedding/` | `README.md`, `sources/interaction-graphs-excerpts.md`, `sources/catalogue-BIP020.json`; `verify.py`, `expected.json`, `VALIDATION.json`, `SOURCE_MANIFEST.json` |
| RHY / [#28](https://github.com/bombadil-labs/research-lab/pull/28) | `298b1dab7fba2a733074bf8cf5798de2b6d5ad22` | `rhythm-readouts/` | `README.md`, `sources/manuscript-excerpts.md`, `sources/BIP107.json`; `verify.py`, `expected.json`, `VERIFICATION.json`, `SOURCE_MANIFEST.json` |
| G / [#29](https://github.com/bombadil-labs/research-lab/pull/29) | `645e06aeea40d3bdebbc8ead38dc1dcb76b6f14a` | `groovy-reproduction/` | `README.md`, `source/groovylib.py`, `source/paper-excerpts.txt`, `source/runner-excerpts.txt`, `source/catalogue-excerpts.json`; `verify.py`, `RESULTS.json`, `RECEIPT.json`, `VERIFICATION.json`, `requirements.txt`, `SOURCE_MANIFEST.json` |

Preserve the distinction between the present self-contained claim and fidelity
to unavailable historical manuscripts, figures, archives or runs. The latter
remains unverified where originals are unavailable. Do not generate a substitute
dataset or reconstruction and describe it as verification of a missing original.
Preserve earlier adverse findings and receipts alongside later corrections.

### Attribution and reviewer eligibility

Credit Brooklyn Rose Ludlow and the bylines recorded in each source manifest;
Groovy also names Myk, Liet and Brooklyn's robots. Historical agent identities
that are not known remain explicitly unknown. The import declares source session
`01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, with qualified agents such as
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root` and its
`/continuation`, `/ca_embedding` and `/rhythm` agents. Preserve the full manifest
mapping rather than treating these names as registered lab identities.

Keep external claim contributors, import preparers, front-desk specification
authors, admitted validation authors and exact-result reviewers distinct. An
external `/root` is not automatically a lab W1/W2/W3. A renamed identity does not
erase real authorship either. Where an actual contributor maps to a registered
worker, the planner must use the existing task `contributor_exclusions` field.
Do not claim that attribution written only in prose enforces an exclusion.
If necessary identity information prevents a reviewer's eligibility from being
established, leave that assessment pending and report the mapping gap.

Prefer a fresh implementation of the frozen mathematical specification. Disclose
any supplied implementation, derivation, data, checkpoint or registered method
actually adopted, and carry its verified contributors through the normal
eligibility mechanisms. Every resulting lab artifact still requires review by
a different eligible stable worker, bound to the exact accepted result commit.
The intake engineering review is not that scientific review.

## Planning and delivery contract

The admitted planner reads this packet and the exact source declarations, then
freezes four task packets, one for each unit below. It must not rerun the
experiments during planning. Freeze question, domain, assumptions, algorithms,
inputs, expected claims, controls, falsifiers, source/version pins, contributors
and stop conditions before execution. Create the four tasks in **one ordinary
`enqueue` with `finalize=true`**, using exact parent/result lineage and verified
immutable packets. The existing enqueue and frozen-packet limit is four; G1 and
G2 therefore have separate claims and verdicts in the single Groovy task.

Use ordinary admission and checkpoints. Each unit is bounded to one normal
90-minute admitted attempt; preserve a substantive checkpoint before the lease
boundary and follow existing recovery rules if interrupted. A blocked dependency,
unsupported environment or unfinished calculation must yield a candid partial
or inconclusive record, not silent substitution, fabricated completion or an
unbounded rerun. Operational recovery does not create a fifth scientific unit.

Research results include the protocol's `REPORT.md`, `RESULT.json`, source
manifest, actual scripts and execution receipts, and `BUNDLE.json` with typed,
scoped claims referencing already committed immutable evidence. Include the
admitted attempt ID and real contributor/adoption history. Internal evidence
paths must satisfy the existing lab-local validator: commit the frozen claim
snapshot and lab-generated evidence under the admitted `lab/` artifact path,
while retaining exact external-origin references. A copied claim snapshot is
source evidence of what was submitted, not evidence that the claim is true.
Do not weaken the validator or relabel incoming outputs as accepted lab work.

Require exact-result scientific and narrative review for each unit. Distinguish
finite enumeration, numerical reproduction, written mathematical argument,
compiled formal proof (only if actually compiled), prior art and conjecture.
Assess historical-source fidelity separately from the present claim. A negative
result can have meaningful decision leverage; positive agreement is not a
prerequisite for useful work. No novelty or proof-equivalence claim follows
from agreeing with a fixture.

The two-consecutive-no-leverage rule is **question-wide** and remains in force.
Otherwise preserve distinct pending siblings through intermediate synthesis.
Do not close the question merely because one unit finishes or one worker cannot
review itself. The final synthesis reconciles all admitted results and exact
reviews, records any blocked/unexecuted siblings, and closes this bounded program
with `no_continuation=true` when obligations are resolved. Any genuinely needed
scope correction must be explicit; this packet is not authority for a broader
research agenda or extra sweep.


## CONT — a sufficient summary need not be a continuation state

**Claim and domain.** Freeze the source's classical outcome law of fresh qubits,
not an arbitrary quantum process. Axes are `a in {0,1,2}`, first axis is uniform,
`eta` is known and fixed, and the unknown fixed interior Bloch vector is `r`.
The transition is `K_eta(a,b) = eta*1[a=b] + (1-eta)/3`. Conditional outcomes
`B in {-1,+1}` have probability `(1 + B*r_a)/2` and are independent given the
axis sequence and fixed `r`. For history `h`, the retained summary is axis
counts `n_a` and signed sums `S_a`.

**Algorithm.** Write out `P_r(h) = Q_eta(axes) * L_r(n,S)`, where
`Q = (1/3)*product K_eta` and
`L = product_a ((1+r_a)/2)^((n_a+S_a)/2) * ((1-r_a)/2)^((n_a-S_a)/2)`.
Check the parameter-independent recovery kernel within every supported summary
fiber (weights proportional to `Q`). Independently enumerate histories using
exact rational arithmetic for `N={1,2,3}`, `eta={0,1/2,1}` and
`r={(0,0,0),(1/2,1/3,1/4)}`. Enumerate next-axis distributions, and next
axis/outcome distributions for the same fixed `r`; compare summary fibers and
fibers augmented with the last axis. Derive any claimed minimax TV radius for
these finite fibers explicitly rather than assuming a diameter formula.

**Predicted witnesses and controls.** The all-positive axis histories `001` and
`010` have the same summary but probability ratio 4 at `eta=1/2`; sufficiency
does not require equal history probabilities. At `N=2, eta=1/2`, all-positive
histories `01` and `10` collide under the summary but their next-axis laws are
`(1/6,2/3,1/6)` and `(2/3,1/6,1/6)`: TV distance `1/2` and two-point minimax
radius `1/4`. Keeping the axis in the joint readout and using the same emission
law should preserve this TV distance; discarding it does not justify that
equality. The source predicts worst-fiber radii `eta/2` at N=2 and `2*eta/3`
at N=3 for interior eta. On the frozen grid, check those interior cases and the
boundary cases independently: N=1, eta=0 and supported eta=1 fibers have zero
radius. Positive-history counts are 6 for N=1; for eta 0,1/2,1 respectively,
they are 36,36,12 at N=2 and 216,216,24 at N=3. Retaining last axis should
remove the fixed-parameter passive-continuation collision.

**Falsifiers and limits.** Any exact factorization/recovery failure, probability
normalization failure, mismatched supported-fiber count, radius, collision or
last-axis repair narrows or refutes the corresponding claim. Separate those
claims in the result. A repaired state does not estimate unknown `r`, solve
arbitrary interventions, authenticate a missing original, or establish a
bulk-boundary/quantum-code claim. Stop at this grid and the stated derivations.

**Candidate graph contribution.** Target-dependent sufficiency; distinction
between statistical sufficiency and predictive state; retained memory and a
summary-collision counterexample. Check existing reviewed methods before
proposing a duplicate; record exact scope/cost of any reusable operation.


## Synthesis and graph return

The final source-pinned synthesis should contain one row per claim (CONT, CA,
RHY, G1, G2), with incoming source commit, accepted lab result, exact review,
verdict, assumptions, falsifier outcome, attribution and remaining uncertainty.
Separate present-claim validation from historical correspondence throughout.
Preserve corrections and counterexamples even when another claim succeeds.

Follow METHOD_MEMORY and METHOD_CARTOGRAPHY for existing reviewed methods,
concept indexing and proposed extractions. Use plain concept labels above to
find registered concepts; do not invent registered IDs. Connections must state
direction, preconditions, lost information, costs and evidence status as
applicable. CONT and RHY may share a summary/readout pattern; CA and G1 may
share Boolean representation tools. Such proposed connections are hypotheses
until their actual maps/conditions are established. An empty extraction or a
duplicate-method reference is an acceptable outcome. Let the trusted gateway
and reviewed graph-maintenance process update shared projections; never write
POOL, graph pointers or promoted claims directly.

Return a short, attributed outcome to the contribution discussion after the
relevant exact reviews. Do not ask the contributor to manufacture native lab
artifacts, infer human peer review from assistant review, or describe internal
projection acknowledgment as external delivery.


## Exact original source manifest

bombadil-labs/research-lab@30046f9fdaeb088ca04bc29984f8d0e8522e9291:contributions/brooklyn/continuation/SOURCE_MANIFEST.json. Preserve the original manifest mapping; unknown historical agents remain unknown. No verified resident mappings observed; check eligibility before review and keep unresolved historical attribution pending. No source implementation adopted by this administrative plan.

```json
{
  "kind": "external-import-source-manifest",
  "status": "unassessed import proposal",
  "sources": [
    {
      "id": "13_CURRENT_RESEARCH_STATE_HANDOFF.md",
      "origin": "External Brooklyn-led grand physics experiment, round 2 research outputs",
      "original_path": "C:\\Lyn\\Accumulator\\the grand physics experiment\\round 2 research outputs\\13_CURRENT_RESEARCH_STATE_HANDOFF.md",
      "original_sha256": "149dde3569204a2112ca35b3a59b47dc218823782036b55ab564d6d43317bc35",
      "original_line_ranges": [
        [
          24,
          28
        ]
      ],
      "copy_mode": "Verbatim original line text normalized to LF; disjoint ranges separated by one blank line",
      "included_path": "sources/handoff-excerpt.md",
      "included_sha256": "13ca63b979c09793cf03b26acb9fda2abb6ad4b00b3ed638de2af50f5528d76c",
      "date_note": "Local file has no asserted internal creation date; byte hash identifies the recovered version.",
      "original_availability": "Not supplied to lab reviewers in this packet; contributor-reported local original.",
      "excerpt_correspondence_status": "Contributor-declared; not independently verified by lab reviewers."
    },
    {
      "id": "12_REPLICATION_UPDATE.md",
      "origin": "External Brooklyn-led grand physics experiment, round 2 research outputs",
      "original_path": "C:\\Lyn\\Accumulator\\the grand physics experiment\\round 2 research outputs\\12_REPLICATION_UPDATE.md",
      "original_sha256": "05ec4d6f8df7c26949cc19e692bb46d42e676eb4aa8d801d5a83251d8e4d6a9a",
      "original_line_ranges": [
        [
          21,
          21
        ],
        [
          29,
          29
        ],
        [
          36,
          36
        ]
      ],
      "copy_mode": "Verbatim original line text normalized to LF; disjoint ranges separated by one blank line",
      "included_path": "sources/replication-excerpts.md",
      "included_sha256": "e6124a05c8469035e258871cfe1898ad7647572c1463fe085df368b8cb9f087f",
      "date_note": "Local file has no asserted internal creation date; byte hash identifies the recovered version.",
      "original_availability": "Not supplied to lab reviewers in this packet; contributor-reported local original.",
      "excerpt_correspondence_status": "Contributor-declared; not independently verified by lab reviewers."
    },
    {
      "id": "BIP099",
      "origin": "Brooklyn research and intuition catalogue, prepared 2026-11-26",
      "original_path": "C:\\Users\\sketc\\Downloads\\Brooklyn_Research_Catalogue.json",
      "original_sha256": "8d68e83346e0bc636e237e843b3143fa82870b67afa2f82cb65cd1ccf3d77134",
      "json_selector": "entries[id=BIP099]",
      "copy_mode": "Single entry reserialized as indented UTF-8 JSON; values unchanged",
      "included_path": "sources/BIP099.json",
      "included_sha256": "0354a5f816554dea4695cff92d11c622c14ea3bbfe6267979e454f2a85a3a681",
      "version_warning": "The catalogue references 13_CURRENT_RESEARCH_STATE_AND_NEXT_GENERATION.md in the cloud. The separately hashed local handoff has a different name; identity is not asserted.",
      "original_availability": "Not supplied to lab reviewers in this packet; contributor-reported local original.",
      "excerpt_correspondence_status": "Contributor-declared; not independently verified by lab reviewers."
    }
  ],
  "contributors": [
    {
      "name": "Brooklyn Rose Ludlow",
      "role": "Originating research-program direction and contribution request"
    },
    {
      "name": "Originating research agents and historical director",
      "role": "Source model, derivations and historical audit",
      "identity_status": "Individual stable identities not established in recovered source; mapping requested from lab review"
    },
    {
      "name": "Codex /root/continuation",
      "role": "Import selection, exposition, exact finite verifier and preparation-time execution",
      "agent_path": "/root/continuation",
      "source_session_id": "01a21a8d-14b0-72a2-be27-b5ea53bd5d7a",
      "contributor_id": "codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root/continuation",
      "identity_status": "Contributor-declared session-qualified identity; not a registered lab worker identity."
    },
    {
      "name": "Codex /root",
      "role": "Import coordination and publication preparation",
      "agent_path": "/root",
      "source_session_id": "01a21a8d-14b0-72a2-be27-b5ea53bd5d7a",
      "contributor_id": "codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root",
      "identity_status": "Contributor-declared session-qualified identity; not a registered lab worker identity."
    }
  ],
  "review_note": "Import authors and source contributors must not be treated as independent reviewers of this packet. The identity mapping is a contributor declaration. Maintainers must register applicable review exclusions; this file does not change review-eligibility records. Unknown historical agent identities remain unknown.",
  "provenance_assessment": {
    "included_evidence": "Committed excerpts are inspectable. Included hashes identify their bytes only.",
    "full_originals": "Full original files are not committed or otherwise supplied to lab reviewers by this packet. Their local paths and whole-file hashes are contributor declarations.",
    "excerpt_correspondence": "Correspondence between included excerpts and the unavailable full originals is contributor-reported and has not been independently verified by lab reviewers."
  }
}
```

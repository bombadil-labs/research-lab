# BK26-RHY frozen unit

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


## RHY — ordinal agreement and a change of geometric prototype

**Claim and domain.** Fix cycle duration `T>0`, `r in [5/2,3]`, and intervals
`T/(3+2r) * (1,1,1,r,r)`, whose ordinal readout is SSSLL. Put
`s=T/(3+2r)`. The five onsets are
`(0,s,2*s,3*s,(T+3*s)/2)`. Endpoints have intervals
`T/16*(2,2,2,5,5)` and `T/9*(1,1,1,3,3)`.

**Algorithm.** With equal endpoint priors and fixed onset correspondence,
compare mean squared onset distance to the two endpoint prototypes, optimizing
one common translation separately for each comparison. Derive the minimizing
translation by minimizing its quadratic; use exact rational coefficients.
There is no circular shortest-distance metric, cyclic reassignment or time
warping. Verify endpoints, the claimed tie and one rational point on each
side (r=8/3 and r=14/5), with T=1 and the scaling control T=2.

**Predictions and controls.** The difference coefficients for an s-change are
`(0,1,2,3,3/2)`, centered to `(-3/2,-1/2,1/2,3/2,0)`, with mean square 1.
Thus minimized MSE is `(s-s0)^2`; the equal-distance point is
`s=17*T/144`, equivalently `r=93/34`. Preferred prototype swaps across it,
while ordinal SSSLL stays fixed. Endpoint alignment has shift magnitude T/48
and minimized RMS distance T/72. Record the shift sign with the chosen
comparison direction; do not turn a sign convention into a contradiction.

**Falsifiers and limits.** A different minimizer, crossing, endpoint distance,
ordinal ordering or scaling law under this fixed metric refutes or narrows the
matching assertion. This is a readout-dependent finite geometry result. It
does not establish listener perception, cultural meter assignment, a perceptual
threshold, a new music theory, or fidelity to unavailable historical sources.
Retain the original “4/4-associated” and “12/8-associated” wording as an
association, not a measured classification. No listening/audio experiment.

**Candidate graph contribution.** Translation quotient; least-squares
alignment; a geometric distinction erased by an ordinal summary. A connection
to CONT would need an explicit map or a clearly labeled structural analogy.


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

bombadil-labs/research-lab@298b1dab7fba2a733074bf8cf5798de2b6d5ad22:contributions/brooklyn/rhythm-readouts/SOURCE_MANIFEST.json. Preserve the original manifest mapping; unknown historical agents remain unknown. No verified resident mappings observed; check eligibility before review and keep unresolved historical attribution pending. No source implementation adopted by this administrative plan.

```json
{
  "status": "external import proposal; unassessed by Bombadil",
  "source_correspondence": "Committed excerpts are inspectable and their byte hashes can be checked. Complete external originals are not included. Full-source hashes, excerpt locations, and correspondence to those originals are contributor-reported and unverified by lab reviewers; hashes and local paths do not establish source authenticity.",
  "original_work": {
    "title": "Continuous Time, Discrete Categories: A Multiscale Geometry of Musical Rhythm",
    "byline": "Brooklyn Rose and her agents — LynCo, Music Theory Division",
    "internal_date": "October 2026",
    "source_locator": "C:/Lyn/Accumulator/rhythm paper/scale_covariant_rhythm_theory.md",
    "source_sha256": "f48ec17cb96ff0e5e987962df5835ad42c4b1821d553aa57ea45ca3dd64569a1",
    "source_bytes": 24011,
    "source_commit": "not supplied; exact local artifact identified by SHA-256",
    "copied_line_ranges": [
      [
        1,
        6
      ],
      [
        46,
        58
      ],
      [
        150,
        152
      ],
      [
        160,
        276
      ],
      [
        282,
        282
      ]
    ],
    "copy": "sources/manuscript-excerpts.md",
    "copy_sha256": "32477d977e26e07e3e5c87043e7a3863cd6853606cd6b3c30fab29955bc229bb",
    "extraction": "Selected complete text ranges, UTF-8 with LF newlines; original line numbers are one-based. Images are excluded."
  },
  "retrospective_index": {
    "title": "Brooklyn research and intuition catalogue",
    "prepared_date": "2026-11-26",
    "source_locator": "C:/Users/sketc/Downloads/Brooklyn_Research_Catalogue.json",
    "source_sha256": "8d68e83346e0bc636e237e843b3143fa82870b67afa2f82cb65cd1ccf3d77134",
    "entry": "BIP107",
    "copy": "sources/BIP107.json",
    "copy_sha256": "04251dfc69d2c208fb194ef0d1ba0c7caed613ef04ac659aceeaf409e6198522",
    "evidence_class": "retrospective index; not independent scientific validation"
  },
  "contributors": {
    "original_contributors": "Brooklyn Rose and her agents, as recorded in the manuscript byline; individual historical agent identities were not supplied.",
    "source_session": "01a21a8d-14b0-72a2-be27-b5ea53bd5d7a",
    "preparation": "Codex source session 01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, agent /root/rhythm, commissioned by Brooklyn Rose Ludlow, 2026-11-26 America/New_York; selected excerpts, wrote this explanation and new verifier.",
    "parent_coordination": "Codex source session 01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, agent /root selected the contribution and coordinates submission.",
    "independence": "Import preparers are contributors and are not independent scientific reviewers of this packet. These session-qualified identities are lineage declarations, not registered lab worker identities. Maintainers must map them to lab identities and install reviewer exclusions before eligibility is enforced. Unknown historical agents remain unresolved."
  }
}
```

# BK26-CA frozen unit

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


## CA — the finite scalar embedding intersection

**Claim and domain.** For all 16 two-input Boolean functions `f_R` and all 16
`f_L`, form `F(a,b,c,d)=f_R(f_R(a,b),f_L(c,d))`. Freeze truth-table indices
`2*a+b` and `8*a+4*b+2*c+d`, with mask bit i equal to the value at index i.
ANF variable bits are `d,c,b,a` from least to most significant. Group the zero
polynomial with constants in the degree-zero reporting bucket; affine means
degree at most one under this convention.

**Algorithm.** Independently compose all 256 pairs and deduplicate their 16-bit
masks. Compute Boolean ANF coefficients and degree. Independently enumerate
all 65,536 four-input truth tables and test irrelevance of each input by direct
paired-value comparisons. The union of functions ignoring at least one input
is the source's trivial three-input embedding set. Intersect with the composed
image; cross-check the irrelevance count by inclusion-exclusion and ANF by a
separate coefficient evaluation. Compare with source expectations only after
recording the independent output.

**Predictions and controls.** Image size 149, degrees 0..4 counts
`[2,15,20,48,64]`; trivial embedding union size 942; intersection size 59,
degrees 0..4 counts `[2,13,12,32,0]`, including 15 affine and 44 nonlinear maps.
With `f_R` equal to NOR (mask 1) and `f_L` identically zero, the result is
`a OR b`, mask 65520: nonlinear of degree 2 and independent of c,d.
Constant and projection functions control conventions. Record actual sets and
explicit witnesses, not counts alone.

**Falsifiers and limits.** A truth-table, ANF or membership disagreement is a
specific discrepancy to preserve. The nonlinear witness contradicts the
earlier affine-only intersection claim under this displayed scalar composition.
This checks neither full Margolus dynamics nor universality, computational
speedup, a missing figure's fidelity, or novelty of Boolean ANF. Stop after the
finite census and witness audit.

**Candidate graph contribution.** Boolean ANF/Möbius transform as a named
algorithm; finite composition-image intersection; a nonlinear counterexample
that prevents an overly strong edge label.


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

bombadil-labs/research-lab@ba96b32b61b0b58288c8fbc467ccb77f4ded53bf:contributions/brooklyn/ca-embedding/SOURCE_MANIFEST.json. Preserve the original manifest mapping; unknown historical agents remain unknown. No verified resident mappings observed; check eligibility before review and keep unresolved historical attribution pending. No source implementation adopted by this administrative plan.

```json
{
  "purpose": "External source provenance for a proposed import; not a lab admission record",
  "import_prepared_date": "2026-11-26",
  "date_timezone": "America/New_York",
  "sources": [
    {
      "id": "march-interaction-graphs-markdown",
      "title": "Cellular Automata as Interaction Graphs: A Comprehensive Catalog of Types, Shared Rule Spaces, and Tractability Boundaries",
      "source_date": "March 2026",
      "authors": "Brooklyn Rose and her robots; Cargo Cult Research",
      "original_path": "C:\\Lyn\\Accumulator\\Cellular Automata As Graphs\\CA_Interaction_Graphs_Final.md",
      "original_sha256": "1201417d2f320fc9a08156402fc117c12c520ac010d508bb67e5f462ff604d8d",
      "original_bytes": 39035,
      "version_basis": "Exact local file bytes; no source repository commit available",
      "included_artifacts": [
        {
          "path": "sources/interaction-graphs-excerpts.md",
          "sha256": "4dc4ec8f45e7d4f96fea4c1a180977d6bd2a8f118133b7079cca80adf3580681",
          "original_line_ranges": [
            [
              1,
              13
            ],
            [
              61,
              61
            ],
            [
              238,
              272
            ]
          ],
          "extraction": "Original text lines in ascending order, with LF line endings and labeled excerpt headings. No source wording changed."
        }
      ]
    },
    {
      "id": "november-catalogue",
      "title": "Brooklyn research and intuition catalogue",
      "source_date": "2026-11-26",
      "authors": "Cloud-agent retrospective prepared for Brooklyn Rose Ludlow; specific agent identity unavailable",
      "original_path": "C:\\Users\\sketc\\Downloads\\Brooklyn_Research_Catalogue.json",
      "original_sha256": "8d68e83346e0bc636e237e843b3143fa82870b67afa2f82cb65cd1ccf3d77134",
      "original_bytes": 505911,
      "version_basis": "Exact local JSON file bytes; no source repository commit available",
      "included_artifacts": [
        {
          "path": "sources/catalogue-BIP020.json",
          "sha256": "b66d6f4721ac7b2c770396cdb637f02f76a458478f01c145be53a341a128aaad",
          "selector": "entries[id=BIP020]",
          "extraction": "Complete selected JSON object; UTF-8, two-space indentation, one LF. Other entries omitted."
        }
      ]
    }
  ],
  "attribution_limits": [
    "The cloud catalogue cites a PDF in sipra-internal-materials.zip; this import inspected the local Markdown manuscript and does not assert those files are identical.",
    "The earlier cloud verification script was referenced but not present in the supplied four-file packet. This import uses a new independently written implementation, not that script.",
    "Independent implementation means separately written code, not independent scientific review."
  ],
  "provenance_status": {
    "committed_artifacts": "Included excerpts and their committed hashes are inspectable and locally verifiable.",
    "external_correspondence": "Complete external originals are not included. Full-original hashes, extraction locations and correspondence to the originals are contributor-reported and unverified by reviewers.",
    "omitted_figures": "Figures 3 and 5 are omitted. Original captions and unresolved relative links remain unchanged in the preserved excerpt."
  },
  "contributor_mapping": {
    "status": "Contributor-declared; maintainer registration is required to enforce lab review exclusions.",
    "source_session_id": "01a21a8d-14b0-72a2-be27-b5ea53bd5d7a",
    "agents": [
      {
        "agent_path": "/root/ca_embedding",
        "role": "Import preparation, new verifier implementation, execution and provenance clarification"
      },
      {
        "agent_path": "/root",
        "role": "Preceding finite check, import coordination and contributing preparation review"
      }
    ],
    "identity_scope": "Agent paths are qualified by source_session_id and are not global stable identities.",
    "historical_agent_identities": "Unknown; paper byline and retrospective attribution are retained without inventing individual identities."
  }
}
```

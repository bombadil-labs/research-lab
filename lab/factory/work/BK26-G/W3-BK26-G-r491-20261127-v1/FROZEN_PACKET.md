# BK26-G frozen unit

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


## G — Groovy null census and a fixed predictive-score reproduction

Keep **G1 and G2 separate** in typed claims, verdicts and limitations. Their
shared source and implementation domain justify one task, not joint scientific
acceptance. Checkpoint after G1 and scorer controls, then after the bounded G2
calculation. If G2 is blocked or unfinished, preserve G1's actual result and
state the G2 gap; do not call both validated.

### G1: the four-term local ECA defect

On the local/infinite-lattice stencil, or a periodic binary ring of length at
least 5, ECA rule r uses truth-table index
`4*left+2*center+right`. Define
`G(S)=phi(S XOR phi(S)) XOR phi(S) XOR phi(phi(S)) XOR phi(0)`, including
`phi(0)` exactly once. Independently enumerate 256 rules × 32 five-bit
neighborhoods. For `(a,b,c,d,e)`, first compute local updates l,m,u on abc,
bcd,cde, then evaluate `phi(b XOR l,c XOR m,d XOR u) XOR m XOR phi(l,m,u)
XOR phi(0,0,0)`. Cross-check center index 2 of a separate synchronous ring
implementation on all 32 length-5 states; classify affine rules by independent
Boolean coefficients. No null-set claim for shorter rings is included.

The submitted claim is that the null set is the 16 affine rules
`{0,15,51,60,85,90,102,105,150,153,165,170,195,204,240,255}` plus nonlinear
rules `{4,200}`. Include affine rules with nonzero `phi(0)` and the two
nonlinear exceptions as controls, and require explicit nonzero witnesses for
rules outside the set. All comparisons are exact. Any stencil disagreement or
different null set is a falsifier. The old `g_apply` docstring's affine-only
claim remains part of the source history and must not override the corrected
README/census claim. No extension to arbitrary maps or physical fields.

### G2: exact bounded score specification

Read `make_phi`, `trajectory`, `g_field`, `_codes`, `cond_bits_holdout`,
`coarse_xor`, `reframe`, `mdl_closure` in pinned `source/groovylib.py`, and
`check_counting_predictor`, `reproduce`, `compare` in pinned `verify.py`.
The lab's implementation must expose the following conventions in its receipt:

1. Use N=4096, T=4096 fine defect rows, burn=64, density=0.5. For seed-specific
   numerical comparison freeze NumPy 1.26.4 and the exact operation
   `(np.random.default_rng(seed).random(N) < 0.5).astype(np.uint8)` for each
   new rule/seed trajectory. Do not substitute another Bernoulli generator.
   Record the actual Python/NumPy environment and initial-state hashes.
2. Synchronously evolve the periodic ECA trajectory. The source call chain is
   `mdl_closure -> g_field(burn=64) -> trajectory(extra=3)`, returning the
   post-burn trajectory. Produce exactly 4096 defect rows using
   `traj[1:T+1] XOR traj[2:T+2] XOR phi(traj[:T] XOR traj[1:T+1]) XOR phi(0)`.
   Do not substitute `rung_field`, which has a different row count.
3. Rule 110 shifts each fine defect row right by `floor(t/2)`, starting t=0
   at the post-burn defect array. Rule 30 stays in the laboratory frame.
   Apply this before nonoverlapping 8-by-8 block parity pooling; the result
   is 512-by-512. There is no interpolation or alternate pooling rule.
4. Context is coarse row i and target row i+1, i=0..510. Train on transition
   blocks with `floor(i/32)` even; test on odd blocks. Pool all training
   blocks, including those later than some test blocks. This is blocked
   held-out scoring, not prospective forecasting. There are 255 test rows
   and 130560 test cells; preserve historical multiplier 131072 separately.
5. Use the global training-target marginal with `(ones+0.5)/(count+1)`.
   Conditional predictors use fixed periodic spatial patches of radius 1,2,3
   from the context row; leftmost bit is least significant in the patch code.
   Each of `2^(2*r+1)` bins has the same 0.5 smoothing, including unseen
   bins. Probabilities are unquantized. Measure mean negative base-2 log
   probability per test cell. Radius 2 is the frozen headline, not selected
   after looking at results.
6. Conditional model penalty is `8*2^(2*r+1)/1000` kbit, namely
   0.064,0.256,1.024; the marginal has no table penalty. One kbit is 1000
   bits. Report both `(marginal-conditional)*131072/1000 - penalty` and the
   corrected version using 130560, with distinct labels.
7. Run only seed 13 and seeds 300..309 for rules 110 and 30: 22 cases,
   66 per-radius records. Summaries at radius 2 exclude seed 13 and use the
   ten-seed arithmetic mean, sample SD (`ddof=1`), minimum and maximum.
   Do not add scales, seeds, radii, frame searches or rules.

**Controls and comparisons.** Independently implement scalar counting on the
70-by-11 field `(7*i+11*j+i*j) % 13 < 6`, using current/next rows, at radii
`{-1,1,2,3}` (negative radius is the marginal). This has 352 test cells.
Require scalar/vector score agreement below 1e-12, exact bin counts, finite
scores and accounting residual below 1e-10. Check the fine defect convention
against G1, the frame sign and block membership before the full trajectories.
Use the pinned `RESULTS.json` for full-precision expected numbers; float
comparison is `math.isclose(rel_tol=1e-9, abs_tol=1e-10)` and structural or
integer comparisons are exact. Distinguish this full comparison from the
source's looser rounded anchor checks.

The source claims positive corrected radius-2 gains for rule 110 and negative
ones for rule 30 in the frozen ten-seed ensemble. Its corrected mean kbit values
are approximately 18.925298243033122 and -0.2726494817935287 respectively.
These are predictions to test, not findings of this program. Record all
per-case outputs, including disagreement; do not tune the implementation to
rounded headlines. A reproducible numerical discrepancy beyond the frozen
tolerance, opposite sign in a claimed case, wrong cell accounting or a failed
control narrows/refutes its matching claim. Diagnose environment mismatch as
such rather than treating it as mathematical disproof.

**Limits and stopping.** The score is held-out log-loss gain minus a stipulated
table cost, not a complete implemented codec or measured compression ratio.
It omits full representation/frame/model-selection/runtime/storage costs. The
rules have different fixed preprocessing, so this is not a controlled test of
moving-frame superiority. It establishes neither general forecasting ability,
parity-pooling superiority, an unseen-rule classifier nor correspondence to an
unavailable full archive. Keep the earlier environment receipt and later
supported-environment verification distinct. Stop at this finite reproduction,
including a candid incomplete outcome if the normal attempt cannot finish.

**Candidate graph contribution.** A scoped nonlinear counterexample to an
affine-only claim; an explicit operator-composition diagnostic; fixed-frame
coarse graining; conditional counting; and an accounting correction with clear
cost omissions. These are candidates for assessed reuse, not automatic methods.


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

bombadil-labs/research-lab@645e06aeea40d3bdebbc8ead38dc1dcb76b6f14a:contributions/brooklyn/groovy-reproduction/SOURCE_MANIFEST.json. Preserve the original manifest mapping; unknown historical agents remain unknown. No verified resident mappings observed; check eligibility before review and keep unresolved historical attribution pending. No source implementation adopted by this administrative plan.

```json
{
  "status": "external import proposal; not admitted lab result",
  "original_authors": [
    "Myk",
    "Liet",
    "Brooklyn Rose and her robots (paper byline; individual agent identities not recovered)"
  ],
  "import_preparer": "codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root for Brooklyn Rose Ludlow; source selection, reconstruction checks and accounting audit; not independent scientific review",
  "source_versions": [
    {
      "filename": "the-groovy-commutator.pdf",
      "origin": "Brooklyn supplied local research archive; Downloads/the-groovy-commutator.pdf",
      "sha256": "0df97aaeac6bf6ca0db8c9f99b492f5254e26cf0e2a5e0e6fb23710133023e61",
      "bytes": 168089
    },
    {
      "filename": "groovy-v8.1.tar.gz",
      "origin": "Brooklyn supplied local research archive; Downloads/groovy-v8.1.tar.gz",
      "sha256": "3d80dfac9cdb58c49ddffad0a6cc2680c74e403348a7f62acf05c24c6f7b666b",
      "bytes": 45111
    },
    {
      "filename": "groovy-v8.1.tar_1.gz",
      "origin": "Brooklyn supplied local research archive; Downloads/groovy-v8.1.tar_1.gz",
      "sha256": "df15b3d3c89fd29fb3760cc5e512a0e30c80aabd85f726c237af34f25f71a6f8",
      "bytes": 44465
    },
    {
      "filename": "groovy-v8.1.tar_2.gz",
      "origin": "Brooklyn supplied local research archive; Downloads/groovy-v8.1.tar_2.gz",
      "sha256": "df15b3d3c89fd29fb3760cc5e512a0e30c80aabd85f726c237af34f25f71a6f8",
      "bytes": 44465
    },
    {
      "filename": "Brooklyn_Research_Catalogue.json",
      "origin": "Brooklyn supplied local research archive; Downloads/Brooklyn_Research_Catalogue.json",
      "sha256": "8d68e83346e0bc636e237e843b3143fa82870b67afa2f82cb65cd1ccf3d77134",
      "bytes": 505911
    }
  ],
  "selected_archive_members": {
    "groovylib.py": "06f9a72a10c3d12ce6a153520d2c1047bdfa91edd6bd2c9ab23f556c0190e1ab",
    "run_all.py": "b55734ebbfc9fd2069a23026e3919227de28388a702e3e61bb8ab5239e090de3"
  },
  "alternate_archive_members": {
    "groovylib.py": "06f9a72a10c3d12ce6a153520d2c1047bdfa91edd6bd2c9ab23f556c0190e1ab",
    "run_all.py": "deb1b529c686d6cd6ea024d4186781069793c5b062b3d0769ff2411580cf1248"
  },
  "version_resolution": "The two suffixed archives are byte-identical to each other, differ from the unsuffixed archive, and contain the same groovylib.py. Runners differ (including essentials seed counts). This packet pins unsuffixed archive and its full MDL seed set, s=8 only. No claim that local paper is identical to catalogue S033 archive member.",
  "extraction": [
    {
      "path": "source/groovylib.py",
      "operation": "unchanged full archive member",
      "member": "groovylib.py"
    },
    {
      "path": "source/runner-excerpts.txt",
      "operation": "UTF-8 lines 68-80 and 304-308 of run_all.py, with range labels"
    },
    {
      "path": "source/paper-excerpts.txt",
      "operation": "pypdf text extraction of PDF pages 1,7,8,12, with page labels"
    },
    {
      "path": "source/catalogue-excerpts.json",
      "operation": "entries BIP062 BIP063 BIP064, retaining their source anchors"
    }
  ],
  "copied_files": [
    {
      "path": "source/catalogue-excerpts.json",
      "sha256": "4318ffc607ec781b8fbbbee0de5fe9b1d9fa6e0039261cbf13b4498d0c916ce4"
    },
    {
      "path": "source/groovylib.py",
      "sha256": "06f9a72a10c3d12ce6a153520d2c1047bdfa91edd6bd2c9ab23f556c0190e1ab"
    },
    {
      "path": "source/paper-excerpts.txt",
      "sha256": "7e6eb28d2f012f833589dd70a6b5e6e55d3658a6745e54d4b4295e1c8c244964"
    },
    {
      "path": "source/runner-excerpts.txt",
      "sha256": "4c9bb79c5af507af834016076e05ebe54c3e49a58c2cd32f7fdcc6fa7d094c78"
    }
  ],
  "preparation_qa": "codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root/ca_embedding: read-only accounting, null-census and claim-boundary review; contributing QA, not independent lab review",
  "text_encoding": "Generated excerpts use UTF-8 and LF; source/groovylib.py retains unchanged archive bytes (already LF).",
  "source_availability": {
    "committed_evidence": "Copied library and excerpts are inspectable at the exact packet commit.",
    "complete_originals": "Not provided as retrievable immutable copies; full-original hashes and extraction descriptions are contributor reported.",
    "correspondence": "Correspondence of committed copies/excerpts to complete originals is unverified by lab reviewers. Local paths and personal Library links are origin locators only."
  },
  "source_session_id": "01a21a8d-14b0-72a2-be27-b5ea53bd5d7a",
  "contributor_mapping": [
    {
      "contributor_id": "codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root",
      "source_session_id": "01a21a8d-14b0-72a2-be27-b5ea53bd5d7a",
      "agent_path": "/root",
      "role": "Import preparation, verification code, execution and accounting audit"
    },
    {
      "contributor_id": "codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root/ca_embedding",
      "source_session_id": "01a21a8d-14b0-72a2-be27-b5ea53bd5d7a",
      "agent_path": "/root/ca_embedding",
      "role": "Preparation QA: accounting, null census and claim boundaries"
    }
  ],
  "review_exclusions_status": "Declared contributor mapping only; maintainer registration of source/import contributors and reviewer exclusions is outstanding. Unknown historical assistant identities remain unknown. No independent assessment or lab admission is claimed."
}
```

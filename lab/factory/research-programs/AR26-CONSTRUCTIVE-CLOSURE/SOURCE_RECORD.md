# Anthropic lattice methods: attributed intake and lessons for observer closure

Date: 2026-12-01. Status: **unassessed external-source intake and proposed
method transfer**. No lab execution or scientific acceptance is claimed here.

## Origin, authors and what was actually done

Myk asked in the current conversation whether Anthropic's research announced
the previous day had anything "wet" in it. The assistant read relevant method
sections and offered three connections: using a structured loss of success to
choose a transformation; promoting relational geometry into lifted objects;
and requiring recursion to improve a bound or reveal missing structure. Myk
then explicitly asked to integrate these thoughts and lessons into the automated
lab, as a research program or domain-graph augmentation. The exact integration
request is preserved in the parent program packet and front-desk authorization.

Original research: **Anthropic**, as credited on the two November 2026 papers.
The source repository says the results were discovered by an internal research
Claude model and the formalization written by AI models. Individual human/model
contributor identities are not established by this intake; do not invent them.
The Cryptography Incident Review Group's assessment is separate external review,
not an author contribution or a lab assessment.

Import and interpretation: Myk supplied the question, wet-math context and
integration authority. GPT-6 Astra Pro in this chat prepared the synthesis and
bounded program, with source/method analysis from the following actual local
executions:

- `anthropic-wet-intake-20261201-ab2b262fffb1:/root`
- `anthropic-wet-intake-20261201-ab2b262fffb1:/root/crypto_mechanism`
- `anthropic-wet-intake-20261201-ab2b262fffb1:/root/wet_bridge`
- `anthropic-wet-intake-20261201-ab2b262fffb1:/root/adversarial_bridge`

The prefix is an opaque archival source-session label, not a claimed provider
conversation ID or registered lab worker. These are source contributors, not
independent lab reviewers. No resident identity was assumed. Maintainers must
carry known original/adopted contributors into actual review-eligibility records;
unmapped or unknown identity does not demonstrate independence.

Work performed for this intake: primary-paper retrieval, selected-section
reading, source hashing, comparison with visible wet definitions, and preparation
of a source packet. No research experiment, quantum algorithm execution, full
proof audit or Lean build was performed. A later lab check must record its own
actual code, inputs, evidence and receipt. A byte hash proves identity of retrieved
bytes, not the correctness of their mathematical contents.

## Source context and limits

Primary pins and file hashes are in SOURCE_PINS.json. The two papers are part of
a four-paper release. Paper 1 reports quantum quasipolynomial algorithms for
specified integral/module-lattice problems. Its module results depend on the
ring family, rank, modulus, noise and problem variant. The asymptotic improvement
concerns increasing ring degree at controlled module rank. It is not a practical
break of deployed ML-KEM/ML-DSA; the paper calls its algorithms galactic.
The accompanying reductions strengthen theoretical foundations for other lattice
settings. The independent CIRG assessment dated November 30 makes the practical
limitations explicit. No practical security recommendation or attack experiment
is part of this program.

The local source record is this attributed paraphrase and self-contained
specification, not an unchanged copy of the external papers. The original
documents are retrievable at the immutable external commit in SOURCE_PINS.
Graph evidence must point to the real lab commit of this record and later lab
results, while retaining the external origin; never substitute an external
commit into a lab-local evidence reference.

## S1 — A scale-sensitive loss of success reveals a geometric direction

Source: Paper 2, *Approximate search SVP reduces to SIS and SIVP and, quantumly,
to LWE and GapSVP*, overview pp. 3–6; Lemmas 5.5 and 5.7.

Earlier reductions iteratively narrow Gaussian sampling distributions until a
smoothing threshold, beyond which their oracle's promised input distribution
need no longer apply. The paper extends the analysis below that threshold.
Let g be the normalized Gaussian sample and Phi(g) the conditional probability
of a checkable success event. Rename the paper's diagnostic G as C here:

`C = 2*pi*E[Phi(g)*(g*g^T - E[g*g^T])]`.

For p=E[Phi(g)]>0 this is

`C = 2*pi*p*(E[g*g^T | success] - E[g*g^T])`.

It is a success-weighted **second-moment contrast**, or entrywise covariance of
success probability with the outer-product entries. It is not generally a
difference of covariance matrices, because conditional means need not vanish.
Replacing success by failure changes its sign. This C is not the Groovy
commutator; equality of a letter in the original paper is irrelevant.

Under the paper's fixed-query-function and scaling hypotheses,
`trace(C)=sigma*d p(sigma)/d sigma`. Translation invariance and smoothing give
`C*w approximately 0` along a protected smooth sublattice's span. A substantial
success change across widths therefore produces a sufficiently nonzero column
nearly orthogonal to that span. Directional dilation approximately preserves
the protected substructure; reduction/removal and determinant bounds control
repetition. The proof treats further branches as well; it does not assert that
every arbitrary failure is informative.

**Methodological interpretation:** a controlled discrepancy can choose a next
operation while retaining a specified structure. Directional dilation acts in
the existing space; it does not literally add a new coordinate. A proposed wet
analogy needs its own diagnostic, invariance assumptions and progress argument.

## S2 — A relation becomes an object under a constrained lift

Source: Paper 1, *Galactic quasi-polynomial quantum algorithms for integral and
module lattices*, pp. 92–100, especially Lemma 15.11.

A saturated rank-g submodule W of U yields a rank-one submodule
`(exterior^g W)^(tensor m)` inside the appropriate Weyl module. Its degree is
`m*degree(W)`. In ordinary real exterior geometry,
`norm(v1 wedge ... wedge vg)^2 = det(<vi,vj>)`:
joint volume is represented as the norm of one exterior object. The paper uses
constrained exterior/tensor representations and integral-form certificates.
Decomposability, compatible flags, saturation and the underlying metric/ring
conditions are substantive. An arbitrary tensor is not a valid encoded
submodule or a jointly realizable collection of original data.

**Methodological interpretation:** relational quantities can become objects for
further operations, provided the image constraints remain explicit. This is a
specific connection to wet lifting, not an identity with the CA lift and not a
license to infer arithmetic information from a real Gram matrix alone.

## S3 — Recursive enrichment needs a progress argument

Source: Paper 1, overview p. 9 and pp. 92–95.

The paper identifies why tensor products plus square-root estimates alone do
not improve its bootstrap: the doubled shape remains in the bound. An additional
improvement procedure excludes that self-term in the required way. Its outer
iteration contracts an error-bound coefficient or discovers an actual missing
canonical-filtration term, adds it to the maintained chain and repeats.

**Methodological interpretation:** distinguish a better bound on a fixed
description from the discovery of additional structure. State a progress
quantity and account for the added representation. Moving a remainder into an
extra coordinate can merely move the next closure question upstairs.

The paper's restriction-of-scalars step provides a separate useful caution:
viewing a module of ring degree n and rank k as degree n/2 and rank 2k can
preserve its vectors and norm (p. 43). Re-expression is not automatically
information-losing coarse-graining or a new temporal dynamics.

## W1 — Native wet conventions and a baseline derivation to check

These definitions and the following derivation come from the wet-math
conversation/intake, **not** from Anthropic. They are supplied for independent
checking, not as an accepted lab result.

On a finite Boolean state space X={0,1}^n, with E:X->X:

`D(x)=x XOR E(x)`; `I(d,x)=x XOR d`; `E(x)=I(D(x),x)`;
`G(x)=D(E(x)) XOR E(D(x))`.

Because E(D(x)) is determined by D(x),

`(D(x),G(x)) <-> (D(x),D(E(x)))`

by the invertible relabeling `(d,g)->(d,E(d) XOR g)`, whose inverse has the same
form. Therefore the two observations induce the same partition of X. Adding
the complete raw G cannot distinguish fewer or more states than adding one
future D output. A potential advantage must concern locality, encoding or
costs, not a smaller information partition relative to that exact baseline.

For any seed P and extension Q=(P,h), full autonomous closure requires

`Q(x)=Q(y) => Q(E(x))=Q(E(y))`.

It is not enough that P(E(x)) be predictable from Q(x); h(E(x)) must also be.
In particular, `(D,G)` predicting next D does not establish its own closure.
An arbitrary definition of I that ignores its proposed change, or a relabeling
of unrelated operations as D and E, supplies no explanatory identification.

No natural reconstructive D/E/I triple or equality with Groovy G has been
identified in the cryptographic constructions. This remains an open mapping
question, not a negative theorem saying no such mapping can ever exist.

## B1 — Established baseline and the novelty boundary

Hopcroft, *An n log n algorithm for minimizing states in a finite automaton*,
Stanford technical report STAN-CS-71-190, January 1971, explains successor-based
refinement of an output partition. For the one-transition finite deterministic
case, use the ordinary stable refinement of the seed observation as the baseline.
The sequence `(P,P o E,...,P o E^t)` provides a direct reference construction;
cite established automata theory rather than rebranding its termination as a
wet discovery. An implementation's actual complexity must be measured or proved;
citing Hopcroft does not make a naive implementation run in n log n time.

Closure alone is not a useful objective: constant observations are trivially
closed but generally discard the seed, and the full-state observer is trivially
closed without compression. Preserve a nonconstant seed and charge information,
lookahead, computation, update representation, search and verification separately.
Evaluation on a full finite ring proves only that finite-domain statement.

## Existing graph connections to inspect, not automatic support

SOURCE_PINS carries exact definition refs and the catalog snapshot, including
`summary-collision`, `gram-versus-index`, `equivariance-uniqueness-gate`,
`joint-liftability-quotient`, `survivor-obstruction-recursion`, and the corrected
`lift-class-quotient`. Their scoped assessments do not assess this import.

Particularly important: the corrected lift-class method uses a **spatial linear
difference** and a restricted mod-four perturbation class. W1 above uses the
**temporal Boolean change** x XOR E(x). Keep these operators and domains distinct.
The older same-ID method was marked needs-revision; resolve exact references.

Candidate graph connections are source-method descriptions, analogy to wet
lifts, constraints on realizable image data, baseline equivalence to finite
partition refinement, full-observer closure, and a costed progress-versus-added-
structure question. The admitted lab may reject, narrow or make no extraction.
These phrases are not registered graph or concept IDs. Fresh generalized
methods require their own evidence and independent assessment.

## Requested return from the lab

Preserve the sources and their limits; audit the elementary baseline derivation;
retain useful positive and negative method constraints in normal finding/method
sidecars; run at most the conditional small pilot in the parent packet. Distinguish
source correctness, fidelity of our summary, validity of a transfer, and usefulness
on the finite target. They are separate questions with separate evidence.

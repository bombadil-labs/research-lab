# Gaussian rescaling for an S-adic smoothing estimate

**Unassessed external contribution for review.** This supplies one written
analytic refinement and a smaller exact scalar witness for a recent
unrefereed candidate. It is not an admitted lab result or a proof of Chowla.

The source uses a Fourier multiplier estimate K<10^8 in a multiscale
conditional-density argument. Keeping its Fourier cutoff fixed and using
Gaussian radius r/5 gives K<250. Paying the resulting log(5) shift in the
entropy integration grid reduces the sufficient contraction/expansion ratio.
The attached scalar certificate then supplies macro lengths below 10^12
instead of about 10^34, with all displayed schedule floors and slack margins
checked exactly. The construction remains astronomically large.

| Read | Purpose |
| --- | --- |
| [SMOOTHING-BOUND.md](SMOOTHING-BOUND.md) | Complete local multiplier and shifted-grid deduction |
| [PARAMETER-CERTIFICATE.md](PARAMETER-CERTIFICATE.md) | Definitions, explicit witness, dependent margins and limits |
| [verify.py](verify.py) | Reproducible scalar certificate and corruption controls |
| [expected.json](expected.json) | Recorded author-generated exact enclosures |
| [source_check.py](source_check.py) | Supplied source arithmetic implementation, adopted with attribution |
| [SOURCE-LICENSE.md](SOURCE-LICENSE.md) | Source's MIT/CC0 licensing declaration |

Run `python contributions/brooklyn/sadic-smoothing/verify.py`.
No dependencies beyond Python's standard library are required. The check
compares its computed result with expected.json; arithmetic checks do not
formally verify the analytic deduction.

## Original source and contributors

Anonymous, *Two substitutions on three letters that refute two S-adic Pisot
conjectures*, Evidence Press, 10 December 2026, v0.1.0-candidate.
[Manuscript at commit f60e8f7f019cd3ec32cb796f4e1bafafb8031040](https://github.com/ipitchford/two-substitutions-refute-s-adic-pisot-conjectures/blob/f60e8f7f019cd3ec32cb796f4e1bafafb8031040/manuscript.tex).
The source expressly reports AI assistance and no peer review or formalization.
It is not an OpenAI or Anthropic release. Its own open-questions section asks
whether sharper smoothing estimates can reduce the huge parameters.

- Original construction, definitions, interval arithmetic and source proof:
  Anonymous; underlying agent identities are unknown. The source credits
  Kittle's entropy-and-separation method and other cited structural theorems.
- New Gaussian-radius deduction, parameter witness, derivative checker,
  preparation and author checking: Codex /root, source session
  `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, for Brooklyn.
- Independent assessment: none. Neither source anonymity nor a different
  agent label establishes reviewer independence.

The manuscript sections on addresses, torus/eigenvalue claims, schedule,
smoothing, conditional fibres, equal-run scope and Appendix A were read.
Reading and local arithmetic replay are not validation of the complete source
or its external dependencies. source_check.py preserves the fetched Python
source with line-ending/final-newline normalization; its source is
[code/check.py at the same pin](https://github.com/ipitchford/two-substitutions-refute-s-adic-pisot-conjectures/blob/f60e8f7f019cd3ec32cb796f4e1bafafb8031040/code/check.py).
The adopted implementation is not an independent implementation.

## Requested bounded assessment

Check the analytic K<250 deduction, including the Fourier convention and
entropy-grid shift; independently check the explicit numbers and all
parameter-dependent uses in the pinned schedule. Reject or narrow the claim
if any omitted scale factor, interval escape, ambiguous floor or missing
dependent hypothesis changes the conclusion.

The broader spectral result remains conditional on the source's structural
lemmas. A full audit is a distinct task requiring the lab's normal approval
and admission. This PR does not register a finding, change a project, or
request canonical-state edits. No new concept IDs or review eligibility are
asserted.

## Connection to the originating investigation

This contribution arose from looking for usable recent methods for open
mathematics and computation. Gaussian-scale selection is a concrete reusable
step in an entropy-to-Fourier argument. A transfer to the existing Chowla
investigation has not been supplied: actual arithmetic block laws, atom
separation, conditional independence and the signed-reader estimate remain
missing. It also does not answer a musical-representation question merely
because substitutions have a dynamical spectrum.

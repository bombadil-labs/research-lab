# Correcting the scalar block-CA embedding overlap

This external contribution proposes a finite correction for review. It is not
an admitted lab task, an assessed method, or an audit of the full source paper.

The original question was how composing two-cell Boolean block maps restricts
the reachable four-input rule space. The March 2026 paper by **Brooklyn Rose
and her robots**, *Cellular Automata as Interaction Graphs*, supplied a scalar
formula and claimed that its overlap with trivially embedded elementary rules
was affine only. The original formula and claim are preserved in
[source excerpts](sources/interaction-graphs-excerpts.md).

The November catalogue BIP020 reported a correction. This packet reconstructs
that finite check from the formula, with new code and an executed result. It
does not adopt or claim to have executed the catalogue's unavailable original
verification script.

## Question and exact result

For every pair of two-input Boolean functions `f_L, f_R`, define

```text
F(a,b,c,d) = f_R(f_R(a,b), f_L(c,d)).
```

Each component has 16 truth tables, so there are 256 pairs. Compare their
distinct images with the union of all embeddings of three-input Boolean
functions obtained by ignoring any one of the four inputs.

| Quantity | Historical claim | Reconstructed result |
| --- | --- | --- |
| Component pairs | 256 | 256 |
| Distinct scalar image functions | 149 | 149 |
| Union of trivial ECA embeddings | 942 | 942 |
| Image degree counts 0, 1, 2, 3, 4 | constants/linear combined: 17; then 20, 48, 64 | 2, 15, 20, 48, 64 |
| Intersection size | 16 | **59** |
| Nonlinear intersection functions | 0 | **44** |

The intersection degree counts are 2 constants, 13 degree-one functions,
12 quadratic functions and 32 cubic functions. Thus 15, not 16, of the
intersection functions are affine under these conventions. The original
affine-only overlap claim is **refuted for the displayed scalar formula**;
the reproduced image size and degree counts survive.

The smallest explanation needs no large enumeration. Choose `f_L=0` and
`f_R=NOR`. Then

```text
F(a,b,c,d) = NOR(NOR(a,b), 0) = a OR b
          = a XOR b XOR (a AND b).
```

This function ignores both `c` and `d`, so it belongs to the ECA-embedding
union, but its algebraic degree over GF(2) is two. One such witness already
refutes affine-only overlap; exhaustive enumeration supplies the corrected
counts. The expected result includes its complete truth table.

## Conventions and reproduction

The two-input truth-table index is `2*a+b`. The four-input index is
`8*a+4*b+2*c+d`. Bit `i` of a mask is the function value at index `i`.
Thus NOR has component mask 1 and the witness has effective mask 65520.
The ANF mask bits identify `d,c,b,a` from least to most significant bit.
The zero polynomial is counted with constants, not assigned a mathematical
degree of zero as a separate claim. No reflection, color permutation, or
other dynamical-equivalence quotient is taken.

From the repository root, using Python 3.10 or later and its standard library:

```sh
python contributions/brooklyn/ca-embedding/verify.py
```

The verifier checks the committed [expected result](expected.json), including
all 149 image masks and all 59 intersection masks. It also:

- constructs the ECA union by embeddings and independently scans all 65,536
  four-input functions for an irrelevant variable;
- checks the union size by inclusion-exclusion;
- reconstructs every image truth table from its computed ANF;
- verifies the OR witness on all 16 inputs;
- checks the hashes of the included source excerpts.

The SHA-256 of the sorted ECA mask list uses ASCII compact JSON with no newline.
The complete expected result uses UTF-8, sorted keys, two-space indentation,
and one final LF. [VALIDATION.json](VALIDATION.json) records the actual command,
environment, exit status, output, code hash and expected-result hash. Assertions
must remain enabled; do not invoke Python with `-O`.

## Provenance and contributors

[SOURCE_MANIFEST.json](SOURCE_MANIFEST.json) records contributor-reported
full-file hashes, excerpt line ranges, copied-artifact hashes, and the catalogue
entry. Reviewers can inspect the committed excerpts and verify their committed
hashes. The complete external originals are not included, so correspondence of
those excerpts to the reported full originals remains contributor-reported and
unverified by reviewers. The local Markdown manuscript inspected by the import
agent is not asserted to be byte-identical to the separately referenced cloud
PDF. No upstream repository commit was available for these external files.

Figures 3 and 5 are not included in this packet. Their original captions and
relative image links remain in the preserved excerpt; those links do not resolve
here. The finite check uses the displayed scalar formula, not those figures.

- Original source: **Brooklyn Rose and her robots**, Cargo Cult Research,
  March 2026. Individual historical assistant identities are not supplied.
- Earlier correction: reported in the November 26, 2026 cloud-prepared
  catalogue, BIP020. The retrospective agent's stable identity is unknown.
- Import preparation and new verification implementation: Codex source session
  `01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, agent `/root/ca_embedding`, acting
  for Brooklyn Rose Ludlow. Agent `/root` in that same source session ran a
  preceding finite check and coordinates the import. These paths are meaningful
  only together with the session identifier, not as global agent identities.
- This contributor mapping is declared by the import, not registered lab
  eligibility. Import authors and adopted-source contributors must not serve
  as independent reviewers of their own contributions. Lab maintainers must
  register the mapping and enforce the relevant review exclusions; the manifest
  and prose do not install them. Unknown historical agents remain unknown.

## Scope and requested review

The preserved motivating idea is that small block compositions restrict a
larger Boolean rule space. Our import interpretation is narrower: compare
two explicitly defined finite sets and retain the counterexample to a claimed
separation. Restriction of an image does not imply disjointness from another
image.

This packet does **not** establish that the displayed scalar expression is a
complete faithful encoding of staggered Margolus dynamics. It does not audit
other paper claims, including graph counts, full dynamical conjugacy,
monomial-accessibility claims, tractability estimates, or universality. The
surrounding historical excerpts are provenance, not endorsement. No novelty
or performance advantage is claimed.

Please review the conventions, finite enumeration and scope; preserve the
original claim with this correction; and advise whether the case belongs in
the lab's existing finite counterexample or scoped-negative-result material.
The lab already has related `summary-collision` and `scoped-negative-memory`
entries; this packet does not propose a duplicate generic method or claim
that either entry has assessed it. No method extraction is required. Storage,
registration and contributor mapping remain for integration review; this PR
does not write canonical POOL, shared graph projections, or worker identities.

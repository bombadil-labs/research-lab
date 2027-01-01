# The complete cubic overlap-witness family is excluded

December 12, 2026. Validated finite-dimensional calculation for the original four-site R8 Barker model at beta=1, J=5, kappa=7/10. Contributor preparation, awaiting independent lab assessment.

For the full 29-dimensional resonant Hermite space through degree three, the matrix

`A − (alpha/2)e0 e0*`

is positive definite. Here `A_ij=<psi_i,C psi_j>`, `C=-E_omega K E_omega`, the first basis vector is the normalized original observable f, and `alpha=<f,Cf>`.

This excludes every vector in that space from satisfying the direct overlap witness

`<v,Cv> < (alpha/2)|<f,v>|²`.                              (1)

A subsequent fixed-form check also certifies `A−(alpha/2)I` positive definite on this same space. Thus every nonzero cubic-space vector has Rayleigh quotient strictly above alpha/2. Neither finite result proves a full-operator spectral gap or absence of observable mass below alpha/2. The original slow-mass question remains open. Both calculations use saved certified rate moments; they add no quadrature and make no inference from numerical eigenvalues alone.

## Why this is a relevant but limited witness

Let `nu_f(S)=<f,1_S(C)f>` be the spectral probability measure of f. If `nu_f([0,delta))=0` for delta>0, then the spectrally defined `C^-1/2 f` exists and has squared norm at most 1/delta. For every v,

`|<f,v>|² = |<C^-1/2 f,C^1/2 v>|² <= <v,Cv>/delta`.

Consequently a strict violation proves positive observable mass below delta. For `v=sum_j z_j psi_j` in an orthonormal basis beginning with f, the violation is precisely

`z* [A−delta e0 e0*] z < 0`.

The positive-definite result at delta=alpha/2 therefore rules out this **finite overlap-witness family**. The rank-one subtraction is essential: replacing it by delta I asks a different question. Other witness families, higher-degree spaces, and more precise spectral information are not excluded.

The model, normalized observable, and source attribution are preserved in the [R8 excerpt](../sources/R8-excerpt.md) and [source manifest](../SOURCE_MANIFEST.json). The original source SHA256 is `187bf08f7c020218af219f2006a8042cd8c58ef4c8c6c6fcba725ed2988c2482`.

## Exact basis and physical flips

Use the fixed real normal-mode matrix V, positive frequencies Omega, and standardized independent Gaussian coordinates X,Y from the [cubic coefficient derivation](barker-cubic-coefficients.md). Put `z_j=(X_j−iY_j)/sqrt(2)`. Every basis vector has the common phase i:

```
psi_0 = i z_0,
psi_(0,0,0) = i z_0(|z_0|²−2)/sqrt(2),
psi_(g,j,k) = i z_0(z_j conjugate(z_k)−delta_jk), g!=0.
```

The seven frequency groups have multiplicities `(1,1,2,2,1,1,4)`. All ordered pairs j,k in each group are retained, including off-diagonal directions inside degeneracies. The dimension is `1+sum_g multiplicity(g)^2=29`. The existing [resonant projection](../RESONANT-PROJECTION.md) identifies this complete cubic space; no basis selection was made after seeing the matrix.

If J_n flips the physical vector-position and vector-momentum coordinates at site n, the maps in standardized normal coordinates are

`X'=Omega V^T J_n V Omega^-1 X`, `Y'=V^T J_n V Y`.

They are involutions. The position map is generally not orthogonal after whitening. An orthogonal reflection of X would change the physical model and is not used.

The exact [frame marginal](../FRAME-MARGINAL.md) gives the nine-channel rate r(t_n), including kappa. For resonant vectors the Dirichlet matrix is

`A_ij=(1/2)sum_n E[r(t_n) conjugate(Delta_n psi_i) Delta_n psi_j]`.   (2)

This formula uses the actual reversible Barker rate. Replacing it by a constant would not preserve Gibbs detailed balance for the physical position flip.

## Conditioning reduces the matrix to existing moments

At site n the previously verified four-coordinate square root gives `zeta=G_n X`, with `G_n G_n^T=I4`, and

`t_n=sum_l tau_l zeta_l²`.

The tau values and their order `(A+,A−,B+,B−)` are identical at all four sites, as established in the coefficient derivation. Conditional on zeta, X has mean `G_n^T zeta` and covariance `I−G_n^T G_n`; Y remains independent standard Gaussian.

Represent each original, flipped, or conjugated linear form as `l_i=a_i X+i b_i Y` with real coefficient rows. Then

```
E[l_i|zeta] = a_i G_n^T zeta,
Cov(l_i,l_j|zeta) = a_i(I−G_n^T G_n)a_j^T − b_i b_j^T.
```

Covariance here is bilinear. The left conjugation in (2) is applied explicitly by changing b_i's sign before contracting. Conditional Wick expansion sums partial matchings: each matched pair contributes its covariance and each unmatched index its conditional mean. Products have at most six linear factors, hence at most 76 partial matchings.

The entire product of conditional means is formed before coordinatewise odd monomials are discarded. That final deletion is justified because r(t_n) is even in each zeta coordinate. Only the 35 moments

`E[r(t) zeta^alpha]`, all alpha even and total degree at most six,

remain. They are imported as rational enclosures from the existing [fourth-moment receipt](barker-certified-l4-residual.json), whose [derivation](barker-local-fourth-moment.md) supplies their analytic integration/error ledger. No estimated Gaussian covariance or new numerical integration enters this contraction.

The common i phases cancel in the conjugated products. All conditional means and covariances above are real, so the matrix entries are exactly real even for the ordered complex degenerate directions. Equivalently, Y reversal conjugates the unphased basis while preserving the law, rates, and flips. No imaginary interval is silently discarded.

## Validated result and controls

The frozen [runner](barker_cubic_dirichlet.py) uses python-flint 0.9.0 at 256-bit Arb precision. It verifies exact hashes and model/basis metadata before importing the geometry or reading the saved moments. Rational interval endpoints are checked for correct ordering before conversion to balls.

The runner's preliminary phase passed all 644 named check records, retained in the full receipt, including:

- the existing normal-mode phase, covariance, and conditioning identities;
- all physical flip involutions and the full unweighted basis Gram matrix;
- selected constant-rate conditional contractions against a separate unconditional Gaussian Wick recursion;
- all 29 actual Barker first-column entries against the separately computed public coefficients of g=-Cf, and A_00 against the saved alpha;
- a positive example and a strictly negative rational-vector example for the certificate routine.

The constant-rate controls check algebra only; they do not incorrectly compare a nonreversible constant-rate Dirichlet form with the actual generator coefficients.

The [full receipt](barker-cubic-dirichlet-results.json) contains all 435 independent **lower-triangle** entries, their exact rational endpoints, and 2,413 named check records. Reverse conjugate pairings were evaluated independently for Hermitian consistency. The first column was recomputed, not replaced by saved values.

For scale, the newly contracted A_00 is enclosed around

`4.1448091953251702138096640190610667 × 10^-9`,

inside the earlier alpha enclosure. The exact saved intervals, not this displayed decimal, are used in the certificate.

The runner forms `A/A_00 − (1/2)e0 e0^T` with outward interval arithmetic and performs LDL factorization. **All 29 pivot intervals have strictly positive lower endpoints.** Inductively each interval encloses the corresponding exact pivot, proving the stated positive definiteness. The first pivot encloses 1/2; the others are also strictly positive. No rounded eigenvalue is used as evidence.

The separate [standard-library checker](barker_cubic_matrix_check.py) reads the saved rational matrix intervals without importing the producer or Arb. It performs interval Schur elimination with outward rounding to a fixed 160-bit dyadic grid. Its [receipt](barker-cubic-matrix-check.json) independently certifies all 29 positive pivots, with positive and rejecting controls. It adopts the matrix-enclosure derivation and prior integration certificates; it does not replay those integrations.

The published-layout full run took approximately 4.36 seconds under CPython 3.14.2. This is an execution observation for this finite calculation, not an asymptotic speed or hardware guarantee. Caches retain scalar contractions and are released between sites; no full polynomial expansion in 24 variables is cached. Publication changes only made paths portable, fixed output newlines, and rejected optimized Python mode; the matrix intervals, certificate and controls exactly match the earlier preparation run.

## Follow-up: every cubic Rayleigh quotient exceeds alpha/2

After the overlap result was frozen and published, a separate test fixed
`Q_R=A/alpha-(1/2)I_29`, with unchanged basis, input intervals, precision and
threshold. The [Rayleigh checker](barker_cubic_rayleigh_check.py) validates the
pinned original packet, normalizes every entry by the positive alpha enclosure,
and subtracts 1/2 from **all 29 diagonal entries**. It reuses the original
checker's rational interval operations; it does not reconstruct the matrix.

The [receipt](barker-cubic-rayleigh-results.json) certifies all 29 strictly
positive Schur pivot intervals. Identity, indefinite and singular controls
pass; a failed pivot is recorded as inconclusive, not as a negative vector.
For any nonzero coefficient vector z, orthonormality gives

`<v,Cv>/||v||² = z*Az/(z*z) > alpha/2`.

This closes the cubic Rayleigh search at this threshold as well as the earlier
overlap family. It provides no bound for vectors outside the finite span.
In particular, compression eigenvalues are not lower bounds for the full
operator's spectral support, and low spectral mass of f remains undecided.

Root replayed the published layout and compared every mathematical interval
and control with the preparation receipt: they agree exactly. Packaging only
removed a local protocol-file dependency, made the validation receipt path
relative, and fixed output newlines. Codec independently reimplemented
outward 160-bit rational LDL without importing either submitted checker and
confirmed 29 positive pivots overlapping the saved Schur pivots. This is
contributor QA of the saved matrix, not a second matrix derivation, new
quadrature, formal proof compilation, or independent lab assessment.

The runner rejects optimized Python mode and outputs inside its input packet.
It writes an input-validation receipt beside the requested output. The saved
validation hash equals the existing `barker-cubic-matrix-check.json` hash;
that unchanged file supplies the validation contents. Reproduce with only
Python's standard library, from this directory:

```text
python barker_cubic_rayleigh_check.py --packet-dir . --output ../rayleigh-check.json
```

The runner SHA256 is `c0b4c6cb58c199214e3823296fa5d3bab2f4ec347e9aa796c9cee727e0985363`;
the saved Rayleigh receipt SHA256 is
`0996d9a99529985e59a99639ecf0fc1f176d4b3f867f8c216e3b58ed36a26028`.

## Reproduction and provenance

From this `certified` directory with the existing [pinned dependency](requirements.txt), without Python's `-O` option:

```text
python barker_cubic_dirichlet.py --packet-dir . --full --output ../cubic-replay.json
python barker_cubic_matrix_check.py --receipt barker-cubic-dirichlet-results.json --producer barker_cubic_dirichlet.py --output ../cubic-check.json
```

The full run includes the preliminary controls; omit `--full` to run only those. The second command checks the published receipt without python-flint; change `--receipt` to `../cubic-replay.json` to check a reproduction. The runner deliberately requires an output outside its authoritative input directory. It validates the existing rate and coefficient receipts rather than regenerating them. Input paths are relative to the producer's directory, and exact hashes pin their identities. A modified input is rejected. Both scripts reject optimized Python mode so their assertions remain active.

| Input or implementation | SHA256 |
|---|---|
|barker_certified_coefficients.py|1e76bad52f1fa2857d6fc4ee0045a3e1f754adef4cbbc1ade00478d054e7f352|
|barker-certified-l4-residual.json|ec8d38f899bd7b3fed4f8faf414d51600f63387799d924252745c04398f13e55|
|barker-certified-coefficients-barker.json|8d806fae9a12503e1aa8d114b93635a455d7081ac4db6bd2c960a745206f8923|
|barker_cubic_dirichlet.py|938d075b78163a24e22f86b25769fe503983c4bf3963e90a149ecbbc561269c6|
|barker_cubic_matrix_check.py|fe8674656d7230b85c0333b5dbc30b2c481fcaa58e7126ebb233a5bdaf05fdd2|
|barker-cubic-dirichlet-results.json|4bee48f1d699dc6e6782d39158cb203b522ee21a9c86bcd9ebe0129dd497e7b5|

Reproduction changes timing metadata, so compare the mathematical enclosures and frozen source hashes rather than expecting a byte-identical new receipt. These interval calculations and written arguments are not a compiled formal proof or independent lab assessment.

## Attribution and remaining question

Brooklyn supplied the research agenda and original archive. The R8 manuscript supplies the model; individual sentence authors remain unspecified in the preserved source. This calculation inherits the source, projection, frame marginal, moment integrals, and coefficient derivations credited in [RESULTS.md](RESULTS.md).

In preparation session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, root proposed and froze the full-family test, specified its scope, and executed it. derivative_audit implemented the conditioned Wick matrix and interval certificate. codec_design_review reviewed the physical-flip/conditioning design and actual code; continuation independently checked the certificate/provenance and saved receipt. These are contributor-side checks, not independent lab assessment or proof-assistant compilation.

For the Rayleigh follow-up in the same session, root fixed the form before
execution, replayed and packaged the result; derivative_audit implemented the
saved-matrix extension; codec_design_review independently checked the finite
implication, code and rational certificate. The prior source and matrix
contributors above remain part of the result's provenance.

The finite overlap and Rayleigh witness families are now exhausted at the frozen threshold. The result does not compute the full third spectral moment, decide whether nu_f([0,alpha/2)) is positive, or locate spectral support near zero. A next approach must change the justified witness or its space; it should not rerun this same 29-dimensional calculation as an open question.

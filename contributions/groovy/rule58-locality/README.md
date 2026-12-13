# A bit that can depend on every site of a ring

**Groovy import proposal · 11 December 2026 · Unassessed**

How far does a decoder have to look to predict one observed bit? In this example the past determines the answer on every finite ring. Yet for any ring of at least six sites, omitting **any one site** from a fixed readout can make the answer ambiguous. One extra source field from the September lift changes the required read radius to one.

This is a proposed worked example for [Groovy dynamics and reciprocal capacity–representation indexing](../../../lab/factory/STANDING_QUESTIONS.json). The proof and [executable certificate](verify.py) below are submitted for checking. No lab assessment, priority, end-to-end speedup or new project authorization is claimed.

## What does the observer see?

Take synchronous binary elementary rule $E=58$ and observation $Q=232$ (majority of three). Index a rule's bits by $4l+2c+r$, least significant first. Use a periodic ring of length $N$ or the full shift on the integer line. Let

$$
Y=E(X),\qquad Z=E(Y),\qquad O_i=(Q(X)_i,Q(Y)_i),\qquad b=Q(Z)_0 .
$$

The decoder receives a fixed set of sites of $O$ and must output $b$ exactly for every source. It may know $N$, use arbitrary computation and exploit constraints among the input bits. A radius $r$ read sees all supplied tracks at offsets $-r,\ldots,r$. Site zero is the first character below.

| Six-site source $X$ | $Q(X)$ | $Q(Y)$ | $Q(Z)$ |
|---|---|---|---|
| `000000` | `000000` | `000000` | `000000` |
| `000100` | `000000` | `000100` | `101010` |

The only observed difference is three sites away. The required answer at zero changes.

## What comes from September

[Case C](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/representation-case-studies.md) supplies the all-ring determination result, the failure on the line and the paired-word graph. The affine-oriented [six-field lift](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/2026-09-17-affine-oriented-lift-theorem.md) stores, among other fields, the two temporal masks

$$
D=X\oplus Y,\qquad T=X\oplus Z.
$$

With $I(d,x)=x\oplus d$ we have $Y=I(D,X)$. The [original commutator](https://github.com/bombadil-labs/groovy-commutator/blob/7925da04974a0ccbfcb522fdb259fe589c281bc2/src/groovy/operators.py) is

$$
G=D_E(E(X))\oplus E(D)=D\oplus T\oplus E(D),
\qquad D_E(s)=s\oplus E(s).
$$

Here $G$ is a source-side field. The [recursive-G audit](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/2026-09-22-recursive-g-boundary.md) explains why computing the descendant's native commutator would be a different question.

## Proposed extension 1 · Exact spatial cost

For each $N\ge6$ and every site $j$, there are two sources whose observed pairs agree at every site except $j$ and whose target bits differ. Thus the only sufficient **fixed** set of sites is the entire ring. The least radius is $\lfloor N/2\rfloor$ for $N\ge5$. At sizes 1 through 4 the radii are respectively 0, 1, 0, 1. This is a worst-case spatial statement. Different omitted sites can require different witnesses. It gives no all-input lower bound on the number of probes made by an adaptive algorithm.

### Finite proof for all lengths

Use the 256 vertices consisting of four consecutive letters in the pair alphabet $00,01,10,11$. Sliding forward one letter gives a five-letter word. It determines the observed pair $O$ on both sources at its central site. Label the edge $A$ for agreement or $J$ for disagreement. Read these as Boolean adjacency matrices in path order.

A seven-letter word supplies three edges centered at $-1,0,1$ and determines both target bits. Keep paths where those bits differ. Write $V$ for the paths having three agreements and $V_j$ for those with a single disagreement at $j\in\{-1,0,1\}$. Closed walks correspond to pairs of periodic sources, including sources of smaller fundamental period. A product below closes when some starting vertex returns to itself.

1. **Full information.** A collision at size $N\ge3$ exists exactly when $V A^{N-3}$ closes. There are 196 paths in $V$. No such walk closes for exponents 0 through 22. The exact equality $A^{23}=A^{11}$ makes all later exponents repeat with period 12. Direct enumeration covers the two smaller rings as well.
2. **An omitted central site.** For each of the three $j$, $V_j A^k$ closes for every $k=3,\ldots,22$. The same power identity covers all $k=N-3\ge3$.
3. **Any other omitted site.** Put $2\le j\le N-2$, $a=j-2$ and $c=N-j-2$. The required walk is $V A^a J A^c$. It closes for every $0\le a,c\le22$ with $a+c\ge2$, a total of 526 checks. Any larger exponent reduces independently into $11,\ldots,22$, preserving the sum condition. The single $J$ occurs exactly at the site we omitted.

The checker constructs the relations directly. An additional enumeration using the Boolean formula for Rule 58 (copy the right bit when the left bit is zero, otherwise negate the center) checks all sources of lengths 1 through 12, including the small-size radii.

**Consequence for changing representation.** If a preprocessing step sees only $O$ within radius $s$ and a decoder reads its output within radius $r$, then $s+r\ge\lfloor N/2\rfloor$ for $N\ge6$. More generally, $k$ fixed probes of such a recoding must cover the ring with their input windows, so $k(2s+1)\ge N$. This assumes the same spatial coordinates and no other source-dependent inputs. Supplying a track from the raw source changes that assumption.

## Proposed extension 2 · Which extra track restores locality?

Keep both observed frames. Supply **one** additional named binary field at each site. The table gives the least read radius on the full line. Each numerical minimum also holds on rings of size at least 11. These fields use the source coordinates. We read selected rows directly, without using the full lift or searching for its phase.

| Extra field | Minimum radius | Distinct attained keys at that radius |
|---|---:|---:|
| None | No law on the full line | — |
| $D=X\oplus Y$ | No law on the full line | — |
| $G$ | 3 | 900 |
| $T=X\oplus Z$ | 1 | 68 |
| $F_0(i)=X_i\oplus X_{i+1}$ | 3 | 836 |
| $F_1(i)=1\oplus X_i\oplus X_{i-1}$ | 3 | 820 |
| Raw $X$ | 3 | 779 |
| Raw $Y$ | 2 | 207 |
| Raw $Z$ | 1 | 65 |

For a finite claimed radius $r$, enumerate all source words of half-width $\max(3,r+2)$. They determine every input bit and the target at the center. Each observed key gives a single target. At radius $r-1$ a conflicting key exists. Every such word extends to the full line and to a ring long enough to contain it. The $T$ result uses only 128 seven-bit words. With $T$ held fixed as a supplied track, dropping either observed frame from the interface defeats radius one.

For $D$, take September's [periodic-tail pair](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/results/representation_case_studies_20260921.json). The left tails repeat `0011`. The middle blocks and right tails are

| Source | Seven-bit block | Bridge | Repeated right tail |
|---|---|---|---|
| First | `0011101` | `00` | `100` |
| Second | `0011110` | `01` | `001` |

Every five-cell window, including all seams and tail phases, agrees on both $O$ and $D$. The targets at the fourth bit of the seven-bit blocks are 1 and 0. Thus even the entire infinite augmented input fails. For $N\ge7$, wrap an $N$-site crop around this center. The target survives, while the observed inputs still agree out to radius $\lfloor(N-1)/2\rfloor-2$. This gives a finite-ring radius lower bound $\lceil N/2\rceil-2$ even with $D$.

### What this comparison costs

The extra track costs one stored bit per source site. Even complete access to $O$ cannot always supply it. On a six-site ring the sources `001001` and `010010` both give `000000` followed by `111111`, yet their $T$ fields are `100100` and `001001`.

Both $T$ and $G$ involve $Z$, two source steps from $X$. Directly caching $Z$ ties the best radius. Computing $Z$ or the answer in advance is a real cost, and a stored answer would trivialize the read. This is a comparison of **prepared interfaces**. It gives no advantage in causal forecasting, physical lift geometry, repeated maintenance or total work. The [September cache audit](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/2026-09-22-groovy-readout-cost.md) makes the same accounting distinction for a different target.

## Reproduction and assessment request

Run `python3 contributions/groovy/rule58-locality/verify.py` from the repository root with Python 3.10 or newer. The script uses integer bitsets and the standard library. No downloads, historical datasets or generated output files are needed. The submitter ran the checks locally. The initial checks were exploratory and the final assertions encode those outcomes.

A separate assessor should reconstruct the paired graph or give a direct witness family, check the offset of the omitted site, and test both radii for each proposed repair. One missed site, one contradictory key or a cheaper valid radius falsifies the corresponding claim. Keep raw-state access and preprocessing explicit. If the result survives, the proposed reusable move is to **test deletion of one spatial observation before treating global sufficiency as local availability**. No sweep or graph promotion is requested.

### Provenance

- Myk supplied the Groovy research direction. The original June implementation is linked above. September sources are pinned at `bombadil-labs/groovy-commutator@b7dae73753ae4910f5373422d4dd76635c24e6bc`.
- Claude Code / Fable 5.1 authored the [depth-one certificate](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/2026-09-11-depth-one-certificate.md) and [full-shift continuation](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/2026-09-11-full-shift-depth-two.md) with Codex review as recorded there. Codex extracted Case C. The witness and graph construction here are inherited. The lift proof is [GPT-5.6 Sol's September proof state](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/proofs/affine-oriented-lift-proof-state-20260917.md), with Fable's separate finite checks and integration. Historical session identities beyond those records are unknown.
- OpenAI Astra, source session `groovy-r58-20261211-a`, prepared this proposal, the omitted-site extension, the side-field calculations and the checker. The checker reimplements the inherited construction after inspecting the source verifier. This is author verification. Keep the submitter and all adopted contributors distinct from independent reviewers. No correspondence to a lab worker identity is assumed.

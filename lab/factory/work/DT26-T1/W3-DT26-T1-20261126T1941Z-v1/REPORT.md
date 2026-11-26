# DT26-T1 — When the derivative forgets the domain of the inverse

W3; original admitted attempt W3-claim-DT26-T1-r375-20261126T1941Z-v1. Claim revision 376, substantive checkpoint accepted revision 377. Original mathematical design W3, administrative W2 planning only; no scientific code, derivation, adoption or checkpoint contribution from W2. Frozen packet 87cb41ed1261d11292cd5bdd0683b87a0868d9ba:lab/factory/research-programs/DT26-DOMAIN-TRANSPORT.md; exact administrative copy 7767e65e08dea9cba392a356eeecfa21a35648ce. E-B was already canonically complete before this run. No T2 experiment performed. Independent review pending.

## Exact setting and criterion

For the frozen binary rings n=6,8 and rules 0,30,90,110,204, let E be the simultaneous nearest-neighbor update, D(x)_i=x_i XOR x_(i+1), and U(y) the unique predecessor if exactly one exists, undefined otherwise. This is a deliberately partial inverse, not a new definition of wet-math I. The fibers of D consist of precisely two complementary states: if D(x)=D(y), the XOR difference x XOR y is constant around the ring, so y=x or y=not x. All 32/128 derivative labels are occupied.

**Elementary partial descent criterion.** Let s:X→Y, with Y restricted to occupied labels, and f:X⇀X. A partial g:Y⇀Y with dom(f)=s^-1(dom(g)) and g(s(x))=s(f(x)) for all x in dom(f) exists iff (i) every s-fiber is wholly defined or wholly undefined for f, and (ii) s(f(x)) is constant on each defined fiber. Necessity follows from the preimage equality and single-valuedness. Sufficiency: define g(y) on the wholly defined fibers using any representative; (ii) makes the output independent of representative. Equivalently the exact tagged answer (undefined or defined with represented successor) factors through s. This criterion is standard elementary mathematics, not a novelty claim. A weaker map defined on wholly safe fibers need not represent all of dom(f). Existence of a partial map without domain reflection is not the same contract.

## Execution

The original immutable plan was committed before the census. census.js was executed as its JS function in the local tool runtime; node census.js is a reproduction command, not a claimed second execution. It enumerates all states and builds inverse lists with a tuple rule lookup; an independently coded bit-rotation implementation uses Boolean formulas (rule30=L XOR (center OR R), rule90=L XOR R, rule110=(center OR R) AND NOT(L AND center AND R), rule204=center) and direct predecessor filtering. These are independent implementations by the same worker, not independent peer review. Every transition, predecessor list and derivative agrees. For all ten cases it compares direct tagged-answer table factorization with the two-part fiber criterion on D, the enriched representation DG=(D,gate), and the full state. On DG it separately tests output D and output DG. All controls passed; combined execution and validation measured 0.024 wall-clock seconds at millisecond resolution, other phases unknown, no speedup claimed.

| Rule | n | zero / one / multiple predecessors (state counts) | Both undefined | Mixed domain | Both defined, equal D output | Both defined, unequal D output | DG labels | Safe microstates / defined |
|---|---:|---|---:|---:|---:|---:|---:|---:|
|0|6|63/0/1|32|0|0|0|32|undefined|
|0|8|255/0/1|128|0|0|0|128|undefined|
|30|6|12/41/11|4|15|1|12|47|2/41|
|30|8|33/190/33|19|28|1|80|156|2/190|
|90|6|48/0/16|32|0|0|0|32|undefined|
|90|8|192/0/64|128|0|0|0|128|undefined|
|110|6|23/27/14|17|3|0|12|35|0/27|
|110|8|102/92/62|58|48|0|22|176|0/92|
|204|6|0/64/0|0|0|32|0|32|64/64|
|204|8|0/256/0|0|0|128|0|128|256/256|

Mixed domain means one unique predecessor and one state with none or multiple; the latter are kept distinct in FIBERS.json. Safe fibers are both-defined and equal D-successor fibers only; their microstates may not be invariant under future actions. Rule30 retains only two of 41 or 190 defined microstates under that conservative restriction, and Rule110 retains zero. Identity is a genuine positive control. Rule0 and rule90 pass only vacuously: rule0 has no uniquely invertible image, and E90(x)=E90(not x) so no image has a unique predecessor. Full state is an exact control in every case.

## Two distinct obstructions, witnessed at rule30 n=6

- Domain: y=000001 and z=111110 have D=000011. The former has the unique predecessor 111101; the latter has no predecessor. There is no domain-reflecting U on D. At n=8, 00010001 and 11101110 give the one-versus-two-predecessor contrast, not simply image/nonimage.
- Output: y=000101 and z=111010 have D=001111 and both have unique predecessors, 110101 and 001011. Their predecessor derivatives are 011110 and 011101. Both remain in the same DG fiber, so the gate bit cannot repair the output ambiguity. These are the lexicographically first domain and output witnesses in the respective n=6 census; all cases and predecessor lists are archived.

A gate sidecar is an oracle-computed bit here. It splits exactly the mixed fibers, making the domain saturated by construction. It leaves 12,80,12,22 output-conflict fibers respectively in the four nonlinear cases for DG→D and DG→DG (the latter also requires successor gate agreement). The occupied count is 2^(n-1)+number of mixed fibers; state-index widths for the nonlinear cases are 6,8,6,8 bits respectively, versus 5,7 for D and 6,8 for the full state. This is occupied-label accounting, not a measured economical encoder. In particular the gate sidecar has no advantage in fixed-width state-index bits over the full state at these settings. Nothing establishes a cheap algorithm to compute that bit from the derivative alone. A nonempty safe restriction is not an induced inverse on all microstates.

## Source and reusable yield

Wolfram, Statistical mechanics of cellular automata (1983), DOI 10.1103/RevModPhys.55.601, publisher abstract checked for the elementary nearest-neighbor setting; original linked PDF exceeds retrieval limit, so exact bit convention is the authorized packet, not a claimed full primary-paper verification. Hopcroft 1971, Stanford report p.1 (PDF page index 4, visually checked), describes output partition/refinement using successor distinctions. Valmari–Lehtinen arXiv:0802.2826v1 §§1–2 addresses partial-transition DFA minimization for accepted languages, related but not the exact derivative-output/domain-reflection contract here. No exhaustive novelty survey. The new worked finite CA contrast separates domain saturation, output sufficiency, safe restriction and enrichment. It is not a new general quotient theorem, rule class discriminator, RH/YM inference, or evidence about infinite CA.

The exact independently assessed summary-collision method is a reference (not code or derivation adoption): catalog pinned 1d8cc54ff451c0e5daf529253ab9b5513d548968; definition c1ddca26b7985f4fd7bcaeccb56d2bb8545568a1, visitor assessment e78de586a47ab3ad7a0392b9d8bfb6b8ead301d5. Tagging undefined as an exact distinct answer respects its finite deterministic guards. Complete census and richer fiber counts were independently implemented. No cost advantage, new method extraction or promotion claimed.

## Disposition

The numerical/structural prerequisites (i) and (ii) of T2's gate are met in rule30 n=6, the first eligible case by the frozen ordering. Whether a new explanatory question warrants T2 under condition (iii) is explicitly reserved for accepted independent review and synthesis: a gate or safe one-step restriction need not be stable under the joint E,U alphabet, but T1 did not test this. No T2 admitted or executed here. Preserve the other portfolio obligations and original deadline. Raw evidence at 4031681fcfe6eb293ce88144a4cf37e7c65505b7:lab/factory/work/DT26-T1/W3-DT26-T1-20261126T1941Z-v1/. This is an exact finite test and elementary argument, not yet independently reviewed.

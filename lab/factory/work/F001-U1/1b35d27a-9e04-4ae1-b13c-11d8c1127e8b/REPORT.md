# F001-U1 — Partial two-copy exchange: exact Wilson obstruction

**Assignment:** F001-U1 · **Question:** ym-replica-exchange · **Budget:** first of at most three.  
**Status:** bounded source investigation complete; **UNREVIEWED**, no Lean compilation, new physical decay estimate, mass gap, or PR.  
**Source:** [OpenAI-YM-20261028 at pinned commit](https://github.com/yang-mills-group/OpenAI-YM-20261028/commit/3456e5e75cf8d4cd558955a5c7638fba2d68f464). Exact file blob hashes in SOURCE_MANIFEST.json. Current upstream main Wilson/Law and RG/History file blobs matched the pin at inspection.

## We wondered, tried, learned

**Wondered:** Can two field histories exchange a local difference so that a distant physical observable only detects a disagreement that actually survives? This is an assistant translation of Myk's original narrative orientation, NOT a theorem Myk asserted. Pumps IP-09, IP-04, IP-06, IP-10. The translation reduces the rich question of continuity and narrative identity to an operation on two copies of the same field law; that loss is acknowledged.

**Tried:** Swap the four positive SU(2) links of a single plaquette between two independent copies of the actual finite-volume Wilson law. Use a second, disjoint plaquette as the remote probe. Check signs, exact pair-weight ratio, all crossed faces, and gauge compatibility. Then inspect the source-generated density and literature to decide if the operation can plausibly transfer.

**Learned:** The desired change of signs works, but **the naive coordinate partial swap is neither pair-law preserving nor equivariant under independent replica gauge transformations**. A concrete SU(2) center-valued witness has two-copy energy defect +4 and weight ratio exp(-4β), not 1. A separate pair of individually pure-gauge vacua can acquire energy 40 after the local swap simply because the two independently chosen gauge frames do not match. These are obstructions to this implementation, NOT nonclustering theorems.

**Decision for curator:** Retire a fixed-link, raw coordinate exchange as a free switching operation. Only revisit through a materially different gauge-aligned interface or graphical coupling with exact law, normalization, support, and a new source-derived quantitative mechanism. The underlying narrative question stays alive.

## Frozen question, falsifier, and scope

**Question:** Is a specified local exchange of two copies able to reverse a local observable contrast, preserve a disjoint exterior contrast, and leave an exactly controlled boundary weight defect? If not, which source term or gauge condition blocks it?

**Physical target beyond this unit:** normalized gauge-invariant connected response at positive physical separation for the actual selected 4D SU(2) history, uniform over cutoff/volume/stage/phase, then terminal/increment and physical-time spectral control. This unit does NOT attempt or prove that estimate.

**Source premises:** On the 4D periodic lattice the source Wilson energy is E(U)=sum over positive plaquettes p of G.price(faceValue(U,p)), with price(u)=1-ReTr(u)/repDim. Fundamental SU(2) gives price(+I)=0, price(-I)=2. The bare density is exp(-βE) against product probability Haar, normalized by the strictly positive partition function. See YM/Wilson/Law.lean and YM/Gauge/MatrixGroup.lean.

**Falsifiers:** one exact configuration with nonzero pair-energy defect at β≠0 defeats the putative weight-preserving swap; one independent gauge-transformed pair changing the defect defeats equivariance under the natural product gauge group. A finite center-valued witness is a test of a universal identity, not of typical continuous-Haar behavior.

## Exact algebra: standard, NOT new

Let ν be the product Haar law on positive links, μβ(dU)=Zβ⁻¹ exp(-β E(U))ν(dU), and B a set of positive links. Define T_B(U,V)=(U*,V*) by swapping only coordinates in B between independently sampled copies. T_B is an involution and preserves ν⊗ν. Take two bounded **real gauge-invariant** observables F and G with complete link-read supports reads(F)⊆B and reads(G)∩B=∅. Define Q(U,V)=(F(U)-F(V))(G(U)-G(V)). Then Q∘T_B=-Q, while whole-copy swapping reverses BOTH contrasts, so leaves Q unchanged.

Define δE_B=E(U*)+E(V*)-E(U)-E(V). The exact weight ratio is r_B=exp(-β δE_B). Change of variables gives the standard identity

Cov_μβ(F,G) = (1/2) E_{μβ⊗μβ} Q
             = (1/4) E_{μβ⊗μβ} [ Q (1-r_B) ].

There is no spatial bound in this identity. In particular the signed defect factor can be large when the reversed swap has negative δE.

For each source positive plaquette p whose four oriented positive links lie all inside B, its pair energies exchange. If all four lie outside B, they remain untouched. Therefore

δE_B = Σ_{p: 0<|boundary(p)∩B|<4}
 [price(faceValue(U*,p))+price(faceValue(V*,p))
  -price(faceValue(U,p))-price(faceValue(V,p))].

This is a **source-aligned written deduction** from Wilson.energy; not a Lean theorem, not a claim of screening. In general SU(2), matrix order and edge inverses in each face matter. The deterministic check below uses ±I where inverses equal themselves.

## Executed exact 4D SU(2) center-valued check

Local command executed: python3 check_replica_swap.py > checks.json; python3 -m py_compile check_replica_swap.py. Local SHA256: script 070447067475530c2ded0c655096da23084776e9e1ca8786674daa23763aa418; output dacb51d254f79fa7eaef5db87a399bf5f015f5cd0f3491c695b34292c54be3a0.

On the n=4 periodic torus, enumerated 1,024 positive links and 1,536 positive plaquettes. B is all four positive links of the (0,1) plaquette based at origin; exactly 20 positive plaquettes cross its boundary. F(U)=ReTr(faceValue(U,origin;0,1))/2 and G(U)=ReTr(faceValue(U,(2,2,0,0);0,1))/2. All four link reads of each are disjoint.

Take U everywhere +I and V with -I at three positive links: direction-0 at origin, direction-0 at (0,0,1,0), and direction-0 at (2,2,0,0), with every other link +I. The code calculates price exactly from the center sign on each of the 1,536 faces. The F contrast changes 2→-2 under T_B, while G stays 2→2. Thus Q is +4 before and -4 after a partial swap; under full-copy swap Q remains +4.

The original pair energy E(U)+E(V) is 32; after T_B it is 36. **δE=+4**, so r_B=exp(-4β). Exactly one crossing plaquette (origin;0,2) changes the pair energy; every noncrossing face is asserted unchanged. Inverting T_B produces the inverse ratio exp(+4β). Nothing here bounds the continuous-Haar expectation of the defect.

**Gauge countercontrol:** Start U=V=+I, gauge-transform only U by the SU(2) center gauge function g(origin)=-I, g(other sites)=+I. These two original fields are pure gauge and total E=0. After T_B, the pair energy is **40**. The same raw coordinate swap can therefore give sharply different defects on independently gauge-equivalent pairs. A common gauge transformation on both copies does commute with T_B, as separately asserted.

Importantly, F and G themselves remain gauge invariant; the **swap operator** is the noncovariant object. The pair law has independent gauge symmetry (g,h), whereas raw edge swapping is equivariant only under a common diagonal gauge. A gauge fixing, alignment of boundary frames or new edge-mode variable would be a **different** operation and must pay its own Jacobian/normalization and boundary coupling costs.

These are exact tests at SU(2) matrix values ±I, a continuous-Haar-null subset. They are not SU(2) Haar quadrature, generic mixing tests, or results for a selected generated law. The script uses central sign multiplication, not arbitrary quaternion/matrix arithmetic.

## Why the full selected law does not inherit a 20-face shell

Source RG/History defines Rep.eval(U)=exp(R.exponent U)×R.activities.gas R.p U; R.exponent=v|sites|-R.path.inChannels-R.activities.additive. RG/Activities defines gas as a **signed** sum over disjoint exact covers of configuration-dependent flags. WardBin.Gas.value is an exact shape-compression rewriting, NOT a positive polymer distribution. RG/Masks.inspected enlarges final read supports; RG/PathActions.kept tests all plaquettes with distance-dependent thresholds. Paths and atom supports are not automatically confined to this Wilson four-link shell. RG/Block.StepData.likelihood uses ONE shared site/bond tag collection, and its density sums over these joint choices.

Under a supplied History.Selected, the source conditional positivity result for Rep.eval can support the formal ratio

r_R = exp(δR.exponent) ×
      [gas(U*) gas(V*)]/[gas(U) gas(V)],

and δR.exponent= -δ(R.path.inChannels)-δ(R.activities.additive). This expression is valid only with **positive full selected factors**; it does not supply an all-configuration lower bound on the gas, nor permit signed individual K terms to be treated as probabilities. No Selected history has been constructed in this work. The full source-support and normalization questions remain open.

Consequently neither the finite Wilson crossing identity nor this ratio supplies a volume/cutoff/stage-uniform physical response rate. Do not infer reverse posterior mixing from forward read locality.

## Primary literature overlap / originality check

The basic two-copy difference and disagreement-coupling architecture is **not novel**. See van den Berg and Maes (1994), *Disagreement percolation in the study of Markov fields* (https://ir.cwi.nl/pub/1472). Forsström and Viklund (2025), *A current expansion for Ising lattice gauge theory* (https://arxiv.org/abs/2502.19942), already derive a current switching lemma for **Ising/Z₂ lattice gauge**. Hansen, Jiang and Klausen (2025), *A General Coupling for Ising Models and Beyond* (https://arxiv.org/abs/2506.10765), explicitly extend loop/cluster couplings to **Potts lattice gauge theory**, including section 4.1. Neither is a demonstrated source-valid SU(2) selected-law switching lemma. This is a **targeted** source and novelty spot-check, not a claim to have exhausted the literature or established priority.

## Evidence classes and stop gate

**Exact finite diagnostic:** face/link enumeration and SU(2) center-valued witness; deterministic Python with executed assertions and output receipts.  
**Source-aligned written deduction:** the Wilson crossing-energy and two-copy reweighting formulas.  
**Existing source:** positive bare Wilson law, Rep.eval components and conditional Selected positivity/gauge transport.  
**Unproved:** a gauge-compatible, normalized, quantitative exchange for full generated selected SU(2); physical connected decay, spectral bridge, mass gap.

**Outcome:** NARROW / retire the naive raw-coordinate partial swap; new mathematics **unreviewed**. The original idea of making a *difference* the protagonist survives, but this translation fails precisely at the relational join where independent gauge frames must agree. Curator should require a genuinely different source producer before any continuation.

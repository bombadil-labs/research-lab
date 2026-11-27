# Preserved historical source excerpts

These passages preserve the original wording, including the false overlap claim.
They are not endorsed wholesale. Source identity and hashes are in SOURCE_MANIFEST.json.

## Original lines 1-13

# Cellular Automata as Interaction Graphs: A Comprehensive Catalog of Types, Shared Rule Spaces, and Tractability Boundaries

**Brooklyn Rose and her robots**

*Cargo Cult Research*

March 2026

## Abstract

We adopt the framework of cellular automata over generalized Cayley graphs (Arrighi, Martiel, Nesme 2012, 2018) and specialize it to the computationally tractable subfamily of periodic, uniform-in-degree *interaction graphs*. Within this framework, we systematically catalog all standard CA types — elementary, extended-neighborhood, multi-color, totalistic, block (Margolus), second-order, and systems on 2D and 3D lattices — as specific interaction graphs, deriving their symmetry groups from graph automorphisms and their rule space sizes from the uniform in-degree.

We enumerate all distinct one-dimensional interaction graph types for small input counts, revealing that the named types in the literature are a small, highly symmetric subset of a much larger space: at n=3 inputs, only 1 of 3 contiguous-span types has a conventional name; at n=4, only 5 of 26 distinct types do. By explicit computation, we show that 256 one-dimensional Margolus block CA rules embed as exactly 149 unique rules in the 65,536-element space of 4-input binary rules, with completely disjoint nonlinear structure from trivially-embedded ECAs. We establish the tractability boundary: all binary CAs up to n=5 (approximately 1.07 billion equivalence classes by explicit enumeration) and, with modest cloud resources, all 3-color elementary CAs (approximately 635 billion classes) are within reach of complete classification.

## Original lines 61-61

For fixed k, the rule spaces at different values of n form a nested hierarchy: every n-input rule can be extended to an (n+1)-input rule by ignoring one input. There are (n+1) such embeddings, and their union contains all (n+1)-input rules that depend on at most n of their inputs. By explicit enumeration, for k=2 the n=3 space (256 ECA rules) embeds into the n=4 space via 4 embeddings, whose union contains exactly 942 of the 65,536 n=4 rules — precisely those 4-input binary functions for which at least one input is irrelevant.

## Original lines 238-272

## 4. Block CA Embedding: A Worked Example

### 4.1 Construction

A 1D binary block CA with 2-cell Margolus blocks has 4⁴ = 256 possible rules. Each maps a 2-cell input (a, b) to a 2-cell output (a′, b′). The two-step composition with staggered block boundaries produces an effective 4-input function:

cell₀″ = f\_R(f\_R(c₋₂, c₋₁), f\_L(c₀, c₁))

where f\_L and f\_R are the left and right output components of the block rule. This effective function is an element of the n=4 binary rule space.

![Figure 3: Two-step composition of a 2-cell Margolus block CA. Even-phase blocks (orange) at time t feed into odd-phase blocks (blue) at t+1. The effective dependency of the target cell at t+2 on four cells at t produces a factored 4-input function. The inset (right) shows the factored structure: inputs (a, b) and (c, d) are processed independently before combining, preventing cross-group monomials (e.g., ac, bd) and constraining which algebraic structures are accessible (Section 4.4).](figure3.png)

### 4.2 Results

By explicit computation of this embedding for all 256 block rules:

| Quantity | Value |
|---|---|
| Total block rules | 256 |
| Unique effective n=4 rules | 149 |
| Coverage of n=4 space | 0.23% (149 / 65,536) |
| Max degree 0–1 (affine) | 17 rules (11.4%) |
| Max degree 2 (quadratic) | 20 rules (13.4%) |
| Max degree 3 (cubic) | 48 rules (32.2%) |
| Max degree 4 (quartic) | 64 rules (43.0%) |

*Table 4.1.* Block CA embedding results. All values by explicit computation.

Despite the constrained factored structure, block CA effective rules span the full range of algebraic degrees from 0 to 4. The quartic monomial abcd is achieved when both component functions are nonlinear: for example, block rule 192 (where both fₗ and fᴿ compute AND) produces the effective rule f(a,b,c,d) = (a ∧ b) ∧ (c ∧ d) = abcd, a pure degree-4 monomial.

### 4.3 Overlap with ECA

The overlap between trivially-embedded ECAs and block-reachable rules in the n=4 space consists of exactly 16 rules, every one of which is affine (max degree ≤ 1). No nonlinear rule is reachable from both sources. The nonlinear subspaces are completely disjoint.

![Figure 5: The n=4 binary rule space (65,536 rules) with ECA and block CA embeddings shown as subsets. The 942 trivially-embedded ECA rules and 149 block CA effective rules overlap in exactly 16 affine rules. All nonlinear structure is completely disjoint — block CAs and ECAs access algebraically distinct subsets of the monomial lattice.](figure5.png)

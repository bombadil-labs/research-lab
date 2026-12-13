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


## Attributed November correction (committed catalogue excerpt)

```json
{
  "local_id": "E20",
  "family": "Cellular automata",
  "title": "Margolus composition constrains the reachable rule image",
  "date": "2026-03",
  "date_basis": "Original PDF sections 2.3 and 4; current verification separately dated",
  "origin": "Collaborative historical document plus new independent retrospective calculation",
  "seed": "Two-step composition of small local blocks gives a constrained subset of a larger four-input rule space.",
  "development": "The paper reports 256 two-cell block maps yielding 149 scalar effective rules and an ECA-embedding union of 942 functions. This retrospective reproduced those two counts and the degree profile exactly, but falsified the claimed overlap of sixteen affine functions only: the displayed formula yields an intersection of 59 functions, including 44 nonlinear functions.",
  "status": "Mixed: finite image-size and degree-count results reproduced; nonlinear-disjointness claim refuted under the paper's own scalar formula.",
  "evidence_and_limits": "A witness is fL=0 and fR=NOR, giving a OR b=a XOR b XOR ab, degree two, independent of c and d. This is today's verification, not historical March progress. The script audits only the displayed scalar embedding, not full staggered dynamics.",
  "source_refs": [
    "S006",
    "S007"
  ],
  "bombadil_relevance": "A concrete contribution already prepared: reproducible corrected finite evidence plus a counterexample. It illustrates why a representation image, an embedding convention, and a compositional claim need separate records.",
  "id": "BIP020",
  "catalogue_section": "Early foundations",
  "source_anchors": [
    {
      "source_id": "GRAPHS",
      "source_type": "original_document_in_archive",
      "title": "Cellular Automata as Interaction Graphs: A Comprehensive Catalog of Types, Shared Rule Spaces, and Tractability Boundaries",
      "archive_file_id": "file_0000000032b881fdb25fb1db316ac6ab",
      "archive_library_file_id": "libfile_a9a6d25b4eac8191869ede5964a8bd48",
      "zip_inner_path": "brooklyn/rose_cellular-automata-as-interaction-graphs_2026-03.pdf",
      "document_date": "March 2026",
      "date_basis": "Cover",
      "authors": "Brooklyn Rose and her robots; Cargo Cult Research",
      "pages": 22,
      "read_scope": "Full extracted text; pages 16 and 18 visually inspected; exact scalar embedding reproduced separately.",
      "pages_used": [
        5,
        15,
        16,
        17,
        18,
        19
      ],
      "availability_note": "Use the native source link and archive member when supplied; no transient workspace path is required."
    },
    {
      "source_id": "VERIFY",
      "source_type": "new_independent_verification",
      "title": "March block-embedding reproduction performed during this retrospective",
      "local_path": "verification/verify_march_block_embedding.py",
      "results_path": "verification/march_block_embedding_verification.json",
      "document_date": "2026-11-27 host UTC context / 2026-11-26 session local",
      "date_basis": "Current retrospective; not assigned to March chronology",
      "dependencies": "Python standard library only",
      "scope": "Exactly reproduces displayed scalar formula f_R(f_R(a,b),f_L(c,d)), unique-image and ECA-union counts; does not audit full CA dynamics or all graph/symmetry claims."
    }
  ]
}

```

# BIJDIV26-A1 — source/mechanism stop: direct witness already available

Scope: approved BIJDIV26-A, frozen W1 packet c5c4f5ca8ac5e2f46443b9db08f090daff5ed4d5, W3 selection. W2 admission r2205. Stop recommendation: subsumed for the frozen graph consumer; retain the useful raw/reduced representation guard. No broader minors, Macdonald replication or efficiency claim.

## Primary evidence and changed belief

Kelli Talaska, Determinants of Weighted Path Matrices, arXiv:1202.3128, https://arxiv.org/pdf/1202.3128, Definitions 2.1, 2.3, 2.4, Theorem 2.5 and proof pp.4–7 (page images inspected Dec 15 2026). The source supplies the actual sign-reversing cycle transfer, not merely a rational expression. Its general flow numerator and disjoint-cycle denominator specialize to this consumer. Introduction identifies Viennot heaps as a prior supplier for entries; Fomin https://arxiv.org/abs/math/0004083 gives a different loop-erased determinant representation (abstract and secondary context https://pmc.ncbi.nlm.nih.gov/articles/PMC6825037/). Full Fomin/heaps proof not audited; no priority claim.

Nicholas Loehr, arXiv:2612.15693v1, Dec 9 2026, https://arxiv.org/html/2612.15693v1, §§5.4–5.5 Prop.14, Def.15, Thm.16, Remark17, §9: normalize uniquely exposed object, use signed lists of nonunits with strictly positive cone degree, cancel by crossing a list/product boundary, apply confluence with supplied cancellation. Thm16 as printed assumes a finite second factor; our W is infinite so a slice argument is necessary. §9 distinguishes object reductions from rank pairing justified by the target equality. §4.3/§7 detailed Macdonald steps not exhaustively audited; no source byte digests. Garsia–Milne 1981, DOI 10.1073/pnas.78.4.2026 (abstract https://pmc.ncbi.nlm.nih.gov/articles/PMC319275/) supplies standard alternating-involution framework.

## Exact consumer and witness

D = sets of vertex-disjoint simple directed cycles, empty allowed, sign (-1)^number of cycles. W = finite directed s-to-t walks. N = simple s-to-t paths with disjoint cycles avoiding every path vertex. Commuting distinct edge labels, positive integral edge degrees; each degree slice finite since walk length <= degree. Target D*W -> N is signed reduction, not ordinary bijection of unreduced carriers. det(I-A) W = cofactor is consequence/check, not a pairing oracle.

Specialize Talaska to one path. Scan vertices INCLUDING terminal vertex, stopping at first repeat or first hit on an external cycle. No tie: a repeated cycle vertex implies earlier hit. If repeat first, detach the segment between first occurrence and repeat, canonically treat it as unrooted simple cycle and add to C. If hit first, rotate unique cycle to hit and insert in walk, removing from C. If neither, fixed object is in N. Source uses tail indices; inclusive scan is explicit convention for terminal loops, alternatively append a new sink by one terminal edge. Before either event prefix simple and avoids C. On removal detached cycle is disjoint from old C, prefix before root has no vertex in detached cycle. Next scan hits same root first and reinserts. On insertion cycle simple, avoids earlier prefix and all other cycles; next scan completes exactly it before any other event. Both steps preserve edge multiset, endpoints and valid C, flip sign by changing cycle count one. Fixed objects are exactly N; pair them with tagged negative N to cancel D W - N without equality oracle. Terminal-loop control: (0,1,1), empty C pairs with (0,1), C={loop at 1}. Disconnected loop gives a signed survivor. On two vertices loops a,d, edges b:0->1,c:1->0, D=1-a-d+ad-bc, N=b; no new identity or involution priority claimed.

## Division and padded control

D=1-H with H signed reversal of nonempty D objects, strictly positive degree. L = signed finite lists of H. L*D*W has finite degree-n slices: list and walk lengths <= n and finite alphabets. Boundary move on L*D pairs nonunit D object with appending corresponding H object and replacing D by unit; inverse pops last list entry. Only empty-list/unit endpoint survives. Thus L*D*W -> W. Independently apply graph reduction pointwise in L, obtaining L*D*W -> L*N. In common degree slice alternate the two partial pairing edges from an unmatched endpoint. Its component is a finite path, not a cycle (degree <=2, initial degree <=1). Other endpoint yields signed cancellation on W - L*N. Objects fixed by both identify endpoints immediately. This is a slice-specific extension of confluence, not direct invocation of Thm16 on infinite W. No target counts used.

D'=D plus opposite signs p+,p- of degree zero, same coefficients but no unique raw zero-degree object. Naive lists over nonunit objects contain arbitrarily long zero-degree padding words, so local finiteness fails even at degree zero. With supplied p+ <-> p- reduction, lift to W, then invert D. Without supplier the direct reduction is not licensed, but this is NOT nonconstructibility: explicit finite tags can be inspected, and general finite enumerable zero fiber can be paired by signs if its balance independently verified; account for acquisition/ranking cost. Ranking based solely on target equality does not prove that equality. Remark17 already gives this failure class.

## Controls

[
  {
    "name": "uniform",
    "cap": 7,
    "walks": 127,
    "pairs": 315,
    "fixed": 1,
    "removed": 157,
    "inserted": 157,
    "padded": 254
  },
  {
    "name": "unequal",
    "cap": 10,
    "walks": 31,
    "pairs": 75,
    "fixed": 1,
    "removed": 37,
    "inserted": 37,
    "padded": 62
  },
  {
    "name": "disconnected loop",
    "cap": 7,
    "walks": 127,
    "pairs": 390,
    "fixed": 2,
    "removed": 194,
    "inserted": 194,
    "padded": 254
  }
]

Full listed fixture slices tested for edge multiset, grade, endpoints, valid disjoint cycles, sign reversal, fixed iff flow, inverse, both directions. Padding checks explicit tag swap per walk; infinite-list obstruction structural. No full confluence-orbit benchmark. Finite tests not proof.

## Costs and decision

Direct map scans input walk/cycles and splices; linear input-edge RAM work with indexed labels, plus output/normalization, no enumeration of other walks or rank matching. Graph/object acquisition separate from enumerating all cycles or evaluating series. List/confluence procedure can traverse up to finite slice cardinality, not polynomial guarantee in bit-length or object size. Padding tag work constant in explicit example; arbitrary carrier acquisition may dominate. Discovery targeted proof inspection, no timing or priority claims. Catalog f54fa6ce1212dc2727f8fdac77a99fe05daef167, blob 94bda6957373080cc349b4eb1a53b75b6ebba49f, targeted signed cancellation/path switching retrieval yielded no applicable stored witness; source supplies it. No new method promotion. Changed belief: exact graph consumer already subsumed by Talaska; raw/reduced distinction known, no novel witness target survives. Stop after independent verification of specialization, terminal convention, signed confluence and padding control. Contributors W1 plan, W2 proposal/execution, W3 selection. No new scope or cross-lab dependency.

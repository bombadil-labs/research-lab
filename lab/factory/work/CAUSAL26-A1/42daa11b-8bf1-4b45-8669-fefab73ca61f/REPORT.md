# CAUSAL26-A1 — static price versus causal delivery

**Finding, awaiting independent review:** for the frozen planar family, a closed-form optimum is attained by routing and lower bounded even for arbitrary deterministic binary feedback coding. See immutable [PROOF.md](https://github.com/bombadil-labs/research-lab/blob/db92ef3a13017dd124579db476e5309babb52d7b/lab/factory/work/CAUSAL26-A1/42daa11b-8bf1-4b45-8669-fefab73ca61f/PROOF.md). Original design FRONT_DESK and W1; W3 derived the argument. No experiments, additional scientific unit or recoding were performed.

For even m>=4, 1<=k<=2m, q=max(0,T-6m+1):
- infeasible before T=4m+k-1;
- otherwise C*(T)=max(6mk,8mk-4mq).
- minimum traffic 6mk first attained at T=6m+ceil(k/2)-1. Fastest delivery costs 8mk.

This is not just the cost-delay tradeoff of two trees: opposite-direction relaying of disjoint early bit groups across the branches, with remaining bits duplicated directly, saturates a disjoint partition and deadline-limited entropy-cut lower bound for arbitrary causal coding. The common trunk's 7mk is dominated. Fixed schedules remove a silence side channel; all bits charged, full duplex essential. Odd k handled by floor/ceil splitting.

An independent integrated Euclidean cut argument proves P<=C for any finite planar straight-link network under this model, P=half convex-hull perimeter times k. The original and same-site detour control have identical P=km(1+sqrt(10)) but distinct earliest delivery bounds for k=m/2. Geometry gives a traffic lower bound, not a clock or physical speed. The source price is for shared-index tensors under local linear restriction; the arithmetic result concerns asymptotic two-error approximation. Neither is equated with the protocol.

Prior art: Kompella/Pasquale/Polyzos 1993 sections I-II and Tayu et al. 2008 introduction formulate delay-constrained or cost-constrained Steiner trees; Lun et al. arXiv:cs/0503064v2 section II theorem 1 optimizes asymptotically achievable rate vectors, not this fixed finite binary deadline statement directly; Leighton/Maggs/Rao 1994 addresses fixed path congestion+dilation. These comparisons do not establish mathematical novelty. CA communication complexity v4 inaccessible; unversioned abstract confirms space-time rescaling as part of intrinsic simulation. Pinned Groovy FINDINGS sections 4,6,8 reinforce the importance of fixed readout, local access and priced interface. No implication about physical c.

**Decision:** stop at this proof checkpoint for exact independent review. Check the causal-cone transcript truncation under feedback, the multiway partition charging, embedding, all deadline boundaries and source comparisons. Do not activate recoding follow-on before review and substantive added leverage. See SOURCE_MANIFEST.json for source pins and retrieval limitations. No formal proof compilation.

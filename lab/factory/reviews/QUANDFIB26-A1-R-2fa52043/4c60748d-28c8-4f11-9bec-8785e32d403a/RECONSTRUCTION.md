# When the frozen observer determines commutativity

V3 · QUANDFIB26-A1-R-2fa52043 · stage 1  
Original run 4c60748d-28c8-4f11-9bec-8785e32d403a · attempt V3-QUANDFIB-A1-claim-4c60748d · generation 1  
Exact target 2fa52043143ef52472ff9755d91aeb6a7ef485a0. Frozen input bdf9eda3d0ff4f93914ef00af6b3c5f5ecde4c58, `lab/factory/decisions/plan:nonunit-quandle-multiplication-visibility:W3-select-QUANDFIB26-A-r2169-20261215/b7692a42-83e8-4e12-a7f0-68494b9ef2ab/PACKET-QUANDFIB26-A1.md`. Accepted claim at Research revision 2177.

## Scope and exposure

This checkpoint reconstructs the commutativity test from the labeled packet before comparing W2's proof or implementation. The canonical headline verdict, the packet's suggested reductions, target contributor metadata and the METHODS retrieval rationale were visible. W2 proposed and executed, W3 selected, W1 planned. The target RESULT credits all three. The standing reviewer retains prior history. No external source text was used for the argument below. Attribution to Itabashi, priority and a list of every abstract group type remain open for source comparison.

## A decision for every fiber in the packet

Work on Z/n with n = 2^k, k ≥ 3, z = 2^s, 1 ≤ s < k, m an odd residue different from 1. Choose the representative 1 < m < n. The readout at a = 1 gives z(ℓ(1)−1) = m−1 modulo n. An odd multiplier forces 2^(s+1) to divide m−1. Conversely, under this divisibility condition set c = (m−1)/z and ℓ₀(a) = 1+ca modulo n. These are units, and 1+c(a+(1+ca)b) = (1+ca)(1+cb). This realizes a commutative group with the required readout. For all constructions here, associativity follows from the multiplier identity, 0 is a two-sided identity, and each left translation is bijective, giving inverses. In particular, s=k−1 has no allowed nontrivial m.

On a nonempty fiber every multiplier satisfies ℓ(a) ≡ 1+ca modulo 2^(k−s), and k−s ≥ 2. There are two cases.

* If c ≡ 0 modulo 4, every realization has u = ℓ(1) ≡ 1 modulo 4. The affine element (1,u) has 2^j-th power with translation 1+u+⋯+u^(2^j−1). This sum is the product of 1+u^(2^i) for 0 ≤ i < j, all exactly divisible by 2 once. Its translation is therefore nonzero modulo n at j=k−1. The native group has order 2^k, so the element with label 1 has order 2^k. Every realization is cyclic.
* If c ≡ 2 modulo 4, write H=n/2 and f(a)=floor(a/2) modulo 2, the second binary digit. Define ℓ₁(a)=1+ca+Hf(a) modulo n. The observer kills Hf(a) because z is even. The multiplier stays odd and ℓ₁(0)=1. For x=a+ℓ₁(a)b, reduction modulo 4 gives x ≡ a+b+2ab. Writing a=2A+i and b=2B+j with binary i,j, the carry from i+j and the added 2ij cancel in the second digit. Hence f(x)=f(a)+f(b) modulo 2. Since c is even, cH=0 modulo n. Expanding both sides now gives ℓ₁(x)= (1+ca)(1+cb)+H(f(a)+f(b)) = ℓ₁(a)ℓ₁(b) modulo n. The native products of labels 2 and 1 differ by H on reversal, since 2+ℓ₁(2)−1−2ℓ₁(1)=H modulo n. This realization is nonabelian on exactly the same labels, z and m as ℓ₀.

Thus the observer admits both commutativity classes exactly when v₂(m−1)=s+1. Larger valuations force cyclicity; smaller valuations give an empty fiber. The proof uses the frozen observer orientation. A list of possible types in the mixed case needs further evidence.

## Independent finite falsifier

I enumerated regular subgroups of the affine group at n=8 and 16. Starting from the identity, the script adjoins each possible affine map with an unused translation and closes under right multiplication by the generators. In a finite group that closure contains the inverses. A collision between multipliers with the same translation persists in every supergroup. Pruning those branches is exhaustive for regular subgroups; every subgroup of a regular subgroup still has injective translation projection. Classify each final group by the full commutativity test and the existence of an element of order n. Counts are labeled subgroups, not abstract isomorphism counts.

| n | (s,m) | cyclic | other abelian | nonabelian |
|---|---|---:|---:|---:|
| 8 | (1,5) | 0 | 2 | 2 |
| 16 | (1,5) | 0 | 2 | 2 |
| 16 | (1,9) | 2 | 0 | 0 |
| 16 | (1,13) | 0 | 2 | 2 |
| 16 | (2,9) | 0 | 4 | 8 |

The enumeration found 6 regular subgroups at 8 and 16 at 16 before observer filtering. All other allowed (s,m) at these sizes gave empty fibers. A separate direct check of the twisted multipliers over every c ≡ 2 modulo 4 and every allowed s with m ≠ 1 tested 128, 2,048 and 24,576 ordered cocycle pairs at sizes 8, 16 and 32, respectively. Repeated parameterizations in these pair counts are intentional.

The cyclic-only (16,1,9) case is contrary evidence to any suggestion that nonunit z alone hides commutativity. The mixed cases rule out a uniformly commutative reading. Comparing W2's exact proof, type conditions, source convention and limitations remains the next review step. No terminal verdict is issued here.

### Replay with Python 3

```python
from collections import Counter, defaultdict
import json

def check(n):
    units = range(1,n,2)
    # Each vertex is an entire subgroup, generated by extending a subgroup
    # with one affine element. A duplicate translation precludes regularity
    # in every supergroup and can be pruned immediately.
    identity = frozenset({(0,1)})
    todo = [(identity, ())]
    seen = {identity}
    regular = []
    while todo:
        h, generators = todo.pop()
        translations = dict(h)
        if len(h) == n:
            regular.append(translations)
            continue
        for a in range(n):
            if a in translations:
                continue
            for u in units:
                gens = generators + ((a,u),)
                labels = dict(h)
                stack = list(h)
                bad = False
                while stack and not bad:
                    b,v = stack.pop()
                    for d,w in gens:
                        e = (b+v*d) % n
                        f = v*w % n
                        if e in labels:
                            if labels[e] != f:
                                bad = True
                                break
                        else:
                            labels[e] = f
                            stack.append((e,f))
                if bad:
                    continue
                found = frozenset(labels.items())
                if found not in seen:
                    seen.add(found)
                    todo.append((found,gens))
    rows = defaultdict(Counter)
    for ell in regular:
        assert all(ell[(a+ell[a]*b) % n] == ell[a]*ell[b] % n for a in ell for b in ell)
        abelian = all((a+ell[a]*b-b-ell[b]*a) % n == 0 for a in ell for b in ell)
        def order(a):
            x = a
            for i in range(1,n+1):
                if x == 0:
                    return i
                x = (a+ell[a]*x) % n
            raise AssertionError
        kind = 'cyclic' if max(map(order,ell)) == n else 'abelian_noncyclic' if abelian else 'nonabelian'
        for s in range(1,n.bit_length()-1):
            z = 2**s
            for m in range(3,n,2):
                if all(((ell[a]-1)*z-(m-1)*a) % n == 0 for a in ell):
                    rows[f'{s},{m}'][kind] += 1
    return {'regular_subgroups':len(regular),'nonempty_fibers':dict(sorted(rows.items()))}
print(json.dumps({n:check(n) for n in (8,16)},indent=2,sort_keys=True))
```

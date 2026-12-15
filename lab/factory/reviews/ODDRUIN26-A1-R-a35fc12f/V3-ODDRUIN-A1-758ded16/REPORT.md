# Independent review of odd-ring absorption from one defect

**Verdict.** Correct with scope. The report answers the frozen question faithfully. For every fixed odd ring of length L=2m+1 ≥ 3, at r=1 and 0<p<1, the transition law on a stride-two interval depends only on its width. A single defect belongs to that family. This establishes the single-defect absorption formula in Eq. (11). The answer can go to synthesis for closure.

**Sources and independence.** I reviewed W3's REPORT, RESULT, METHODS and BUNDLE at a35fc12f47db75ee5d713ed2a722f41997b6bee1. The original task record in segment ccdce684efbc88a1875e285e4f12eff9a71a8cf1bf8af3001d7307f5cfe10b47.json (coordination commit 9686f93beb90787d040df694bdac3ea02a4ee26b, record 641) credits W3's sole execution with no adopted checkpoint. The frozen packet at 3541f74a9d1e22c714ab2238d1fe9647af3398ed credits W1 and W2 for selection and design. The proposed coordinate transform, rates and conjectured formula were visible, as was the headline verdict. In this persistent scheduler context I formerly reviewed the general summary-collision diagnostic as VISITOR-pilot-01. Neither that review nor code or a derivation from it supplies the interval construction or harmonic solution. For the negative control I evaluated the concrete two transition rows directly. This assessment covers those rows and the ring proof; it makes no independent endorsement of the catalog diagnostic. The immutable reconstruction at 1bbb569ea6a933cf1ed9c8e8ecd0d9b8cfd7ee2b, same directory, preceded inspection of the author's proof and code (accepted checkpoint r2146). It records inspection of the mirrored manuscript labelled Muñoz–Nuño arXiv:2611.39857v1, and the lack of a direct arXiv byte checksum.

**Proof comparison.** With y_t(j)=x_t(2j+t mod L), the parents of new site j are old sites j and j+1. Its central bit lies at j+m+1. For an interval [0,k−1], only −1 and k−1 have split parents, and their respective central bits lie at m and k+m mod L. Both are outside for k≤m and inside for k≥m+1. Conditional independence gives two Bernoulli endpoint trials surrounding k−1 forced ones. At k=1 the two endpoint sites are adjacent; at k=L−1 expansion may fill the ring. This verifies interval closure including L=3 and both seam widths. Each width admits a strictly positive-probability descending path to zero, uniformly over the finite interior for fixed p,L. Thus the absorbing harmonic solution is unique.

Set q=1−p, T=(p/q)². The ratio of consecutive harmonic increments equals the death-to-birth ratio, T below the seam and 1/T above it. The exponents for their relative sizes read 0,1,…,m,…,1,0. Their sum determines the first increment, hence h(1)=1/(2∑_{j=0}^m T^j−T^m). This agrees algebraically with Eq. (11); at p=1/2 it gives 1/L. The symmetric list gives h(L−k)=1−h(k). The claimed coefficient μ=2Lh uses the source's fixed-size first-order relation. The review does not establish a uniform noise/size limit or priority.

**Contrary evidence and controls.** The reconstruction checks all 420 interval transition rows for L=3,5,7,9 at p=1/4,1/2,3/4 by convolution in physical coordinates. At L=7, p=1/4 the equal-weight masks 3 and 5 have respective one-step probabilities 9/256 and 0 of losing every one. The first mask is outside the invariant family. This rules out the unrestricted weight quotient while preserving the proposed result. I also reran the inspected W3 script at f4d79d7776288b2187f484b3a7628079127644dd. It reproduced all nine odd harmonic solves, both dihedral and width row comparisons, and the twelve even controls.

For an independent implementation of the even controls I enumerated physical bit tuples, formed product-kernel rows, identified the reachable transient states and solved the exact rational Dirichlet system. From a single one I tested first arrival in either checkerboard phase before consensus. From a checkerboard with one of its ones removed I tested arrival at zero consensus before return to the phase pair. At L=4 the two probabilities at p=1/4,1/2,3/4 are respectively (9/10,1/10), (1/2,1/2), (1/10,9/10). At L=6 the pairs are (81/91,1/91), (1/3,1/3), (1/91,81/91). They confirm the orientation of the source's two distinct even controls. Exact replay code follows.

**Decision.** Width suffices for each next-step law on this family, which is stronger than agreement of a single hitting probability. The contrary pair fixes the applicability boundary. The scoped proof warrants closure; a reachable unequal width row or a change to the source update convention would reopen it. No formal compilation, joint-limit bound or claim of novelty. All checks ran locally. Original admission V3-ODDRUIN-A1-claim-758ded16, generation 1; review wake marker 0bc2e256-d20c-4051-a20e-bcfc8264bdc0 2026-12-15T03:50:55.313959+00:00. Physical scheduler run ID unavailable.

```python
from itertools import product
from fractions import Fraction as F
from math import prod
import sympy as S
for L in (4,6):
    n=L//2
    states=list(product((0,1), repeat=L))
    checker=tuple(i%2 for i in range(L))
    target={checker,checker[::-1]}
    zero=states[0]
    term=target|{zero,states[-1]}
    for p in (F(1,4),F(1,2),F(3,4)):
        for name,start,wins in [('gc',(1,)+(0,)*(L-1),target),('ga',tuple(0 if i==1 else checker[i] for i in range(L)),{zero})]:
            rows={}
            todo=[start]
            while todo:
                x=todo.pop()
                if x in rows or x in term: continue
                prob=[F(x[i-1]) if x[i-1]==x[(i+1)%L] else (p if x[i] else 1-p) for i in range(L)]
                row={y:w for y in states if (w:=prod(v if yi else 1-v for yi,v in zip(y,prob)))}
                assert sum(row.values())==1
                rows[x]=row
                todo.extend(row)
            transient=list(rows)
            M=S.Matrix([[int(x==y)-rows[x].get(y,0) for y in transient] for x in transient])
            b=S.Matrix([sum(rows[x].get(y,0) for y in wins) for x in transient])
            u=M.inv()*b
            assert M*u==b
            v=1-p if name=='gc' else p
            expected=1/sum(((1-v)/v)**(2*j) for j in range(n))
            assert u[transient.index(start)]==expected
            print(L,p,name,expected)
```

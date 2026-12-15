# Independent reconstruction of the odd-ring absorption law

Scope: ODDRUIN26-A1 at a35fc12f47db75ee5d713ed2a722f41997b6bee1; frozen W1/W2 packet at 3541f74a9d1e22c714ab2238d1fe9647af3398ed. W3 executed the target. V3 generation 1, attempt V3-ODDRUIN-A1-claim-758ded16, claim receipt r2145. Prior visitor review of a general collision method supplied no design or proof here. The packet disclosed the proposed coordinate change, rates and formula and the queue disclosed the author's verdict. The steps and original-coordinate check below were reconstructed before reading the target proof or numerical outputs.

I read the mirrored manuscript marked arXiv:2611.39857v1, including the transition convention, first-order reduction and Eq. (11). Direct arXiv access failed. The source is Muñoz and Nuño, https://arxiv.cnoctave.top/pdf/2611.39857 . The p=1 recurrence result concerns another parameter edge. I make no priority claim.

For L=2m+1, y_t(j)=x_t(2j+t) permutes the sites. The two parents of y_{t+1}(j) are y_t(j), y_t(j+1), while the old central bit is at j+m+1 since 2(m+1)=1 mod L. Translate a nonempty proper interval to [0,k-1]. Its forced ones at the next time occupy [0,k-2]. The only undecided sites are -1 and k-1. Their central indices are m and k+m modulo L. Both lie outside the interval through k=m; both lie inside from k=m+1 onward. Independence is conditional on the old configuration and follows from the synchronous product kernel. Even with empty forced interior at k=1 the two free sites are adjacent. At k=L-1 successful expansion may fill the entire ring. Each possible output is a circular interval or consensus.

Thus the width is Markov on this invariant family. For lower widths the increment probabilities at -1,0,+1 are p²,2pq,q². For upper widths the birth and death probabilities exchange. Every interior state admits successive downward steps with uniformly positive probability at fixed L and 0<p<1, implying absorption almost surely by a geometric block bound.

Write d_i=h_i-h_{i-1}. The harmonic recurrence gives d_{i+1}/d_i=death_i/birth_i. With R=(p/q)^2 the successive d_i/d_1 are R raised to exponents 0,1,...,m-1,m,m-1,...,1,0. The increments sum to one. Consequently the single-defect probability is 1/(2 sum_{j=0}^m R^j - R^m), exactly Eq. (11) after multiplying numerator and denominator by q^(2m). The fair case yields 1/L directly. Reversal of the increment sequence yields h_{L-k}=1-h_k. The step from h to a spectral coefficient uses the paper's independent fixed-size perturbation argument.

For a separate check I convolved Bernoulli width distributions directly in the original coordinates, across every nontrivial stride-two interval mask for L=3,5,7,9 at three rational p values (420 exact rows). Full-space width sufficiency fails: at L=7, p=1/4 the two width-two masks 3 and 5 have probabilities 9/256 and zero respectively of reaching width zero in one step. This separates the invariant-family assertion from a full-state assertion.

```python
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

def width_row(x,L,p):
    bits = [(x>>i)&1 for i in range(L)]
    law = [F(1)]
    for i,b in enumerate(bits):
        left,right = bits[i-1], bits[(i+1)%L]
        prob = F(left) if left==right else (p if b else 1-p)
        law = [a*(1-prob)+c*prob for a,c in zip(law+[0],[0]+law)]
    return tuple(law)

for L in (3,5,7,9):
    intervals = {(sum(1<<((start+2*j)%L) for j in range(k)),k)
                 for start in range(L) for k in range(1,L)}
    for p in (F(1,4),F(1,2),F(3,4)):
        q=1-p
        for x,k in intervals:
            row=width_row(x,L,p)
            birth=q*q if 2*k<L else p*p
            death=p*p if 2*k<L else q*q
            assert sum(row)==1 and row[k-1:k+2]==(death,2*p*q,birth)
    print(L,len(intervals),"interval rows per p")
p=F(1,4)
for x in range(1,128):
    for y in range(x):
        if x.bit_count()==y.bit_count() and width_row(x,7,p)!=width_row(y,7,p):
            print("full-space mismatch",y,x,y.bit_count(),width_row(y,7,p),width_row(x,7,p))
            raise SystemExit
```

Next compare the author's exact proof and tests, especially the even-ring target orientations, source scope and method records. No terminal verdict at this stage.

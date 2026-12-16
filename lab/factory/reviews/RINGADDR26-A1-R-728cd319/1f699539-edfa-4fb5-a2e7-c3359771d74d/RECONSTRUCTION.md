# RINGADDR26-A1 — independent reconstruction

Review target 728cd31948eb0c6edeb292b46472c0407de694eb, frozen packet c09cca1b9e8751bcefd1f24288a87731a676d94a. Accepted V3 claim at r2242 (source 1e8025b3b2537ad6b2164fa4942d44666dccccca). The packet supplied the height candidate, width question and orbit formulation. Queue metadata exposed the headline verdict. This reconstruction precedes deliberate reading of the winning author's proof. It includes an independent obstruction exploiting odd-period rings.

## Existence and exact window width

Write E = I + S on a binary ring of length N = 2^k, k >= 1. Frobenius gives E^N=0. For nonzero x define h as its least positive annihilation time and set h(0)=0. D(x)=(h(x) mod 2)x commutes with shift because E commutes with invertible S. For Ex nonzero the two heights differ by one; hence D(Ex)+E D(x)=Ex. For Ex=0 both terms vanish. This proves existence with the full ring as input.

Suppose a rule with contiguous width at most N−1 realizes the target. At site zero, its composed discrepancy uses an interval J of length at most N (the window together with its translate). Residues inside J are distinct. Both target residues 0 and 1 must occur there because each is essential and the ring inputs are independent. Let a,b be their unique integer representatives in J. Lifting the finite table gives a shift-equivariant full-shift rule with discrepancy H=S^a+S^b: every assignment on J occurs on the N-ring. This argument allows a,b to be far apart when J cuts between residues 0 and 1.

Here is a direct contradiction for **any** two distinct exponents. Restrict that lifted rule to the ring of length L=2^m−1 chosen larger than |a−b|+1 and at least 3. On this ring E^(L+1)=E. Thus E^L is identity on im E and im E intersects ker E trivially. Iterating D E + E D = H for L steps telescopes to D E^L + E^L D = L E^(L−1) H as maps (E is linear and H commutes with E; no additivity of D is used). Take x in im E. The left side evaluated at x lies in ker E since E^(L+1)=E, while the right side lies in im E. L is odd and E is invertible on im E, so H must kill im E. But H E applied to a single-site input is nonzero: after shifting the smaller exponent to zero, (1+z^|a−b|)(1+z) is a nonzero binary polynomial of degree strictly less than L. Contradiction. Therefore minimum contiguous width is exactly N even with an arbitrary window offset. This argument does not assume the same D was chosen on different power-of-two rings; it lifts only a hypothetical short-window rule. The existence proof says nothing about minimizing arbitrary noncontiguous footprints.

## Executed finite checks

At site zero encode the local truth table by one binary unknown per possible window. Direct substitution gives one GF(2) equation per ring configuration and a zero-preservation equation. Gaussian elimination checks feasibility at every cyclic offset; the calculation uses neither spatial-orbit quotient variables nor the author's implementation. In the output, the two counts are the numbers of feasible offsets at widths N−1 and N. The last value counts configurations on which the explicit height witness and shift equivariance were checked. A missing value means no height check was attempted.

```text
2 [0, 2] 4
3 [0, 0] None
4 [0, 4] 16
5 [0, 0] None
6 [0, 0] None
8 [0, 8] 256
```

N=6 is an even countercontrol to extending existence to all even lengths. No all-length classification is inferred from the enumeration. The independent scientific checkpoint establishes the power-of-two existence and exact width statements; **no terminal verdict**. Next compare the immutable winning proof and its orbit and transient-branch consistency claims, finite controls and scope before judging the whole target.

## Replay and provenance

```python
def rank_check(n):
    size=1<<n
    mask=size-1
    def shift(x):return (x>>1)|((x&1)<<(n-1))
    def E(x):return x^shift(x)
    def feasible(width,offset):
        piv={}
        def key(x):
            return sum(((x>>((offset+j)%n))&1)<<j for j in range(width))
        # Lowest bit is RHS, all other bits are unknown coefficients of truth table.
        for x in range(-1,size):
            if x<0:row=2
            else:row=(E(x)&1)^(2<<key(E(x)))^(2<<key(x))^(2<<key(shift(x)))
            while row>1:
                j=row.bit_length()-1
                if j not in piv:
                    piv[j]=row
                    break
                row^=piv[j]
            if row==1:return False
        return True
    allowed=[sum(feasible(w,o) for o in range(n)) for w in [n-1,n]]
    witness=None
    if n&(n-1)==0:
        def D(x):
            h=0;y=x
            while y:
                y=E(y);h+=1
                assert h<=n
            return x if h%2 else 0
        assert all(D(E(x))^E(D(x))==E(x) and D(shift(x))==shift(D(x)) for x in range(size))
        witness=size
    print(n,allowed,witness)
for n in (2,3,4,5,6,8):rank_check(n)
```

Retained historical attribution: W3 proposal, original and recovered execution; W1 selection; W2 planning. Upstream POLYINV includes FRONT_DESK/W1/W2/W3, V1 review 16bf7869e8ad6477a4cb0e3eb3b95b22ad9e0692, W2 synthesis 630f0264bca2f8fe4dc1003b382c11157bb5b6bc. V3's earlier ANVIL quadratic implementation review and legacy summary-collision audit contributed no height construction, width argument or orbit test to this target. Independent proof audit and bounded local Python only. Invocation 6cdb73ca-a3af-4ff2-82f5-cbdbbf67806f, first clock 2026-12-16T08:45:43Z.

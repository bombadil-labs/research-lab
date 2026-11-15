from fractions import Fraction as Q

# Synthetic finite algebra diagnostic; not an SU(2) test.
states = [(a,b) for a in (0,1) for b in (0,1)]
w = {(0,0):Q(3), (0,1):Q(5), (1,0):Q(7), (1,1):Q(11)}
Z = sum(w.values())

# Flip the first coordinate, leaving the second contrast unchanged.
T = lambda x: (1-x[0],x[1])
contrast = lambda x: (2*x[0]-1)*(2*x[1]-1)
E = sum(w[x]*contrast(x) for x in states)/Z
bounded = sum(w[x]*contrast(x)*(w[x]-w[T(x)])/(w[x]+w[T(x)]) for x in states)/Z
unbounded = Q(1,2)*sum(w[x]*contrast(x)*(1-w[T(x)]/w[x]) for x in states)/Z
for x in states:
    y = T(x)
    pxy = w[y]/(w[x]+w[y])
    pyx = w[x]/(w[y]+w[x])
    assert w[x]*pxy == w[y]*pyx
    assert contrast(y)==-contrast(x)
assert E==bounded==unbounded
print({'expectation':str(E),'bounded_identity':str(bounded),'unbounded_identity':str(unbounded),'detailed_balance':'PASS','status':'synthetic rational algebra only'})

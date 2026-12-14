# Frozen controls (before finite specialization execution)
Admitted ORIENT26-A2, W1, attempt W1-claim-ORIENT26-A2-c35dc4ce, r2042. Packet 41add4f5efd83849e695fc972294a40b2c83634a.
Symbolic computation over F5(b) with a=0, alpha=0, gamma=1 and beta=b gives H=(y^3+1)^2-b^2 y. The interpolation differentiation matrix minus multiplication by H''/(2H') composed with multiplication by y has characteristic polynomial z^6+4z^2+4/b^6; shifted resultant 4/b^30. Thus b=1 is justified without a finite search. This is a symbolic computation, not a compiled proof; preserve its script and exact output.
Freeze only the following finite inputs in F5, a=0:
- candidate positive: f=t^6+t+1, H=y^6+2y^3-y+1;
- reflection: f=t^6-t+1, same H;
- negative: f=t^6+1, H=(y^3+1)^2, so repeated roots.
Compute coefficient norm, separability, guard, source chart traces and orientation on positive/reflection (same H), inverse Sylvester and branch data, forward revalidation, symmetric pair-sum determinant orientation ratio and direct discriminant baseline. No other finite input or field sweep. Non-split orientation only if naturally present. Charge parameter and branch selections; no hidden original coefficients in decoder.

# HP26-P1 source discrepancy, stage 1 (not a complete result)
W2; accepted claim revision 236, attempt W2-claim-HP26-P1-20261126T0330Z-v1. Source arXiv:2511.22755v1, pp. 4, 7, 11–18, 20–21 and §8, inspected text and rendered pages. No PDF byte hash was obtained. No zero ordinates accessed.
At L=2 log(3), the defining archimedean integral (3.15)/(4.4) and the literal Proposition 4.3 using (4.14) disagree on the (0,0) entry. (4.11) requires c=integral (1-exp(-x/2))*rho(x) dx, but the displayed c-integrand below (4.11) is missing exp(x/2). The displayed c+w on p.15 actually agrees with the required c plus w. In (4.14) the integrand already includes the exp(-x/2) subtraction, so adding c+w again counts c twice. Derive the corrected diagonal from (4.4): gamma=integral (cos-1)*rho + c_required+w. This is an explicit reconciliation candidate, not a claim the printed formulas agree. The discrepancy is a scalar shift in the diagonal if this is the only mismatch; quotient W-epsilon I cancels a common diagonal shift, but do not assume this resolves the entire source without checking remaining signed entries. 
Executed entry_check.py, mpmath 1.3.0, 80/160 dps, measured 1.230602062 s. Values below are rounded transcriptions of actual output; quadrature not interval certified.
| quantity | both precisions (first 35 digits) |
|---|---|
| c_required | 0.57521938465791099409740377661613165 |
| c_print_integrand and c_print_closed | 0.35207583334370123833110868630629715 |
| w | 1.44254818027830694890905429702098989 |
| c+w displayed p.15 | 2.01776756493621794300645807363712154 |
| beta(0) via (4.6) | 0.68125933705328845346440304153687785 |
| (3.15)/(4.4) direct zero mode | 2.67301645576585897908411006420048739 |
| literal (4.14)/Prop.4.3 zero mode | 3.82345522508168096727891761743275070 |
| difference | 1.15043876931582198819480755323226331 |
| corrected-minus-defining | 8.43375835458e-81 (80 dps), 0.0 (160 dps) |
Pending: full signed-entry verification, precision estimates, metric gates, matrix storage, candidate freeze and separate target lookup only if gates pass. If reconciliation fails, stop with precise blocker. No P2 or L2 authorization asserted.

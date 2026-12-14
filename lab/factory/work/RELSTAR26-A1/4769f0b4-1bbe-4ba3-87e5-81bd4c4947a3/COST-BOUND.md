# Cost lower bound for the anchored overlap family

Let F be the fan obtained by the successive r_i=e1+i e3 stars along <e1,e3>, i=1,...,n, and G by the corresponding s_j=e2+j e3 stars along <e2,e3>, j=1,...,m. Each F contains the two-cones <r_i,e2>, and G contains <e1,s_j>. Their intersection is the ray through (j,i,ij), with primitive generator (j/g,i/g,ij/g), g=gcd(i,j). Indeed their spans satisfy z=i x and z=j y, and the intersection has positive x,y,z. The nm rays are distinct, since i=z/x and j=z/y recover the indices. Each must occur in any common fan refinement: each original cone is a union of refined cones; intersecting those unions yields a union of common faces, and their intersection is one dimensional. All other side-chain rays must likewise remain. These interior rays differ from all original side rays.

Each ordinary smooth edge star introduces exactly one ray and deletes no old ray. Hence any ordinary-edge-star common refinement requires at least m+nm new rays from F, and n+nm from G, whether or not P is fixed. The same lower bound holds for ordinary stars at higher-dimensional smooth cones, since each adds only one ray. For n=m=1 the two sequences of length 2 attain this bound; the larger frozen controls exceed it. This does not prove those sequences suboptimal: smoothness can require extra rays beyond the necessary intersection rays. Nor does it identify a shortest path or a smooth overlay for larger chains.

| (n,m) | necessary moves F/G | observed moves F/G |
|---|---|---|
| (1,1) | 2/2 | 2/2 |
| (2,1) | 3/4 | 4/5 |
| (1,2) | 4/3 | 5/4 |
| (2,2) | 6/6 | 9/9 |

This is a written deduction on the exact anchored family, not a claim of literature novelty. It provides a concrete overlay-based cost baseline to compare future local adaptation policies against. Source/result: REPORT.md and CONTROL-RESULTS.json of this run.

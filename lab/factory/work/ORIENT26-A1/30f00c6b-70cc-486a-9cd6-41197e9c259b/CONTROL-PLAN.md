# Pre-execution controls and source pin
Admitted ORIENT26-A1 r2031. Source arXiv:2612.15264v1 §§2 Lemma 2, Prop 3–4, Remark 5, eqs 2.1–2.7; exact frozen packet 2a68067847b305e7239fc08180929820afa092f8.
Before computation choose four fixed controls:
* F11 split roots 0,1,2,3,4,5.
* F8=F2[a]/(a^3+a+1) split six field elements encoded 0..5.
* F11 nonsplit polynomial with roots u+j and -u+j for j=0,1,2 in F121, u^2=2. Frobenius is three transpositions, orientation cover nonsplit.
* F8 nonsplit roots beta+j and beta^8+j for j=0,a,a^2, in F64=F2[beta]/(beta^6+beta+1), a=beta^9 (if chosen a has order 7 but minimal polynomial differs from the split model, use its own explicit basis); check six distinct, Frobenius permutation three transpositions. Orientation cover nonsplit.
* Symbolically motivated exceptional family in characteristic 5: f=x^6+1 and all translations/scalings, using f''=0; test spectral obstruction symbolically, no broad search.
* Repeated-root negative sanity check only.
For each finite control compute g, b, shifted Sylvester rank, cyclicity, orientation branch relation, and inverse characteristic polynomial when admitted. Record failures separately; do not pretend splitting cost is free. For nonsplit controls compute in a specified splitting field for testing, check base descent and parity; a separate root-free construction will be assessed by written argument. No benchmark or field/degree sweep.

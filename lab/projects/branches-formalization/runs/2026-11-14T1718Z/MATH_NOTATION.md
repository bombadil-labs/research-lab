# Legible mathematical equations for CHECKPOINT.md

This is a **rendering-only companion**. The first archival CHECKPOINT preserves the original research statement but some inline LaTeX delimiters were stripped by the file-writing string encoding. No mathematical statement has been changed.

For every source-admissible \(P\), every \(C\) with \(0<C.\mathrm{predictor\_cut}\le1\), and \(Y:P.\mathrm{Connector}(\mathrm{SUtwo})\),

\[
P.\mathrm{usesBest}(C,Y)\Longrightarrow
\exists!u\in SU(2)\ \forall v\in SU(2):
P.\mathrm{bondCost}(Y,u)\le P.\mathrm{bondCost}(Y,v).
\]

Writing \(q_x\in S^3\subset\mathbb H\) for the quaternion of \(Y(x)\), define

\[
A=\sum_x P.\mathrm{weight}(x)q_x.
\]

For \(u\in S^3\),

\[
P.\mathrm{bondCost}(Y,u)=1-\langle A,u\rangle_{\mathbb R^4},\qquad
\min_{u\in S^3}P.\mathrm{bondCost}(Y,u)=1-\|A\|.
\]

If \(A\ne 0\), the unique minimizer is \(u=A/\|A\|\).
If \(A=0\), every \(u\in SU(2)\) minimizes, with cost exactly \(1\). Strict \(\mathrm{usesBest}\) excludes this case exactly when the cutoff is at most \(1\).

A sharpness witness for any cutoff \(>1\) is \(L=3,J=4\) and

\[
\omega=e^{2\pi i/3},\qquad
Y(x)=\mathrm{diag}(\omega^{x_0},\omega^{-x_0})\in SU(2).
\]

With source convolution weights and uniform \(P.\mathrm{Small}=\{-1,0,1\}^4\),

\[
\sum_x P.\mathrm{weight}(x)\omega^{x_0}
  =\left(\frac{\omega^{-1}+1+\omega}{3}\right)^4=0,
\]

so the matrix/quaternion mean vanishes. In particular the distinct optimizers \(u=I\) and \(u=-I\) both have cost \(1\), and \(P.\mathrm{usesBest}\) is active for every \(C.\mathrm{predictor\_cut}>1\).

**Evidence is a source-aligned written derivation plus the exact finite diagnostic, not a new Lean theorem.**

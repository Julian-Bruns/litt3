# Mixed elliptic towers force a large Bolza different

Work over \(\overline{\mathbf F}_5\), and put \(Y=O_3:y^2=t^6+t^3+1\). Let \(E:y_E^2=x_E^3+4x_E^2+x_E+1\) and choose \(c\) with \(c^2=2\). The following two maps from \(Y\) to \(E\) are the degree-two elliptic quotients after identifying their targets:
\[
g_+=\left(\frac{-t}{(t+1)^2},\frac{-y}{(t+1)^3}\right),
\qquad
g_-=\left(3+\frac{t}{(t-1)^2},\frac{c y}{(t-1)^3}\right).
\]
Their pointwise sum is the degree-four map \(f_4=g_++g_-\). A degree-three map \(f_3\) to \(E\) has coordinates
\[
x_E=\frac{2ct^3+(2c+3)t^2+t+4c+2}{D_3(t)},\qquad
y_E=\frac{y\big((4c+1)t^3+4ct^2+(2c+4)t+4c+1\big)}{D_3(t)^2},
\qquad D_3(t)=t^3+2c+3 .
\]
Neither map has a nontrivial finite étale intermediate cover.

For every \(r\ge2\) prime to five, take \(X=O_{3r}:y^2=x^{6r}+x^{3r}+1\) and pull any finite étale isogeny back along \(X\to Y\xrightarrow{f_i}E\), where \(t=x^r\) and \(i=3,4\). Let \(Z\to X\) be the resulting first leg. Any separating map \(h:Z\to B:y^2=x^5-x\) descends to a tame cyclic first leg of degree dividing nine, and has different exponent at least
\[
m_r=\max\{1,\lceil(r-2)/3\rceil\}
\]
at every point over \(x=0\) or \(x=\infty\). Thus there is no common finite étale span with such a first leg, and \(\deg\operatorname{Diff}(h)/(2g(Z)-2)\ge 4m_r/(6r-4)\).

For \(f_4\), the [cubic support bound](../../cartier_and_spin/cubic_character_support_forces_bolza_descent.md) removes two Frobenius orbits of order \(401\cdot977\). For both maps the remaining Cartier weights allow only one residue class among the first \(r\) canonical coefficients.

[Proof and exact replays](../../../Proofs/jacobians/isogeny_sieves/mixed_elliptic_towers_force_bolza_ramification.md)

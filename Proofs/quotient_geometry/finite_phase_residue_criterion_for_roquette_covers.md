# Interpolating a short additive jet by Serre duality

At a pole with parameter \(t\), put \(K=k((t))\). The additive torsor of \(x^q-x=y^2\) is unramified there exactly when it splits over \(K\), since the residue field is algebraically closed. If a root exists, it has pole order two. Write it as \(U^2\) in \(K\), with \(U\) of pole order one. Choose the sign so the leading terms of \(y\) and \(U^q\) agree. Expanding the unique square root of the unit \(1-U^{2-2q}\) with constant term one gives
\[
 y=U^q-\tfrac12 U^{2-q}\pmod {t^q}.
\]
The first omitted term has order \(3q-4\ge q\). Only \(U\bmod t\) enters this congruence. Conversely, if the congruence holds then \(y^2-(U^{2q}-U^2)\) is integral. The additive polynomial is surjective on the complete local ring by Hensel's lemma, so a root exists. Away from the poles the additive equation is étale.

For \(U=b/t+c\bmod t\), the first two coefficients of \(dy\), in orders \(q-3,q-2\), are \(b^{2-q}, b^{1-q}c\). Terms of order at least \(q\) in \(y\) do not affect these coefficients. Thus \(dy\) is regular and its divisor contains \((q-3)D\). Equality follows by the genus assumption; in particular \(dy=\rho\alpha\) for one nonzero scalar \(\rho\). Choose \(a^{2-q}=\rho\). For the fixed jets in the statement, the permissible jets of \(U\) are exactly \(a\xi_P u_P\bmod t\) with \(\xi_P^{q-2}=1\). This argument also proves coordinate independence: a jet in \(\mathcal O(P)/\mathcal O(-P)\) is recovered from those two differential coefficients up to the stated roots of unity. Changing the scalar of \(\alpha\) has only the displayed common scaling effect.

A tuple of proposed jets of \(y\) comes from a global section of \(\mathcal O(qD)\) precisely when its connecting image vanishes. The congruences give
\[
 a^q\sum_P \xi_P^q v_P=a^{2-q}w.
\]
The \(q\)-th power permutes \(\mu_{q-2}\) and every nonzero scalar is a \((2q-2)\)-th power. This proves both directions of the projective criterion. Serre duality identifies the connecting image paired with a test differential with the sum of the local residues of the jets times that differential (use the same sign convention for both sides). The tuple for \(w\) cannot be realized globally: it vanishes at every point of \(D\), has a nonzero term of order \(q-2\) there, and any global lift would be regular everywhere and hence constant. A successful scaled tuple has a unique lift, since \(H^0(\mathcal O(-qD))=0\).

For such a lift take a connected component \(W\) of the normalized additive cover. It is finite étale over \(Y\), of degree \(d\mid q\), by local splitting and the translation action. The functions \((x,y)\) on it give a map to the smooth projective \(R_q\), separable because \(dy\ne0\). Comparing the degrees of the two functions named \(y\) shows that the map has degree \(dn\). Now \(2g(W)-2=d(q-3)n=dn(2g(R_q)-2)\), so this leg too is everywhere étale. Compose the first leg with the original Bolza map. Conversely an actual source carries the pulled-back functions, with \(D\) the reduced inverse image of Roquette infinity; the canonical divisor and local splitting follow by étaleness.

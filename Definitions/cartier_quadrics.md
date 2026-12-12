# Quadratic relations on Cartier-fixed differentials

ID: `cartier_quadrics`. Uses [canonical tensors](canonical_tensors.md) and [actual spans](correspondences.md).

Work over an algebraically closed field \(k\) of characteristic \(p>0\). On a curve \(D\) let
\[
 V(D)=\{\eta\in H^0(D,\omega_D):\mathcal C\eta=\eta\},\qquad
 U(D)=k\otimes_{\mathbf F_p} V(D),\qquad
 Q(D)=\ker\left(\operatorname{Sym}^2_k U(D)\longrightarrow H^0(D,\omega_D^2)\right).
\]
Here \(\mathcal C\) is absolute Cartier on differentials, inverse semilinear over \(k\). The map \(U(D)\to H^0(D,\omega_D)\) is injective and its image is the stable image of Cartier by semilinear descent. Products use the symmetric algebra also in characteristic two. The relation space \(Q(D)\) has coefficients in \(k\), even when one remembers \(V(D)\).

Choose a maximal étale field \(M_X\) over \(k(X)\) by adjoining all connected finite étale levels in a separable closure. Passing by pullback among embedded levels gives unions \(V_X,U_X,Q_X\). Relations among forms already present at any level are unchanged upon passing higher, by separability. The pair \((U_X,Q_X)\) retains only a vector space and a subspace of its symmetric square. It carries no chosen basis, maps between levels, or group action.

For \(W\subseteq U_X\) set \(Q(W)=Q_X\cap\operatorname{Sym}^2 W\). A point of the quadrics on \(W\) over an extension \(F/k\) is a nonzero \(k\)-linear functional \(W\to F\) up to \(F^\times\), killing \(Q(W)\) by multiplication of values. This definition also applies to infinite \(W\). Evaluation at compatible points of the levels gives such a point for \(U_X\) upon choosing compatible cotangent frames.

A linear map respects the quadrics if its symmetric square sends source relations into target relations. An isomorphism of pairs requires this in both directions. A map respecting the fixed forms is the scalar extension of an \(\mathbf F_p\)-linear map on \(V\).

# All cubic levels of supersingular genus-two curves and two elliptic quotients

Work over an algebraically closed field of characteristic two. Put
\[
 S_c:\ y^2+y=x^5+c x^3,\qquad
 E_d:\ h^2+h=z+d/z,\qquad d\ne0,\qquad
                         c^5=(d+1)^5/d^4 .
\]
All curves denote smooth projective models. Every connected étale degree-three cover of \(S_c\) is cyclic. Up to automorphisms of the base these covers are indexed **without repetitions** by the displayed \(d\)'s. There are five orbits of size eight for \(c\ne0\) and one of size forty for \(c=0\).

A representative of genus four and its unique connected étale double up to the cubic deck group are
\[
 \begin{aligned}
  T_d &: h^2+h=z+d/z,\qquad s^2+s=d/z^3,\\
  Y_d &: a^2+a=d(r+1/r),\qquad b^2+b=d(r^3+1/r^3).
 \end{aligned}
\]
The composite \(Y_d\to T_d\to S_c\) is étale of degree six with Galois closure of group \(A_4\). Every imprimitive connected étale cover of degree six occurs in this way.

## Four equivalent tests on an arbitrary tower

Fix **any** of the allowed \(d\)'s, and let \(\alpha^3=d\). A hyperbolic curve shares a connected finite étale cover with \(S_c\) if and only if one of the following maps exists on some connected étale level. The indices and completed fields must hold on every sheet and there is no other ramification.

* To the supersingular elliptic curve \(w^2+w=u^3\), with one weak quadratic fibre at infinity of class \(\alpha^2 u\).
* To the ordinary elliptic curve \(E_d\), with one quadratic fibre over \(z=0\) of class \(d/z^3\), of jump five.
* To the line, with one branch value at infinity of group \(V_4\) and character space \(\langle\alpha^2 u,u^3\rangle_{\mathbf F_2}\).
* To the line with two \(V_4\) branch values at zero and infinity. In each reciprocal parameter \(v=r,1/r\) vanishing there, the character space is \(\langle d/v,d/v^3\rangle_{\mathbf F_2}\).

These are Artin–Schreier classes. In particular comparing \(S_0\) with the [Klein class](tame_covers/an_etale_triple_of_fermat_nine_covers_the_ordinary_genus_two_klein_partner.md) can use the **same supersingular elliptic target** with one branch value, weak quadratic on one side and tame cubic on the other. The two maps need not agree or identify their marked sets.

[Proof](../../Proofs/quotient_geometry/all_cubic_levels_of_supersingular_genus_two_curves_and_two_elliptic_quotients.md)

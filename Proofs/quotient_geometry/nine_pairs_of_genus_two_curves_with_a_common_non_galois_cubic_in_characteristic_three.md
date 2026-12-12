# Proof by the two cubic maps of branch lines

[Statement](../../Theorems/quotient_geometry/nine_pairs_of_genus_two_curves_with_a_common_non_galois_cubic_in_characteristic_three.md). Let \(Y\to X\) be such a map. Riemann–Hurwitz gives \(g_Y=4\).

## The source

For a non-Galois cubic take the \(S_3\)-closure and its quadratic intermediate \(L\to X\). It corresponds to a partition of the six hyperelliptic branch points into two and four. Indeed the fifteen differences of distinct Weierstrass points up to sign give all nonzero two-torsion, by the unique degree-two pencil. Thus \(L\) is the compositum of the two double covers of the branch line, a rational curve \(R\) and an elliptic curve \(E\).

The cyclic cubic over \(L\) defines a line in \(H^1_{\rm et}(L,\mathbf F_3)\) anti-invariant under the involution of \(L/X\), since a transposition acts by inversion. This whole anti-invariant space comes from \(E\). In fact decompose under the four group characters of the biquadratic cover. Invariants under each subgroup are the cohomology of its quotient by exact averaging and the finite direct image, also at branch points. The rational quotients contribute zero.

So the closure is \(R E'\) for an étale cubic isogeny \(E'\to E\). Choose a branch point of \(E\) as origin. The simultaneous involution on \(R,E'\) with negation on \(E'\) gives a transposition over \(X\). Its quotient \(Y\) has degree two over \(E'/\{\pm1\}\), proving hyperellipticity. In contrast a free order-three action on a hyperelliptic curve is impossible. The induced projectivity has a fixed point, above which the fibre has size at most two.

## Branch data

Any second cubic to genus two also descends to the hyperelliptic lines. Indeed the ratio of two pulled-back regular differentials is invariant under the involution of \(Y\), hence so is the pulled-back hyperelliptic coordinate. The induced rational map \(\phi\) has degree three. Its ramification is simple over four of the six target marks, since the maps to the lines have degrees two and the cubic on curves is étale. More explicitly, above a target mark the product of the index of \(\phi\) and the upper double index equals two. Away from the marks both indices are one. Riemann–Hurwitz gives four ramified points, with distinct images. Each of these four fibres contains one residual single point, and each other marked fibre has three points. These four singles and two triples form exactly the ten branch marks of \(Y\).

Conversely these data give a connected normalized double of the upper line branched at the ten marks, étale over the genus-two double by the local index calculation. Two such presentations on identical upper marks give maps on one and the same curve since the double is unique. Identical pencils up to changing target coordinate give isomorphic endpoints, since all target marks are images of upper marks.

## A shared single point

Normalize that point and its images to infinity. Put \(w=x-t\) at the double pole over infinity. After an affine target change the pencil is
\[
           \phi=P/w^2,\qquad P=w^3-Cw+D,\qquad CD\ne0 .
\]
Indeed \(D\ne0\) and the remaining critical points satisfy \(w^3+Cw+D=0\), with distinct roots. At a root \(r\) the value is \(C/r\) and the residual single point is \(-D/r^2\). For \(E=C^2/D\) and two triple values cut out by \(z^2+Hz+K\), the finite marks downstairs and upstairs are respectively
\[
\begin{aligned}
 f(z)&=(Dz^3+C^2z^2+C^3)(z^2+Hz+K),\\
 F(w)&=(w^3+Ew^2+Cw+D)(P^2+Hw^2P+Kw^4).
\end{aligned}
\]
If both pencils have the same \(t\), the coefficients of \(F\) in degrees \(0,1,2,7\) recover \(D,C,H,K\) successively. Otherwise arrange \(t_1=0,t_2=1\). Equate \(F_1(w+1)=F_2(w)\), imposing \(DE=C^2\) for each. Require \(f_1\) squarefree, which makes the identical upper marks distinct.

## Disjoint sets of singles

Put the two remaining marks at \(0,\infty\). For each pencil send the two triple values to \(0,\infty\), keeping infinity over infinity. Write it as
\[
   Q/P,\qquad P=x^2+p x+q,\qquad Q=x^3+r x^2+s x+t .
\]
Use type 0 if \(q=0\) and type 1 if \(t=0\). Set
\[
\begin{aligned}
 d&=p^2-q,\quad W=PQ/x,\\
 R&=(p x^2+(q+rp-s)x+rq-t)^2-P(qx^2+(rq-t)x+sq-tp).
\end{aligned}
\]
The singles are roots of \(R\), the discriminant in \(T\) of
\((Q(T)P(x)-P(T)Q(x))/(T-x)\). Require
\[
 d_1 d_2\ne0,\qquad R_1=d_1W_2,\quad R_2=d_2W_1,\qquad xW_1W_2\text{ squarefree}.
\]
These suffice. The two triple fibres are disjoint and reduced by squarefreeness, and the four distinct roots of each \(R\) require four distinct ramified fibres. This uses the whole different, hence only simple ramification occurs. The finite target marks are the roots of
\[
 z(B^2C^2-C^3-B^3D),\qquad (B,C,D)=(r-z,s-zp,t-zq).
\]
Exchange the pencils if needed to leave types \(00,01,11\). Scale \(x\) to set \(p_1=1\) in type 0 or \(q_1=1\) in type 1.

## Finite algebra certificate

Run the [SageMath certificate](genus_two_cubic_collisions.py) with `sage -python Proofs/quotient_geometry/genus_two_cubic_collisions.py --pairs`. It introduces an inverse for the product of required nonzero coefficients. It saturates by the squarefreeness tests using ideal quotients until stable. The quotient dimensions and geometric point counts are as follows.

| Case | Dimension as a vector space | Geometric points | Unordered pairs after removing loops |
|---|---:|---:|---:|
| Shared | 26 | 24 | 6 |
| 00 | 2 | 2 | 0 |
| 01 | 4 | 4 | 2 |
| 11 | 20 | 16 | 1 |

For each zero-dimensional ideal the script changes to lexicographic order and solves from the last variable backwards. At every extension of a partial solution the univariate gcd splits completely over \(\mathbf F_{3^{12}}\), verified with multiplicities. This excludes further geometric points, including over any larger algebraically closed field. The script tests the target polynomials, computes their [critical values](four_critical_values_classify_genus_two_curves_in_characteristic_three.md) and independently identifies geometric orbits by all normalizations of three of the six marks to \(0,\infty,1\). The two tests agree. The first three rows in the statement are the shared case, and the fourth and fifth come from \(01,11\), respectively.

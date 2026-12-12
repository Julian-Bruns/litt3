# Six Tango classes on a quadric and a cubic in characteristic three

Work over an algebraically closed field of characteristic three. For [Tango classes](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) use their [affine differences](tango_pairs_and_five_term_relations_in_characteristic_three.md). In \(\mathbf P^4\) with coordinates \(a,b,c,d,e\) take the surface
\[
                  S:\qquad ad=b^2+c^2,\qquad e^3=bc(a-d).
\]
It has ten singular points, all over \(\mathbf F_3\). They are
\[
    (1,t,u,t^2+u^2,-tu)\quad(t,u\in\mathbf F_3),
                    \qquad (0,0,0,1,0).
\]

## The six classes

Let \(X\) be any smooth connected projective hyperbolic curve. Six distinct classes of sum zero, with differences generating the canonical line, give a map \(X\to S\) by regular differentials
\[
                   h,\quad th,\quad uh,\quad (t^2+u^2)h,\quad rh .
\]
The first four form a basis of the \(\mathbf F_3\)-span of all differences. The last is uniquely specified by the cubic. Any partition into two ordered triples works. The two triples are
\[
                 [(t-j)dt],\quad [(u-j)du]\qquad(j\in\mathbf F_3).
\]
Equivalently, use separating \(t,u\) with
\[
     h=d\log(t^3-t)=-d\log(u^3-u)
\]
such that the first four forms are regular, linearly independent and generate the canonical line. These conditions already suffice for six distinct classes of sum zero.

## Classification in genus four

A curve of genus four has at most six Tango classes. It has six **exactly** for the smooth hyperplane sections
\[
                      e=L(a,b,c,d)
\]
of \(S\), where \(L\) is any linear form. Smoothness just means avoiding the ten listed points. Every such section is ordinary and canonically embedded. Its six classes sum to zero. This describes the curves up to isomorphism, allowing repetitions.

## Recognizing an étale leg

For the six classes on \(X\), the condition
\[
           rh=L(h,th,uh,(t^2+u^2)h)
\]
with \(L\) avoiding the ten points gives an **étale map** to the corresponding genus-four section. Conversely every étale map to such a section supplies these data.

Over \(\mathbf F_3\) exactly six choices of \(L\) avoid the points, all giving the same curve up to isomorphism. It is an étale cyclic cubic over
\[
                H_1:\quad y^2=1+x^2+x^4-x^6 .
\]
Thus sharing a cover with the [Fermat quartic or quintic](../quotient_geometry/fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md) is equivalent to finding the six classes on some connected étale level with such a **prime-field** linear relation. A single choice \(L=-a-d\) suffices with suitable labels.

The two surface equations hold before imposing any linear relation on the fifth differential. Their existence alone gives no map to a fixed hyperplane section.

[Proof](../../Proofs/cartier_and_spin/six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md)

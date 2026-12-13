# Proof by taking the ratio of two pulled-back differentials

[Statement](../../Theorems/quotient_geometry/one_wild_character_recovers_maps_and_tests_the_ramification_of_a_joint_image.md)

[Surjectivity onto the local character spaces](local_actions/punctures_and_all_ramification_from_two_layers_of_characters.md#local-characters) supplies the simultaneous global character. We use [Artin–Schreier–Witt theory](https://arxiv.org/pdf/0807.4790#page=6) with the first Witt coordinate giving reduction modulo \(p\). This reduction has break \(n\), so the character has order \(p^2\).

## The local estimate

Take two separable embeddings of \(k((t))\) into one completed field \(E=k((z))\), writing \(u,v\) for the respective images of \(t\), of equal order \(a\). Write \(\epsilon=\operatorname{ord}_z(du/dz)-a+1\) and suppose
\[
                        L=(1-1/p)na-\epsilon>0 .
\]
Suppose the two pulled-back Witt classes agree. Then
\[
 \operatorname{ord}_z\big((u/v)^{m-n}-1\big)\ \ge L .             \tag{1}
\]
Indeed \(u^{-n}-v^{-n}=w^p-w\) with \(w\) of pole order at most \(na/p\). By Witt addition, \(u^{-m}-v^{-m}\) is an Artin–Schreier difference plus a term of pole order at most \(pna\). The correction polynomials in the second coordinate are homogeneous of degree \(p\) in the first coordinates, including \(w,w^p\). The primitive in that Artin–Schreier difference has pole order at most \(ma/p\).

Differentiation therefore makes the differences of the two first and the two second differentials have respective orders at least
\[
           -na/p-1,\qquad -\max(ma/p,pna)-1.
\]
But \(d(u^{-j})\) has order \(-ja-1+\epsilon\) for \(j=n,m\). For each \(j\) the quotient \(d(v^{-j})/d(u^{-j})\) is one modulo order \(L\) since \(m\ge(p+1)n\). Dividing these quotients gives (1).

If the residue of \(u/v\) is one, (1) implies
\[
                         \operatorname{ord}_z(u-v)\ge a+L/h.     \tag{2}
\]
For \(a=1\) the residue condition is automatic. The first Artin–Schreier difference cannot have pole order \(n\), so the residue has \(n\)-th power one. Now use (1) and coprimality.

For the variant with two order-\(p\) characters, take reduced Laurent representatives \(A,B\) of pole orders \(n,n+h\). The same derivative estimate has no Witt correction. The quotient \(A'/B'\) is the \(h\)-th power of a parameter, since in characteristic two both derivatives are squares. Thus (2) holds directly in this parameter. Order of contact is unchanged under a common invertible change of parameter.

## Recovering the map

For a map étale over \(y\), the local classes are nonzero exactly over \(y\), and (2) gives the expansion of the image of \(t\) through degree \(2g+2\) there. Indeed any two solutions agree to order strictly greater than \(2g+2\). This is finite jet data. For instance, changing the image by order greater than \(m+pn+2\) changes the Witt vector by a Witt difference with regular coordinates, hence by a coboundary. This follows by the same degree-\(p\) correction formula, whose difference terms each contain a first-coordinate difference. Local equality is tested by reduction of the two coordinates in succession. Thus finite polynomial equations with the leading coefficient nonzero suffice to find the required jets.

Choose functions having their only poles at \(y\) of orders \(2g,2g+1\), using Riemann–Roch. They generate the field since the extension degree over their join divides both pole orders. On \(C\) the jets prescribe every principal part and the constant term at any one point of the fibre. Solve in the space of functions with poles bounded by the given multiple of the fibre. The solution is unique since the difference would be a constant vanishing at a point. For proposed local data one must still check existence, the curve equations and the resulting map and local classes.

In the maximal étale field the deck group fixes the character by restriction. If an automorphism fixes the restricted character, compare the two copies of \(Y\) on their joint normalization. At every place of this normalization the local absolute Galois group still acts inside the absolute Galois group of the maximal étale field, since every further étale layer splits locally. Thus the local data agree. The two maps agree by recovery, so the automorphism is a deck transformation.

For the first test on a comparison, the normal closure of \(f\) is étale over the complement of its branch values. The choice of \(y\) ensures that each sheet followed by \(g\) is étale above \(y\). Recovery identifies exactly the sheets agreeing on \(k(Y)\), so their blocks give the compositum with \(k(X)\) by Galois theory.

## Local sheets of the joint image

At \(c\) put \(K=K_{X,f(c)}\), \(F=K_{Y,g(c)}\) and \(B=K_{C,c}\) for the completed fields. For a pair of \(K\)-embeddings of \(B\) take the compositum \(E\) of their images \(B_1,B_2\) in a separable closure of \(K\). These pairs up to simultaneous conjugation are exactly the branches above \((c,c)\) in the indicated normalization. This follows by tensoring the two completed field extensions over \(K\).

Put \(r=[E:B_1]=[E:B_2]\). The two induced embeddings of \(F\) have index \(a=r e_g(c)\), and
\[
        \epsilon\le \delta(E/B_1)+r\delta_g(c)
                         \le r(\delta_f(c)+\delta_g(c)).
\]
For the last inequality use a uniformizer of \(B_2/K\). The derivative of its minimal polynomial over \(K\) has valuation \(r\delta_f(c)\) in \(E\). Its minimal polynomial over \(B_1\) divides that polynomial integrally, and the different of \(E/B_1\) divides the different of the order generated by the uniformizer. This is the usual derivative bound for the different.

Here the residue of \(u/v\) has order dividing \(d!\). In the local Galois closure the embeddings are conjugate by a group of order dividing \(e_f(c)!\), and the ratio of leading coefficients is a power of its character on the tangent line. Since \(m-n=hR\), (1) now forces residue one. Thus agreement implies (2) also in this ramified comparison.

A global function which is a parameter at \(g(c)\) of degree at most \(2g_Y+1\) exists by Riemann–Roch. Its two images live on a component of the normalized global product with projections of degree at most \(d\) to \(C\). If unequal, their difference has pole degree at most \(2(2g_Y+1)de\), bounding the contact order. This contradicts (2) under the stated bound on \(n\), since \(a\ge r\). Thus the embeddings agree on the whole completed field \(F\). Conversely equal embeddings on \(F\) give equal characters.

The completed field of \(D\) at the image of \(c\) is the compositum \(KF\) in \(B\), by density and finiteness. Hence the number of equivalence classes is \([KF:K]\), the required index. At a point unramified for \(f\) it is automatically one. Finally, when the two original indices agree, the indices on \(D\) agree by multiplicativity. Conversely two étale legs on \(D\) force equal original indices.

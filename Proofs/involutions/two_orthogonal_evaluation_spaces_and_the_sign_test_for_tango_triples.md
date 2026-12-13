# Proof by diagonalizing differentiation with respect to a logarithmic form

[Statement](../../Theorems/involutions/two_orthogonal_evaluation_spaces_and_the_sign_test_for_tango_triples.md). Write \(h=dx/x\). At a zero of order \(\ell\), divide \(x\) by a local cube to make it a unit with constant one and remove the terms of positive degree divisible by three up to order \(\ell+1\). This can be done in ascending order. The first nonconstant term now has degree \(\ell+1\) prime to three, so taking an \((\ell+1)\)-st root of \(1-x\) gives the parameter in the statement.

Let \(\partial=d/h\). Over the cube subfield \(1,x,x^{-1}\) give eigenspaces of eigenvalues \(0,1,-1\). Thus \(rh\) is exact precisely when \(r\) is a sum of the two nonzero eigentypes.

## The two spaces

An eigenfunction \(u=x^\epsilon A^3\) has triple orders by regularity of \(h\). Thus \(A\) ranges over sections of \(\mathcal O(D+\epsilon\operatorname{div}(x)/3)\), the canonical line twisted by nontrivial three-torsion. Riemann–Roch gives dimension \(b\). The local ratios \(x/x_P\) are cubes. The map from \(A\) to \(J\) is linear, and zero principal parts force \(u\) regular and then zero.

The residue pairing is perfect since \(h\) has order \(\ell\) and the permitted pole orders run from one through \(\ell\). For the two signs the product of the local roots is the global function \((u_+u_-)^{1/3}\). Apply the residue theorem after multiplying by \(h\). Dimensions give the complement assertion.

## Recovering the translation forms

Put \(t=w/h,\ r=t^3-t\). Then \(r\) descends and \(rh\) is exact since Cartier kills \(t^3h-w\). The eigencomponents \(u_\pm=(r\pm\partial r)/2\) have poles bounded by \(3D\). Indeed \(\partial r=-dt/h\) has pole order at most \(2\ell+1\le3\ell\). Their sum gives the required principal parts. Conversely take the two eigenfunctions from the indicated vectors. Their sum \(r\) gives an Artin–Schreier equation \(t^3-t=r\) split at every completion by the polar identities. On one component \(w=t h\) is regular and Cartier-fixed by exactness of \(rh\). Its translations have the required form. The sum \(r\) is unique since the difference between two solutions would be a constant \(c_0\) with \(c_0 h\) exact. This gives uniqueness of the two vectors. For the pairing substitute \(w=t h\) in the [residue formula](residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md#residue-pairing).

When \(\ell=1\), comparing orders three and one gives \(a_1^3+c_1^3=v_1^3\) and \(a_1^3-c_1^3=v_1\) in subscripts denoting pole orders. This proves the simple-zero formula. For entirely simple zeros, equal principal parts in the two spaces make \((u_+-u_-)h\) regular and exact. Conversely for any regular exact \(rh\), \(r\) has only simple poles and its eigencomponents have poles bounded by \(3D\) as above. Their leading polar coefficients cancel, identifying the intersection with the Cartier kernel up to scalar Frobenius. The dot product and the orthogonal involution now follow.

## Signs

A nonzero \(r\) has trace equation \(d\log r=h\) precisely when \(u_-=0\), equivalently \(c=0\). The [triple coordinate](../tango/tango_pairs_and_five_term_relations_in_characteristic_three.md#the-first-possible-dependence) then gives the three classes \([(t-j)dt]\). Conversely a triple permuted by translations has \(r=t^3-t\) on the base, and \(v\ne0\) since \(t\) is nonconstant. With an orientation double, negating the polar vector negates \(r\) by uniqueness, so the two choices of orientation combine by \(t\mapsto-t\) up to translation. Conversely pull back a permuted triple to the kernel of the sign character.

At a pole of \(t\) of order \(m\), \(dt=-rh\) gives \(\ell\ge 2m-1\), with equality exactly for \(3\nmid m\). Thus \(m\le M\). In the equation \(v^3-v\equiv(1-z^{\ell+1})a^3\) the coefficients at orders \(3j\) give \(a_j^3=v_j^3-v_{3j}\). For \(3\nmid j\) the equation requires \(v_j=0\) unless \(i=(j+\ell+1)/3\) is integral. Then \(v_j=a_i^3=v_i^3\) since \(3i>M\). There is no condition above \(M\), and \(i>j\) below the possible top odd index. At that index \(i=j=M\), necessarily prime to three, giving exactly the three choices. This proves both directions of the recursion.

At regular points of \(t\), the common remainder is \(\ell\bmod3\), since \(r\) and any vanishing factor \(t-j\) have triple orders. At a pole it is \(\ell-m\bmod3\). A pole with \(3\nmid m\) occurs precisely at a nonzero odd top coefficient. For \(\ell=6k+1\) one subtracts \(3k+1\), and for \(\ell=6k+3\) one subtracts \(3k+2\). These are the two toggles. When all zeros are simple or triple the only possible nonzero polar coefficients are signs at simple zeros, and the output \(a\) has these very coefficients. Étale pullback preserves every zero order.

# Proof by diagonalizing differentiation with respect to a logarithmic form

[Statement](../../Theorems/cartier_and_spin/two_orthogonal_evaluation_spaces_and_the_sign_test_for_tango_triples.md). A fixed form is logarithmic, so write \(h=dx/x\). Its divisor of zeros has degree \(2b\). The normalized parameter exists because the coefficient at \(z^2\) vanishes by the local Cartier formula. Changing the parameter changes the evaluations just by a common sign in that coordinate for all spaces.

Let \(\partial=d/h\). In the basis \(1,x,x^{-1}\) over the cubes the operator has eigenvalues \(0,1,-1\), respectively. For a rational \(r\), \(rh\) is exact precisely when \(r\) is a sum of the two nonzero eigentypes, by differentiating in that basis.

## The two spaces

An eigenfunction \(u\) is \(x^\epsilon a^3\). The divisor of \(x\) is divisible by three by regularity of its logarithmic derivative. Thus \(a\) ranges in the sections of \(\mathcal O(D+\epsilon\operatorname{div}(x)/3)\), the canonical line twisted by nontrivial three-torsion. Riemann–Roch gives dimension \(b\). All orders of \(u\) are divisible by three. Vanishing of its leading coefficients forces \(u\) regular and then zero. This gives the parametrization up to scalar Frobenius.

For \(u_+,u_-\) from the two spaces the product is \(a^3\) for a function \(a\) with poles bounded by \(2D\). The residues of \(ah\) are the cube roots of the coordinate products. The residue theorem after cubing and dimensions give orthogonality and equality with the complement.

A local expansion with leading coefficient \(c\) is
\[
                 u=c z^{-3}-\epsilon c z^{-1}+O(1)
\]
by the eigenfunction equation. Thus equal leading vectors for two opposite eigenfunctions give a regular exact form \((u_+-u_-)h\). Conversely for any regular exact form \(rh\), \(r\) has at most simple poles on \(D\), and its nonzero eigencomponents are linear combinations of \(r,\partial r\). These have poles bounded by \(3D\), and the leading terms cancel in the sum. This identifies the intersection with the Cartier kernel up to scalar Frobenius.

## Recovering the translation forms

Given \(w\), put \(t=w/h\) and \(r=t^3-t\). Then \(r\) descends to \(X\) and \(rh\) is exact since Cartier kills \(t^3 h-w\). Its polar terms at each point are
\[
                       r=v^3 z^{-3}-v z^{-1}+O(1)
\]
in the corresponding coordinate. Thus \(\partial r\) has poles of order at most three, and \(r=u_++u_-\) with the same bound for both eigencomponents. For their leading vectors \(c_\pm\) one has \(c_++c_-=v^3,\ c_+-c_-=v\). Since \(c_\pm\in L_\pm\), this yields
\[
                  v^{[3]}+v\in L_+,\qquad
                  v^{[3]}-v\in L_- .
\]
Conversely these conditions give the eigencomponents by halving the displayed vectors. The resulting Artin–Schreier equation is split on completions by its polar parts, hence defines an étale step. The form \(w=t h\) is regular, fixed by Cartier because \(rh\) is exact, and has the stated translations. The pairing formula follows by taking residues.

## Signs

For \(v\) a vector of signs the conditions say precisely \(v\in L_+\). Then \(r=u_+\) has poles of order three everywhere on \(D\) and \(d\log r=h\). At a pole of \(t\), \(t\,dt\) has order \(-3\). Away from the poles we have \(dt=-rh\) with \(\operatorname{ord}r\) divisible by three and \(h\) a unit. Any zero of \(t\) is a zero of \(r\) of the same order. Thus the [triple criterion](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#triple-construction) applies. Conversely a triple with the specified descent gives \(r=t^3-t\) on \(X\) with \(d\log r=h\). A pole of order \(m\) of \(t\) forces \(h\) to vanish to order at least \(2m-1\), so \(m=1\) and the pole lies over \(D\). A point over \(D\) cannot be regular for \(t\), since then \(\operatorname{ord}(dt)=1+\operatorname{ord}r\equiv1\bmod3\) and any zero of \(t\) has order divisible by three. Comparing the two polar coefficients of \(r\) as above gives signs.

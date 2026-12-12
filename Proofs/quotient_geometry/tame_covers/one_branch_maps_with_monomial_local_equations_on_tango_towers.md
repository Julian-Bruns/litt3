# Proof by a primitive with a gap in its Laurent expansion

[Statement](../../../Theorems/quotient_geometry/tame_covers/one_branch_maps_with_monomial_local_equations_on_tango_towers.md)

Use the [affine coordinate theorem](../../../Theorems/cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md). Throughout the construction we allow connected finite étale changes of level and pull back all existing data. Write \(b=g-1\) on the current curve. Take a line \(N\) with \(N^{mqs/p}\) equal to the given Tango line. Set
\[
               L=N^{qs},\qquad K=L^m,\qquad A=N^{ms}.
\]
In frames \(n_i\) of \(N\) use the affine coordinates \(x_i\) of level \(q\) with \(dx_i=n_i^{mqs}\). The frames of \(A\) can be taken to be \(n_i^{ms}\), by rescaling the coordinates by \(q\)-th powers of units.

## A rational primitive

Take a nonzero section \(v\) of \(N^{m+1}\) after [positive line pullback](../../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Apply the section assertion of the affine coordinate theorem with \(U=N^s,\ t=v^s\). We obtain a section \(w\) of \(L\) with simple zero divisor \(D\) disjoint from the zeros of \(t\), and in local coefficients
\[
                           w_i=h_i^q+t_i^q x_i .
\]
The quotient
\[
                       f_*=\frac{w^{m+1}}{(m+1)t^q}
\]
is a rational function since the line powers agree. Here \(m+1\equiv-r\bmod p\). Differentiation gives \(df_*=w^m\). At each zero of \(t\) the polar part of \(f_*\) is a \(q\)-th power, because only \(h_i^{q(m+1)}\) in the numerator can contribute poles after division by \(t_i^q\).

Choose a rational function \(h\) so \(f=f_*+h^q\) has no poles there, allowing \(h\) simple poles along \(D\) and none elsewhere. The prescribed principal parts lift after étale pullback since the obstruction belongs to \(H^1(\mathcal O(D))\) and \(D\) has positive degree. At a point of \(D\), \(z=w_i\) is a parameter. The local coefficient \(R=z h\) is regular. It can be adjusted by the coefficient of an arbitrary section of \(L\), by adding to \(h\) that section divided by \(w\).

## Clearing the intermediate terms

We can arrange at every point of \(D\)
\[
                            R=R_0+O(z^r),\qquad R_0\ne0 .
\]
Indeed apply [nonconstant jet interpolation](../../../Theorems/cartier_and_spin/prescribing_nonconstant_jets_in_power_frames_on_an_etale_level.md) with \(U=N^q,\ P=s,\ n=r-1\). Its bound holds since \(b=m\deg D/2\) and
\[
                    r-1-\lfloor(r-1)/p\rfloor\le m/2 .
\]
For \(q\ge4\), \((q-3)(r-1)\ge2\), using odd \(r\) if \(q=4\). For \(q=3\) we have \(r\ge4\), so the floor saves at least one. We can prescribe \(R_0\) over any subset of size less than \(\deg(N^q)=\deg D/s\).

Since \(t_i\) is an \(s\)-th power, at a pole
\[
      f=a z^{-q}+c z^{m+1}+O(z^{q(r-1)}),\qquad
      a=R_0^q,\quad c=((m+1)t_i(P)^q)^{-1}.
\]
Here \(q(r-1)=m+1+r\), and changes in \(t_i^{-q}\) have order at least \(qs\). This proves the pole and derivative assertions.

## The completed extension

The only polar terms of \(f^r\) are
\[
             a^r z^{-qr}+ r a^{r-1} c z^{-r}.
\]
Two uses of the second term of \(f\) in the expansion already give nonnegative order. Choose \(A_P\) satisfying
\[
             A_P^{q-1}= t_i(P)^{q^2}\, a^{-(m+1)} .
\]
Then \((A_P a^r)^{1/q}+A_P r a^{r-1}c=0\). Subtracting a \(q\)-th power minus its root cancels the polar part of \(A_P f^r\), and the regular remainder is soluble by Hensel's lemma. Conversely we can choose \(R_0\) for any desired class in this formula.

Over \(k((1/f))\) the equation \(v^q-v=A_P f^r\) has full group \(\mathbf F_q\). The trace equations for \(\lambda v,\ 0\ne\lambda\in\mathbf F_q\), have right sides \(\lambda A_P f^r\), all nontrivial Artin–Schreier classes of break \(r\). Thus every nontrivial character has this break, and the extension has degree \(q\). It is the entire completion by the pole order. Its degree-\(p\) characters also show that two such fields agree exactly when the coefficients agree modulo \(\mathbf F_q^\times\).

## The two maps

On \(H_{q,r}\) the map \(x\) has one pole of order \(q\), is étale elsewhere, and has different exponent \((q-1)(r+1)\) at the pole. Thus \(\operatorname{div}dx\) is \(m\) times that point. An étale leg to this curve gives the test by pullback. Conversely rescale \(f\) by a constant to make all classes trivial. On any connected component of the normalized fibre product with \(H_{q,r}\) over the line, both projections are finite étale by the identical completed fields at infinity and étaleness elsewhere. The degree over \(X\) divides \(q\) by the additive Galois group. Compose the first leg with \(X\to Y\).

Finally \(p\mid m\) for \(r\equiv-1\bmod p\). In this case any such \(df\) gives a Tango structure on the very level carrying the map.

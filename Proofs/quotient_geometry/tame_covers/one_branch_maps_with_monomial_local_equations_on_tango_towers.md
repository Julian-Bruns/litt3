# Proof by a primitive with a gap in its Laurent expansion

[Statement](../../../Theorems/quotient_geometry/tame_covers/one_branch_maps_with_monomial_local_equations_on_tango_towers.md)

Use the [affine coordinate theorem](../../../Theorems/cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md). Throughout the construction we allow connected finite étale changes of level and pull back all existing data. Write \(b=g-1\) on the current curve. Take a line \(N\) with \(N^{mqs/p}\) equal to the given Tango line. Set
\[
               L=N^{qs},\qquad K=L^m,\qquad A=N^{ms}.
\]
In frames \(n_i\) of \(N\) use the affine coordinates \(x_i\) of level \(q\) with \(dx_i=n_i^{mqs}\). The frames of \(A\) can be taken to be \(n_i^{ms}\), by rescaling the coordinates by \(q\)-th powers of units.

## Interpolating values at level \(qs\)

Put \(d=qs,\ n=m+1,\ l=n+q=r(q-1)\). We first give a construction that includes \(q=2\). Use affine coordinates at level \(d\) with root \(N^m\) of \(K\). Choose a nonzero section \(t_0\) of \(N^n\) after [positive line pullback](../../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). The section assertion for affine coordinates gives
\[
                w\in H^0(L),\qquad w_i=h_i^d+t_{0,i}^d x_i ,
\]
with simple zeros \(D\) disjoint from those of \(t_0\). Here and below subscripts denote coefficients in powers of the chosen local frame of \(N\).

Choose \(B\in H^0(N^l)\) satisfying
\[
        B_i\equiv (-1/n)^{1/d}h_i^l\pmod{t_{0,i}}
\]
at the zeros of \(t_0\), including multiplicities. This prescription is intrinsic since \(h_i^d\equiv w_i\bmod t_{0,i}^d\). It lifts after étale pullback since the kernel line \(N^{l-n}=N^q\) is positive. We can prescribe nonzero values of \(B\) at fewer than \(\deg N^q=\deg D/s\) points of \(D\) at the same time. The remaining positive kernel becomes generated after further pullback, so we can keep all other values on \(D\) nonzero.

Now put
\[
             f=\frac{w^l/n+B^d}{t_0^d w^q}.
\]
The numerator vanishes modulo \(t_0^d\). Thus the poles are exactly \(qD\). Differentiating gives \(df=w^m\). At \(P\in D\) in the parameter \(z=w_i\) this gives
\[
 f=a z^{-q}+c z^n+O(z^{q(r-1)}),\qquad
 a=(B_i(P)/t_{0,i}(P))^d,\qquad c=1/(n t_{0,i}(P)^d)
\]
since \(d-q\ge q(r-1)\). In the level-\(q\) notation below this uses \(t=t_0^s,\ h=(B/t_0)^s/w\).

## Interpolating jets at level \(q\) for \(q\ge3\)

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

We can arrange at every point of \(D\)
\[
                            R=R_0+O(z^r),\qquad R_0\ne0 .
\]
Indeed apply [nonconstant jet interpolation](../../../Theorems/cartier_and_spin/prescribing_nonconstant_jets_in_power_frames_on_an_etale_level.md) with \(U=N^q,\ P=s\) and orders one through \(r-1\). Its bound holds since \(b=m\deg D/2\) and
\[
                    r-1-\lfloor(r-1)/p\rfloor\le m/2 .
\]
For \(q\ge4\), \((q-3)(r-1)\ge2\), using odd \(r\) if \(q=4\). For \(q=3\) we have \(r\ge4\), so the floor saves at least one. We can prescribe \(R_0\) over any subset of size less than \(\deg(N^q)=\deg D/s\).

Since \(t_i\) is an \(s\)-th power, at a pole
\[
      f=a z^{-q}+c z^{m+1}+O(z^{q(r-1)}),\qquad
      a=R_0^q,\quad c=((m+1)t_i(P)^q)^{-1}.
\]
Here \(q(r-1)=m+1+r\), and changes in \(t_i^{-q}\) have order at least \(qs\). Arbitrary choices of \(R_1,\ldots,R_{r-1}\) instead give the corresponding \(q\)-th powers at orders \(0,q,\ldots,q(r-2)\).

## The completed extension

In either construction with the gap, the only polar terms of \(f^r\) are
\[
             a^r z^{-qr}+ r a^{r-1} c z^{-r}.
\]
Two uses of the second term of \(f\) in the expansion already give nonnegative order. Choose \(A_P\) satisfying
\[
             A_P^{q-1}=(-(r c)^{-1})^q a^{-n}
                     = t_i(P)^{q^2}\, a^{-n} .
\]
Then \((A_P a^r)^{1/q}+A_P r a^{r-1}c=0\). Subtracting a \(q\)-th power minus its root cancels the polar part of \(A_P f^r\), and the regular remainder is soluble by Hensel's lemma. Conversely we can choose \(a\) for any desired class in this formula.

Over \(k((1/f))\) the equation \(v^q-v=A_P f^r\) has full group \(\mathbf F_q\). The trace equations for \(\lambda v,\ 0\ne\lambda\in\mathbf F_q\), have right sides \(\lambda A_P f^r\), all nontrivial Artin–Schreier classes of break \(r\). Thus every nontrivial character has this break, and the extension has degree \(q\). It is the entire completion by the pole order. Its degree-\(p\) characters also show that two such fields agree exactly when the coefficients agree modulo \(\mathbf F_q^\times\).

## The two maps

On \(H_{q,r}\) the map \(x\) has one pole of order \(q\), is étale elsewhere, and has different exponent \((q-1)(r+1)\) at the pole. Thus \(\operatorname{div}dx\) is \(m\) times that point. An étale leg to this curve gives the test by pullback. Conversely rescale \(f\) by a constant to make all classes trivial. On any connected component of the normalized fibre product with \(H_{q,r}\) over the line, both projections are finite étale by the identical completed fields at infinity and étaleness elsewhere. The degree over \(X\) divides \(q\) by the additive Galois group. Compose the first leg with \(X\to Y\).

Finally \(p\mid m\) for \(r\equiv-1\bmod p\). In this case any such \(df\) gives a Tango structure on the very level carrying the map.

## A restriction on the first construction

There \(A_P^{q-1}=(t_0^l/B^n)(P)^d\). In particular any one class occurs at most \(nl\deg N\) times, since \(B,t_0\) have disjoint nonempty zero sets.

Suppose \(r=Q+1,\ Q\ge q\) a \(p\)-power, and \(s\ge(q-1)Q\). The latter holds automatically for \(q=p\) since \(s>Q\). Then \(n=(q-1)Q-1\) and \(d/Q\ge q(q-1)\). Form the rational function
\[
                       H=(B t_0^{q-1})^{d/Q}/w^{q(q-1)}.
\]
The line powers agree since \(l+(q-1)n=q(q-1)Q\). It is a \(p\)-th power. At each pole, both \(H\) and \(f^{q-1}\) have just one polar term, of order \(q(q-1)\). For \(H\) use the exponent \(d/Q\), and for \(f^{q-1}\) use \(n\ge q(q-2)\). The ratio of their leading coefficients is
\[
           (B t_0^{q-1})_i(P)^{d/Q}a^{1-q}
             =(t_0^l/B^n)(P)^{d/Q}.
\]
If constant, say \(\lambda\), then \(H-\lambda f^{q-1}\) would have no poles. Its differential is nonzero, a contradiction.

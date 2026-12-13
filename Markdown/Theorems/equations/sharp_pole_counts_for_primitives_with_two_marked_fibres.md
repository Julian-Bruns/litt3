# Sharp pole counts for primitives with two marked fibres

Let \(Z\) be smooth projective connected of genus \(b+1\ge2\) over an algebraically closed field of characteristic \(p>0\). Fix \(q=p^a\), \(a\ge1\), and \(1<r<p\). Suppose
\[
             \operatorname{div}(df)=(r-1)D,\qquad
             (f)_\infty=qJ,\qquad J\le D
\]
with \(D\) reduced. Require that **every mark outside \(J\) maps to zero**. Then
\[
                \deg J\ \ge\ \frac{r}{q+r}\deg D .
\]
Equality means \(\operatorname{div}(f)=r(D-J)-qJ\). Call these functions minimal for the differential, with the two values fixed.

## All equality cases

Write \(K=K_Z\). In the equality case there is a line \(L\) with \(L^{(q+r)(r-1)}=K\) and sections
\[
   w\in H^0(L^r),\qquad R\in H^0(L^q),\qquad
              dR=w^{q+r-1},\qquad f=\frac{R^r}{r w^q}
\]
after constant normalizations. The divisors of \(w,R\) are \(J,D-J\). Differentiate in pulled-back frames. Conversely these formulas with simple disjoint zero divisors give equality and \(df=(Rw)^{r-1}\).

Given such an \(L\) and a section \(w\) with simple zeros, one can complete it to such data on a connected finite étale level **exactly when** \(w^{q+r-1}\) is locally exact in these frames. One may require \(R\) to avoid zero over any prescribed finite set.

## Triple zeros

For \(r=3\) the sharp bound on some connected finite étale level of \(X\) requires the [residual infimum for exact squares](../primitives/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) to satisfy
\[
                          \delta_X\le\frac{3}{q+3}.
\]
Strict inequality suffices, with \(\mathcal O(D)\) the pullback of **any** prescribed theta characteristic. This works over \(R_{125}\) for \(q=5,25,125\). For \(q=5\), **five eighths** of the marks map to zero and three eighths to infinity. [Simultaneous equality for a family of sixteen functions](sixteen_minimal_primitives_recognize_etale_bolza_maps.md) tests the Bolza class.

[Proof](../../Proofs/equations/sharp_pole_counts_for_primitives_with_two_marked_fibres.md)

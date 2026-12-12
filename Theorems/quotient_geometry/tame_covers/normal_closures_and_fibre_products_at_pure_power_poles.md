# Normal closures and fibre products at pure power poles

Let \(k\) be algebraically closed of characteristic \(p>0\), \(q=p^a\ge3\). Use
\[
 r=\begin{cases}1&p\ne2,\\2&p=2,\end{cases}
 \qquad d=r+2,\qquad g=\gcd(q-1,d),\qquad
 n=(q-1)/g,\quad j=d/g,\quad h=n+j.
\]
Consider a completed extension \(k((t))/k((1/f))\) with
\[
        f=t^{-q}+b(t),\qquad b(t)=\sum_{i\ge1} b_i t^i,\qquad
        \operatorname{ord}_t(df)=r.
\]
An additive shift of \(t^{-1}\) removes any constant term. [Every hyperbolic tower](../../cartier_and_spin/pure_power_poles_for_primitives_on_an_etale_tower.md) has a map to the line with only these poles and no other ramification.

**Normal closure.** Put \(W^n=f\). The normal closure is
\[
            u^q-u=W^j(A f+B+C f^2)
\]
over \(k((1/W))\), with group \(\mathbf F_q\rtimes\mu_n\) over \(k((1/f))\). The coefficients are given by
\[
\begin{aligned}
 A^{1/q}&=(r+1)A b_{r+1},\qquad A\ne0,\\
 C^{1/q}&=\begin{cases}0&p\ne2,\\-A b_2&p=2,\end{cases}\\
 B^{1/q}&=(r+1)A b_d-C b_2^2+
   \begin{cases}((r+1)A b_{d+1})^{1/q}&q=d,\\0&q>d.\end{cases}
\end{aligned}
\]
The triple modulo simultaneous \(\mathbf F_q^\times\)-scaling classifies the degree-\(q\) extension over the fixed base up to isomorphism. For \(q>d\) it amounts simply to matching \(b_2,\ldots,b_d\).

**Two poles over the same base.** In the normalized fibre product, the branches above the chosen pair are as follows.

* Equal triples up to scaling give one unramified branch and \(g\) tame branches of index \(n\) on both sides.
* Otherwise there is a single branch of index \(q\) on both sides. Both different exponents are
  \[
                          (q-1)+g\ell.
  \]
  Take \(\ell=h\) for distinct lines \(A\mathbf F_q\). For equal lines scale to the same \(A\). Take \(\ell=n+2\) if the \(C\)'s differ, and otherwise take \(\ell\) to be the prime-to-\(p\) part of \(j\).

In particular, matching all the completed fields in this family still leaves tame branches since \(n>1\). Whether an individual **global component** avoids them is a separate question.

[Proof](../../../Proofs/quotient_geometry/tame_covers/normal_closures_and_fibre_products_at_pure_power_poles.md)

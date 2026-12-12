# Pure power poles for primitives on an étale tower

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic \(p>0\). Write \(q=p^a\), \(a\ge1\). Principal parts are finite lists of polar terms, taken modulo regular functions. Use brackets for their boundary in \(H^1(X,\mathcal O_X)\).

**Free poles.** A single connected finite étale cover of \(X\), depending only on \(X,q\), works for the following data on \(X\).

* Take any exact regular differential \(\omega\), any principal parts \(P\), and any nonzero effective divisor \(R\).
* On the cover there is a rational function \(f\) with
  \[
                df=\omega,\qquad \operatorname{pp}(f)=(P+T)^q,
  \]
  where \(T\) is bounded by \(R\). All original data are pulled back. One can require \(T\) to have exact order \(R\) at every point of its support and avoid any finite list of forbidden leading coefficients there.

In particular, at any nonempty finite set with chosen parameters \(t\), one can take just a single polar term \(c\,t^{-q}\) at every point above the set and no other poles. The nonzero coefficients can be prescribed on every fibre except one. On that last fibre the coefficients may vary from sheet to sheet.

When \(q=p\) and \(\mathcal O(R)\) is canonical, **every** connected finite étale cover of degree divisible by \(p\) suffices for the free-pole assertion. This also holds if \(R\) contains a canonical divisor. In particular any polar terms of orders divisible by \(p\) above \(p\operatorname{div}\omega\) may be fixed for a nonzero exact regular form.

**Fixed poles.** Let \(\xi_\omega=[\operatorname{pp}(f_0)^{1/p}]\) for any rational primitive \(f_0\) of \(\omega\). Write \(v_{\rm nil}\) for the projection to the nilpotent factor of Frobenius \(F\) on first cohomology. On some connected finite étale cover one can achieve \(\operatorname{pp}(f)=P^q\) exactly if and only if
\[
                   F^{a-1}[P]_{\rm nil}=\xi_\omega.
\]
For nonzero \(\omega\) and fixed \(P\), **at most one** exponent \(a\) works, even allowing separate nonzero scalar multiples of the two data.

**One branch value.** Every such tower has a level with a map to the line branched only at infinity, all poles pure of order \(q\), all different exponents there \(2q+r\), where \(r=1\) for odd \(p\) and \(r=2\) for \(p=2\). The [local fields at these poles](../quotient_geometry/tame_covers/normal_closures_and_fibre_products_at_pure_power_poles.md) need not be Galois.

[Proof](../../Proofs/cartier_and_spin/pure_power_poles_for_primitives_on_an_etale_tower.md)

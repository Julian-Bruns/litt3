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

## Approximation by powers

Write \(b=g-1\) and \(\lambda_X=p\eta(B_1)\) as in the [extension threshold](../sections/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md). The free-pole assertion allows the following additional conditions. Fix effective divisors \(D,Z\), with \(Z\) disjoint from \(D,R\) and the given poles of \(P\), and \(\deg Z<\deg R\).

* At every point over \(D\) require \(f\equiv h^q\bmod\mathfrak m^{q\,\mathrm{mult}(D)}\) for a local meromorphic \(h\) allowed to vary. In particular \(D\) may contain all the poles.
* On \(qZ\) prescribe arbitrary regular jets. All the indicated jets are pulled back to every sheet.

If \(df=\omega\) is prescribed, require \(\omega\) exact and regular, vanishing on \(qD\), and the derivatives of the prescribed jets to agree with \(\omega\bmod qZ\). These data suffice when
\[
           a=1\quad\text{or}\quad (q/p)\deg(D+Z)<\lambda_X .
\]
Here differentiation modulo \(qZ\) is well defined since \(p\mid q\).

If \(df\) is free, the arbitrary jet prescription is possible when
\[
                         q\deg(D+Z)<\lambda_X .
\]
One can then require separability, and even order of vanishing of \(df\) exactly \(q\,\mathrm{mult}(D)\) at every point over \(D\).

**Independent extra jets.** Fix any \(n\). At fixed \(X,q,n\) one cover suffices for all the indicated data. On that same final level, away from \(D,Z,R\) and the given poles, prescribe jets on \(qW\) for any subscheme \(W\) of length at most \(n\), independently even at different sheets of one point. If \(df\) is fixed these jets must again have the correct derivative. This works simultaneously on intermediate curves by [changing the base while preserving the original actions](../sections/changing_the_base_while_preserving_a_finite_etale_action.md).

## Fixed poles and one branch value

**Fixed poles.** Let \(\xi_\omega=[\operatorname{pp}(f_0)^{1/p}]\) for any rational primitive \(f_0\) of \(\omega\). Write \(v_{\rm nil}\) for the projection to the nilpotent factor of Frobenius \(F\) on first cohomology. On some connected finite étale cover one can achieve \(\operatorname{pp}(f)=P^q\) exactly if and only if
\[
                   F^{a-1}[P]_{\rm nil}=\xi_\omega.
\]
For nonzero \(\omega\) and fixed \(P\), **at most one** exponent \(a\) works, even allowing separate nonzero scalar multiples of the two data.

**One branch value.** Every such tower has a level with a map to the line branched only at infinity, all poles pure of order \(q\), all different exponents there \(2q+r\), where \(r=1\) for odd \(p\) and \(r=2\) for \(p=2\). The [local fields at these poles](normal_closures_and_fibre_products_at_pure_power_poles.md) need not be Galois.

[Proof](../../Proofs/primitives/pure_power_poles_for_primitives_on_an_etale_tower.md)

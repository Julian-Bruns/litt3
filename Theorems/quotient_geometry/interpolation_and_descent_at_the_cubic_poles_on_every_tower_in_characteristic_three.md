# Interpolation and descent at the cubic poles on every tower in characteristic three

Over an algebraically closed field of characteristic three let \(f:Y\to\mathbf P^1\) be finite separable, étale over the affine line, with all completions at infinity cyclic cubic of lower jumps \(j_P\ge4\). Use smooth projective connected curves. Such an \(f\) with all jumps four exists [on every hyperbolic étale tower](tame_covers/exact_fourth_powers_and_uniform_break_four_on_every_tower_in_characteristic_three.md).

Work on **any** connected finite étale \(Z\to Y\) and use \(f\) for the composite. Let \(D\) be the reduced pole divisor, \(d=\deg D\), \(b=g_Z-1=\sum_{P\in D}(j_P-2)\).

## Descent on the tower

Let \(Z\to W\to\mathbf P^1\) be any intermediate factorization. Call \(P\in D\) missed if the completion of \(W\) below \(P\) is trivial over the line. For a nonzero regular Cartier-fixed form \(h\) on \(Z\) descending as a rational differential to \(W\),
\[
 \frac{\#\{Q:\operatorname{ord}_Q h\ge2\}}b
 \ \le\ \frac23\left(1-\frac{\sum_{P\ {\rm missed}}(j_P-2)}{b}\right).
\]
Thus equality with \(2/3\) forces \(Z\to W\) étale. The same holds for any single Tango class defined over \(W\) when all \(j_P\equiv1\bmod3\). The field \(W\) need not contain \(k(Y)\).

## Prescribed Laurent coefficients

Assume all \(j_P\equiv1\bmod3\). Write \(k_P=2j_P-4\). At each \(P\in D\) prescribe the Laurent expansion of \(u\) from its simple pole through degree \(\lfloor k_P/3\rfloor\) by requiring
\[
                       \operatorname{ord}_P(f-u^3)\ge k_P+1.
\]
There is one such jet, since \(\operatorname{ord}_P df=k_P\). For any rational function \(u\) on \(Z\) matching them all, let \(V_u\) be its pole divisor away from \(D\). Then
\[
                     3\deg V_u\ge 2b+d.
\]
The equality solutions are in bijection with **all** Tango classes on \(Z\), by \(u\mapsto[(f-u^3)df]\). Equivalently, equality means
\[
             \operatorname{div}(f-u^3)=\sum_{P\in D}(k_P+1)P-3V_u .
\]
For two distinct solutions \(u,v\) their logarithmic difference is regular Cartier-fixed, with divisor
\[
            3\Gamma(u,v)-\sum_{P\in D}(k_P+8)P
\]
where \(\Gamma\) counts coincidences including infinity. Every regular Cartier-fixed form with triple divisor other than zero occurs this way.

In particular for **jump four** one prescribes the coefficients at orders \(-1,0,1\). The extra pole budget is \(5d/3\). The [distinct score](../cartier_and_spin/multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) reaches \(2/3\) on this level exactly when two solutions have \(\Gamma(u,v)-4D\) reduced.

[Proof](../../Proofs/quotient_geometry/interpolation_and_descent_at_the_cubic_poles_on_every_tower_in_characteristic_three.md)

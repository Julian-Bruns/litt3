# Pole reduction and a bounded Frobenius series

Use the weak completion of the algebra with \(Z,1/P,1/F\) adjoined. The usual additive Dwork connection and the quadratic double-cover eigenspace give \(d+\pi\,dA\) and \(d+\tfrac12 db/b\), respectively, so their tensor is the displayed connection. For the additive factor one uses the Dwork splitting function \(\theta(t)=\exp(\pi(t-t^5))\). Replacing the additive character by its inverse interchanges \(\pi\) and \(-\pi\). There are no omitted invariant boundary summands: at each finite wild pole and at infinity the additive character has nontrivial inertia, and at every remaining puncture the quadratic character has nontrivial inertia. The trace formula therefore computes the Euler polynomial on degree-one cohomology. [Dwork splitting and its character trace](https://doi.org/10.1093/imrn/rnaa119).

At a finite pole of \(A\), \(\nabla\) takes a function of pole order \(k>0\) to a differential of pole order \(k+2\). At a finite root of \(F\) it increases the pole order by one, with coefficient \(1/2-k\), which is nonzero in characteristic zero. At infinity a polynomial of degree \(k\ge0\) contributes leading term \(-\pi Z^k dZ\). Thus elimination with rational primitives leaves poles at most two at \(P\), at most one at \(F\), and no polynomial part in the coefficient of \(dZ\). Conversely a rational primitive whose derivative plus connection has only these pole bounds has no finite pole and no polynomial part including constants, so is zero. The remaining differentials are precisely \(Z^i dZ/M\).

For quantitative reduction, pass to an unramified extension splitting the pole divisors, and work in integral local coordinates. At a wild pole use \(t=1/A\), and write \(b=t^{e}v\) with \(v\) a unit. The gauge \(v^{1/2}\), after extracting a unit constant if needed, is integral with integral inverse. The normalized connection is \(d+\big(-\pi/t^2+e/(2t)\big)dt\). Eliminating the high Laurent terms therefore uses products of consecutive values of \(e/2-j\) divided by corresponding powers of \(\pi\), with one extra division by \(\pi\) to solve for the primitive. For \(\ell\) consecutive integers \(j\), the numerator product has valuation at least \(\sum_{n\ge1}\lfloor \ell/5^n\rfloor=(\ell-s_5(\ell))/4\), where \(s_5\) is digit sum. The loss from the product is at most \(s_5(\ell)/4\), and \(\ell\le H\). The same local reduction applies at infinity, with \(e=-\deg b\), eliminating through the constant polynomial term. At a tame pole the unit gauges remove the regular part of \(dA\) and of \(db/b\). The exponential of \(\pi(A-A(\gamma))\) and its inverse have integral local coefficients, by \(v_5(\pi)=1/4\) and the factorial bound. Only one division by \(1/2-j\) per Laurent coefficient is needed, losing at most \(\log_5(2H+1)\).

Convert each local primitive back to the original coordinate and keep its principal part, including the polynomial constant for infinity. The global sum has coefficients with no greater loss, by partial fractions over the unramified splitting field. Its contributions at other points can change only the retained low poles. Reassembling the result over the monic polynomials costs no precision because the roots have pairwise distinct reductions. This proves the stated bound. The bound also extends reduction to the weak completion: the coefficient valuations of rational approximants grow linearly with their pole bounds, so the logarithmic loss preserves overconvergence both for the reduced form and the primitives. The projection annihilates every analytic exact form by continuity from rational forms. Hence the algebraic basis remains a basis after completion.

## Frobenius and truncation

Use \(Z\mapsto Z^5\) on the base, and put
\[
 R_P=\frac{P(Z^5)-P^5}{P^5},\quad
 R_b=\frac{b(Z^5)-b^5}{b^5},\quad
 C=N(Z^5)P^5-N^5P(Z^5).
\]
Then \(R_P,R_b,C\) are divisible by five in the lifted algebra. The horizontal multiplier is the product of \(\sqrt{b(Z^5)/b(Z)}\) and the Dwork exponential of \(\pi(A(Z^5)-A(Z))\). Write the latter as \(\theta(-A)\exp(\pi C/(P^{10}(1+R_P)))\). The resulting pullback of the \(i\)-th basis vector is the rational initial factor \(5Z^{5i+4} dZ/(P^8F^3)\) multiplied by
\[
 \theta(-A)\,(1+R_b)^{-1/2}
 \sum_{j\ge0}\frac{(\pi C)^j}{j!\,P^{10j}}(1+R_P)^{-j-1}.
\]
Expand the last power with binomial index \(k\), the middle power with index \(s\), and \(\theta\) with index \(m\). Before reduction the valuation of a summand is at least \(1+4m/25+j+k+s\). For the splitting series bound, write \(\theta(t)\) as the integral Artin–Hasse exponential on \(\pi t\) times the exponentials removing the terms \(\pi^{5^n}t^{5^n}/5^n\) for \(n\ge2\). The removed factors have valuation per unit degree at least \(1/4-(n+1/4)/5^n\ge4/25\), by the factorial bound. The remaining binomial coefficients are integral and the \(j!\) is covered by \(\pi^j\).

If \(H_0\) bounds the pole orders in the initial factors, the summand has pole order at most \(H_0+m+10j+5k+5s\). Subtract the logarithmic reduction loss from its valuation. This gives an explicit lower bound tending to infinity in the sum of the indices, and thus a finite truncation certificate for any prescribed absolute precision. On the degree-\(621\) model one can take \(H_0=499\).

The [prototype](affine_roquette_rank_one_frobenius.py) reduces over the two pole polynomials. Its [degree-21 control](degree_621_frobenius_determinant.md) agrees with the independently counted traces of Frobenius powers \(2,4,6\) through valuation \(24\) in the \(\pi\)-scale. The degree-\(621\) calculation is described in the [affine application](hyperplane_quotients_detect_isogeny_factors_in_affine_actions.md#exclusion-of-the-degree-621-source).

## Quartic grading and descent to rational \(5\)-adic entries

For the supplied affine model all monomials of \(P\) have degrees divisible by four, and those of \(N,F\) have degrees one modulo four. Choose coefficient lifts preserving these congruences. Let \(\epsilon\in\mathbb Z_5\) satisfy \(\epsilon^2=-1\), and let \(S\) act semilinearly by \(\pi\mapsto\epsilon\pi,\ Z\mapsto\epsilon^{-1}Z\). This preserves the connection. In the horizontal multiplier the exponential and the near-identity square root are \(S\)-invariant, while the factor \(b^2\) is negated. Hence \(S\Phi=-\Phi S\). For row matrix entries \(m_{ij}\) in the basis \(Z^idZ/M\), which has \(S\)-weight \(-i\), this gives
\[
 m_{ij}\in\pi^{j-i+2\bmod4}\mathbb Q_5 .
\]
Write \(r_i=i\bmod4\) and change basis by scaling the \(i\)-th vector by \(\pi^{r_i}\). Dividing the matrix in this basis by \(\epsilon\pi^2\), a square root of five, gives a rational \(5\)-adic matrix of normalized Frobenius. Raw entrywise precision \(\pi^{12}\) gives at least \(5^2\) entrywise precision for this matrix, since the entries are rational and the minimum precision exponent in the \(\pi\)-scale is \(12-3-2=7\).

The same grading applies before reduction. In each of the four \(\pi\)-components a homogeneous polynomial has just one residue class of exponents of \(Z\). The [modular arithmetic](ramified_modular_polynomials.py) stores that component as a polynomial in \(Z^4\) and uses ordinary polynomial division in that variable, with a single shift when the residue of the dividend is smaller than the residue of the divisor. This gives the identical reduction with shorter dense polynomials.

For the affine run with \(\theta\) cutoff \(50\), the combined correction cutoff \(j+k\le8\) and the quadratic cutoff \(s\le8\), the omitted terms reduce to valuation at least \(3\) in the \(5\)-scale. Indeed for \(H\le1562\) the bound on the loss is six, and each omitted term satisfies either \(m\ge51\) or \(j+k+s\ge9\). If \(H>1562\), the upper bound \(499+m+10(j+k+s)\) forces \(m+10(j+k+s)>1063\), and the positive linear bound on the valuation exceeds the logarithmic loss by more than three. The separate finite ring precision has to be checked row by row.

The weighted truncation used for the complete affine matrices keeps \(4m+25(j+k+s)<L\). At \(L=200,225,250\) the same two cases prove absolute errors of valuation at least \(3,4,5\), respectively. The larger cutoffs make the pole bounds for the retained denominators \((84,38),(94,43),(104,48)\) for \(P,F\). The code groups the indices first by \(j+k+s\), avoiding a product of separately truncated series with larger denominators.

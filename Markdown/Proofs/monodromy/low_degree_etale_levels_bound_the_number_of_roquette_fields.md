# Recovering the abscissa by a logarithmic differential

Let \(x,y\) be the two abscissae, normalized so the branch values lie in \(\mathbf P^1(\mathbf F_Q)\). Allow \(b\) omitted values on each side, with \(b=0\) for Roquette curves. On the smooth model of \(F=k(x,y)\) the two pencils have degree \(r=2D/[k(W):F]\le2D\), and \(g=g(F)\le(r-1)^2\) by Castelnuovo–Severi. If \(F\) contains either endpoint field then \(g=1+(Q-b-3)r/4\) by étaleness. This exceeds the genus bound as soon as \(Q>4r+b-5\), which holds in the ranges under consideration. Adjoining an endpoint to \(F\) therefore doubles the field and **\(r\le D\)**.

Each pencil on \(F\) has indices one or two and total ramification \(R=2g-2+2r\). At a point unramified above a branch value of \(x\), every lift to \(W\) has index two over \(F\). Hence \(y\) also takes a branch value there and is unramified. There are at least
\[
                        r(Q+1-b)-2R
\]
such points, since each ramified point costs two sheets.

## Linear bound

Take \(p\ge5\). Put \(U=x^Q-x,\ V=y^Q-y\) and consider on \(F\)
\[
                 \xi=d\log\left(\frac{dy}{dx}\frac{U^2}{V^2}\right).
\]
Separate projectivities over \(\mathbf F_Q\) leave this differential unchanged. Indeed under \(x\mapsto(ax+b')/(cx+d)\), \(U\) acquires the factor \((ad-b'c)/(cx+d)^{Q+1}\) and \(dx\) the same factor with exponent two, so the argument changes by a constant times a \(Q\)-th power.

Every point just counted is a zero. Move both images to zero and write \(x=t,\ y=at+ct^2+\cdots\) with \(a\ne0\). The argument of the logarithm is \(a^{-1}+O(t^2)\). Any poles are simple, confined to ramification of either pencil or fibres over the omitted values. Indeed away from these, either both coordinates are marked and unramified or neither is rational over \(\mathbf F_Q\). If \(\xi\ne0\), counting zeros and poles gives
\[
 r(Q+1-3b)\le2g-2+4R=10g-10+8r\le 10r^2-12r.
\]
Thus \(Q>10D+3b-13\) forces \(\xi=0\).

Now the order of its logarithm's argument is divisible by \(p\) everywhere. Move both coordinates to finite values at the point. If only \(x\) is rational over \(\mathbf F_Q\), then \(e_y=1\) and the order is \(1+e_x\), impossible. Likewise for \(y\) alone. If both are rational the order is \(e_x-e_y\), forcing equality, and elsewhere both indices are one. Thus the **full** rational sublines have equal pullback divisors and the two differents agree. The [marked-pencil theorem](../../Theorems/partners/ramification_and_marked_fibres_recover_a_separating_pencil.md) applies with form \(X^Q Y-XY^Q\) and different multiplicities at most one. Hence \(k(x)=k(y)\).

## Quadratic bound in odd characteristic

For \(Q\ge4D^2+4b\), suppose \(r\ge2\). The [count for two pencils](low_degree_positive_genus_roquette_quotients_are_galois.md#counting-rational-pairs) applies with \(h=b\) by the matching just proved. Thus
\[
                 Q+1\le2(r-1)\sqrt Q+4r+2b .
\]
At \(Q=4r^2\) the left side exceeds the first two terms by one, and thereafter the gap increases with derivative greater than \(1/2\). This excludes the stated range.

## Consequences of uniqueness

For \(r=1\) the two endpoint fields are quadratic over one rational field. Their branch sets agree by étaleness of \(W\) over both, so they are the same quadratic subfield.

On the geometric Galois closure over \(Y\), its group \(G\) acts on the embedded Roquette fields. If the uniqueness bound with \(sD\) holds, \(G\) preserves the given field. The kernel of its action there has order dividing \(sD\), and the image has order dividing \(2Q(Q^2-1)\), coprime to \(a_Q\) in characteristic five. The equality \(|G|(g(Y)-1)=sD a_Q\) forces \(a_Q\mid g(Y)-1\), by comparing valuations at its prime factors.

For a genus-two \(Y\) the closure itself is a smooth connected étale level of \(R_Q\), Galois over \(Y\). Its Roquette abscissa has degree \(2sD\), so the [Galois-leg gonality bound](../../Theorems/partners/hyperelliptic_etale_covers_recover_their_roquette_endpoint.md) gives \(2sD>1+a_Q/2\).

Finally, for the atlas \(R_Q\to\mathcal T\), each connected component of \(R_Q\times_{\mathcal T} R_Q\) is finite étale over both copies of \(R_Q\), of degree at most \(d\). Since the generic inertia of the effective orbicurve is trivial, the function fields of these components are the composita of the conjugate endpoint fields over the coarse base. The linear uniqueness makes every conjugate coincide with the original field. Thus the finite separable extension over the coarse base is Galois.

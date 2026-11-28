# Bielliptic double covers of hyperelliptic curves in the Bolza class

Work over \(\overline{\mathbf F}_5\). Write \(B:y^2=x^6-1\) for Bolza and \(E:v^2=t^3-1\), with the elliptic quotient \(b:B\to E,\ (x,y)\mapsto(x^2,y)\). Let \(X\) be hyperelliptic of genus at least four with \(\operatorname{Hom}(JX,JB)=0\). It has a **bielliptic** connected finite étale double \(C\to X\) admitting a finite étale map \(C\to B\) if and only if it has the following presentation. Choose a separable isogeny \(\mu:E_1\to E\), and form
\[
 C_\mu=\{(P,T)\in B\times E_1:\ b(P)=[2]\mu(T)\},\qquad
 X_\mu=C_\mu/\langle(P,T)\mapsto(\iota_B P,-T)\rangle .
\]
Then \(X\simeq X_\mu\). Conversely every such \(\mu\) gives an actual common source, whether or not its quotient has the stated Jacobian disjointness. If \(\deg\mu=r\), the degrees to \(X_\mu,B\) are \(2,4r\) and \(g(X_\mu)=2r+1\). In particular **no even-genus \(X\) under the hypotheses has such a span**. This excludes every bielliptic étale double of the ordinary genus-62 Roquette companion as a common source with Bolza.

All the quotients \(X_\mu\) map finite étale of degree \(r\) to the same ordinary genus-three curve
\[
 X_1:\quad w^2=s(s^3-1)(s^3-2).
\]
The map on hyperelliptic lines is induced by \(\mu\) on the quotients by inversion. Every geometrically connected étale double of a hyperelliptic curve comes from a partition of its branch points into two nonempty even subsets. For the ordinary genus-62 endpoint any double common witness must have at least six points in each part.

There is also a characteristic-independent reduction in characteristic at least five. For a hyperelliptic \(X\) as above, Jacobian-orthogonal to an arbitrary genus-two target \(Y\), if such a bielliptic double exists, \(X\) maps finite étale to a curve \(X_*\) of genus \(3,4,5\) or \(7\) with \(\operatorname{Hom}(JX_*,JY)=0\). That smaller curve has an étale double mapping étale to \(Y\) in degree at most twelve. [Proof](../../Proofs/quotient_geometry/bielliptic_double_covers_of_hyperelliptic_curves_in_the_bolza_class.md).

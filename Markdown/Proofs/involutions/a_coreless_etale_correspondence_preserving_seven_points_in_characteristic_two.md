# Proof by two different intermediate lines on each Klein quartic

[Statement](../../Theorems/involutions/a_coreless_etale_correspondence_preserving_seven_points_in_characteristic_two.md). Write \(B_1,B_2\) for two Klein quartics. On each choose a [plane of coordinates](maximality_of_the_klein_quotient_for_its_seventh_differential.md) and its \(S_4\)-quotient \(j_i\). Take the normalized product
\[
                          W:\quad j_2=\omega j_1
\]
with \(\omega\) a nontrivial cube root of unity. The two \(S_4\)-extensions of \(k(j_1)\) have distinct quadratic classes, \(1/j_1\) and \(\omega^{-1}/j_1\), by the simple pole. Every nontrivial quotient of \(S_4\) has a quotient of order two, so they are disjoint. Thus \(W\) is connected with group \(S_4\times S_4\) over the line. Its maps of degree 24 to the two quartics are étale by equality of the completed fields. This gives genus 49.

## The seven quadratic characters

On one copy of \(B\), for each plane \(P\) take
\[
                        \chi_P=[\omega/j_P].
\]
This gives a nonzero étale quadratic character by local splitting at zero and uniqueness of the quadratic subfield of \(B/j_P\). The seven characters are distinct. Indeed the group \(\mathrm{GL}_3(\mathbf F_2)\) permutes them equivariantly and doubly transitively on indices. They cannot all coincide since the group has no fixed vector on \(H^1_{\rm et}(B,\mathbf F_2)\). By Artin–Schreier duality this is dual to the Cartier-fixed space, which is the three-dimensional representation of the linear coordinates by the [canonical model](a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md). Projective transformations here act by their actual prime-field matrices since the coordinate forms are fixed by Cartier. Thus these are all seven nonzero characters.

For the selected plane on \(B_i\), the kernel of pullback of quadratic characters to \(W\) is exactly its character line. Indeed \(W/B_i\) is Galois of group \(S_4\), and the other side contributes the indicated character since \([1/j_i]=0\) and \(\omega+\omega^{-1}=1\).

Now choose on each \(B_i\) a **different** plane \(P_i'\), with coordinates \(t_i'\) and \(j_i'\). On \(W\) the two classes \(\chi_{P_i'}\) are independent. Each survives. The factor acting on \(B_1\) fixes the second class and moves the first, since the orbit of the latter before restriction has size six and each fibre of restriction has size at most two.

## The two legs

Adjoin both independent roots on \(W\). The resulting connected étale four-group cover \(Z\) has genus 193. In the rational field of \(t_i'\), writing \(L=t_i'^2+t_i'\), one has
\[
               [\omega/j_i']=[\omega(L+1+1/L+1/L^2)]
                             =[t_i'+1/L].
\]
Thus the two roots, adjusted by Artin–Schreier differences, give maps to \(C\) with parameters \(t_i'\). The degree over each parameter line is \(4\cdot24\cdot4=384\), so the maps are étale by separability and the genus formula. The equality of seventh differentials follows on each quartic by independence of the chosen plane and across \(W\) by the scaling of \(j\). On \(C\) the zeros are precisely the seven stated points with multiplicity two. Indeed above \(j=0\) the three points have index four and different six by the two weak quadratic steps, and above infinity the four points have tame index three.

It remains to check the **actual endpoint fields**. Their intersection lies in \(k(W)\), since they lie in the two independent quadratic extensions of that field. Their individual intersections with \(k(W)\) are exactly \(k(t_i')\) by nontriviality of the characters. Hence a common function belongs to both quartic fields and therefore to \(k(j_1)=k(j_2)\).

On each quartic the intersection \(k(t_i')\cap k(j_i)\) is the full group quotient field \(k(R_i)\). In fact the pointwise stabilizer of the new plane moves the old one. In a basis of the new plane and a third coordinate, it adds any element of that plane to the third coordinate, so it fixes no other plane setwise. Together with the stabilizer of the old plane it therefore generates the full group by maximality of a point stabilizer in a doubly transitive action. Finally \(k(R_1)\cap k(R_2)=k\) by [maximality of the Klein quotient](maximality_of_the_klein_quotient_for_its_seventh_differential.md).

## Consequences in characteristic two

For the first consequence, let \(S_C\subset C(k)\) be the seven-point clump of double zeros of \(\eta=(dj)^7/j^{10}\) over \(\mathbf P^1(\mathbf F_4)\). At each \(P\in S_C\), choosing a uniformizer \(u_P\) and rescaling \(u_P\mapsto\lambda u_P\) (using \(\gcd(9,2)=1\) and \(k=\overline{\mathbf F}_2\)) normalizes the leading expansion to \(\eta=(u_P^2+O(u_P^3))(du_P)^7\). Setting \(v_P=u_P\), for every \(z\in S_Z\) with \(g^*u_{g(z)}\equiv c_z f^*u_{f(z)}\pmod{(f^*u_{f(z)})^2}\), comparing leading terms of \(g^*\eta=f^*\eta\) forces \(c_z^9=1\). Because \(9\mid(2^6-1)=63\), every \(c_z\) lies in \(\mathbf F_{64}^\times\). Applying the [parametric wild Artin–Schreier clump families](../../Theorems/partners/parametric_wild_clump_families_of_coreless_spans.md) with \(q_0=64\) and \(X=Y=C\) produces for every \(d\ge1\) a smooth \(d\)-parameter coreless bi-étale self-span of exact moduli dimension \(d\) and genus \(1+64^d(2-1+7)-7=8\cdot 64^d-6\) preserving a matched \(7\)-point clump on every geometric fibre.

For the second consequence, recall that ordinary genus-two curves \(X_{a,b,c}:y^2+y=a/x+b/(x+1)+cx\) over \(\overline{\mathbf F}_2\) are classified up to isomorphism by the unordered triple \(\{a,b,c\}\) ([ordinary genus-two recognition](../../Theorems/involutions/two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md)). For \(X=X_{\omega,\omega,1}\), we have \(X^{(2)}=X_{\omega^2,\omega^2,1}\not\cong_{\overline{\mathbf F}_2}X\) and \(X^{(4)}=X\), so \(d_0(X)=2\). Taking \(d=\omega\) (\(d^2+d=1\)), the \(2\)-primary subspaces of [prime moves among ordinary genus-two curves](../../Theorems/involutions/ordinary_genus_two_prime_moves_have_components_of_size_at_most_nine.md) satisfy
\[
  W(1,1) = W(\omega,1) = W(\omega^2,1) = \langle 1,\omega^2\rangle_{\mathbf F_2} = \mathbf F_4,
\]
so \(C=X_{1,1,1}\), \(X\), and \(X^{(2)}\) share one genus-three curve by finite étale double covers; thus \(X\sim X^{(2)}\) and \(d_{\mathrm{comm}}(X)=1<2=d_0(X)\). Since \(C\) carries the coreless self-span above, the [coreless dichotomy](../../Theorems/towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) places this common-cover class in the infinite alternative, giving infinitely many coreless bi-étale spans \(X\leftarrow Z\to X^{(2)}\).

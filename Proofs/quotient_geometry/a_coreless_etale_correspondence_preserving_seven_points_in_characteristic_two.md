# Proof by two different intermediate lines on each Klein quartic

[Statement](../../Theorems/quotient_geometry/a_coreless_etale_correspondence_preserving_seven_points_in_characteristic_two.md). Write \(B_1,B_2\) for two Klein quartics. On each choose a [plane of coordinates](maximality_of_the_klein_quotient_for_its_seventh_differential.md) and its \(S_4\)-quotient \(j_i\). Take the normalized product
\[
                          W:\quad j_2=\omega j_1
\]
with \(\omega\) a nontrivial cube root of unity. The two \(S_4\)-extensions of \(k(j_1)\) have distinct quadratic classes, \(1/j_1\) and \(\omega^{-1}/j_1\), by the simple pole. Every nontrivial quotient of \(S_4\) has a quotient of order two, so they are disjoint. Thus \(W\) is connected with group \(S_4\times S_4\) over the line. Its maps of degree 24 to the two quartics are étale by equality of the completed fields. This gives genus 49.

## The seven quadratic characters

On one copy of \(B\), for each plane \(P\) take
\[
                        \chi_P=[\omega/j_P].
\]
This gives a nonzero étale quadratic character by local splitting at zero and uniqueness of the quadratic subfield of \(B/j_P\). The seven characters are distinct. Indeed the group \(\mathrm{GL}_3(\mathbf F_2)\) permutes them equivariantly and doubly transitively on indices. They cannot all coincide since the group has no fixed vector on \(H^1_{\rm et}(B,\mathbf F_2)\). By Artin–Schreier duality this is dual to the Cartier-fixed space, which is the three-dimensional representation of the linear coordinates by the [canonical model](../cartier_and_spin/a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md). Projective transformations here act by their actual prime-field matrices since the coordinate forms are fixed by Cartier. Thus these are all seven nonzero characters.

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

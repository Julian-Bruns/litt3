# Proof by moving one branch point at a time

[Statement](../../Theorems/jacobians/ordinary_partitions_of_hyperelliptic_branch_points_in_characteristic_three.md). The degree bound on the interpolation polynomial gives \(3d(D)+1\ge |D|\). Its coefficient space has dimension \(2d+2\), using the cubed coefficients as parameters, so \(d(D)\le\lfloor |D|/2\rfloor\). These give both bounds on \(c(D)\). The definition is independent of the chart since in degree \(3d+1\) the forms are sums of cubes times linear forms.

## The two interpolation degrees

Consider the kernel bundle of the map on the projective line
\[
        \mathcal O^2\longrightarrow\bigoplus_{P\in D} k_P,
            \qquad (u,v)\longmapsto (u(P)+P^{1/3}v(P))_P .
\]
It has degree \(-|D|\). Its first twist with a section is \(d=d(D)\), by taking cube roots of the equations. Hence its splitting is \(\mathcal O(-d)\oplus\mathcal O(d-|D|)\). In particular when \(c(D)>0\) the minimal polynomial is unique up to scaling.

For \(|D|=2k>0\) write \(f=\prod_{P\in D}(x-P)\). On the double line \(y^2=f\), regular differentials are \(L\,dx/y\), \(\deg L\le k-2\). They are killed by Cartier exactly when \(Lf\) has only degrees zero and one modulo three, by extracting the cube \(1/y^3\). These are exactly the interpolation polynomials of degree at most \(3(k-1)+1\). The space of sections of the twist by \(k-1\) above has dimension \(k-d\), so \(a=k-d=c(D)/2\).

## The moves

Adding a point cannot lower \(d\), and raises it by at most one since one can multiply the polynomial by the cube of a linear factor. Hence every move changes **each** of the two \(c\)'s by one in absolute value. They have the same parity. This gives the lower bound on distance.

Suppose \(c(D)>0\), and let \(P_D\) be the minimal polynomial. Removing a point lowers \(c(D)\) unless the point has multiplicity at least three in \(P_D\). Indeed if \(d\) decreases, multiply a new minimum by the missing linear factor cubed and use uniqueness. Conversely a triple factor can be removed. Adding an outside point lowers \(c(D)\) exactly when it is not a zero of \(P_D\). If \(h=|D|\), the number of exceptions among removals is at most
\[
           (3d+1-h)/2=(h+2-3c(D))/4 .
\]
For additions the bound is \(3d+1-h=(h+2-3c(D))/2\).

If the two \(c\)'s differ, remove a nonexceptional point from the side with larger \(c\). The maximum falls by one since the initial difference was at least two. If they agree and are positive, move from the side of larger cardinality \(h\) (either side for a tie). The total number of forbidden points on this side is at most
\[
               (h-1)/4+(h-1)/2<h .
\]
Thus one can lower both at once. This proves the distance formula.

Starting with \(S,\varnothing\), the maximum is \(2a(X)\). At most this many transfers from \(S\) are needed before the other part first becomes ordinary simultaneously with it. In fact every move can be made in this direction. We have \(2a(X)\le (2g+4)/3\le g+1\). The donating side stays at least as large in cardinality, and its \(c\) stays at least as large by the rule for ties. This produces the smallest possible ordinary part. To enlarge the smaller part by two, first move any one point into it. Both \(c\)'s become one. The donating side is still at least as large if the two original sizes differed by at least two. Apply the tie rule again. Complementation gives all remaining sizes, and the distance bound gives necessity.

## Characters and twists

Write \(W_D=\sum_{P\in D}W_P\). For even \(I\), set \(T_I=\mathcal O_X(W_I)H^{-|I|/2}\). These give the two-torsion, with exactly complementary sets identified. Indeed \(2W_P\) is a fibre, \(W_S\) is the divisor of the square root of the branch form as a section of \(H^{g+1}\), and for a nonempty proper even subset the double adjoining the square root of its branch polynomial is connected by independence of the two square classes on the line. It is étale by evenness on \(X\). Counting gives all two-torsion. The involution sends \(A\) to \(H^m A^{-1}\). Comparing with a power of \(\mathcal O_X(W_P)\) therefore gives the stated representation using a subset of parity \(m\).

On the connected double the anti-invariant part of first coherent cohomology under its deck involution is \(H^1(X,T_I)\). The two independent sign changes decompose it as the sum from the two complementary double lines, compatibly with Frobenius. Indeed invariant cohomology is cohomology of the quotient by averaging, and the quotient by both sign changes has genus zero. This proves the ordinary character criterion. For empty \(I\) it holds by definition.

Twisting by \(T_I\) changes \(D\) to \(D\triangle I\). For a set \(J\) of parity \(m\), the line \(H^{(m-|J|)/2}(W_J)\) is effective precisely when \(m\ge \min(|J|,|S\setminus J|)\). In fact the two summands of the direct image of \(\mathcal O_X(W_J)\) are \(\mathcal O\) and \(\mathcal O(|J|-g-1)\), by separating the invariant functions from the multiples of \(y\). It follows that the smallest degree in this parity allowing an ordinary twist is the distance above. This distance is at most \((2b+6)/3\) and has parity \(m\), so cannot exceed \(m\) when \(m>2b/3\).

Finally take \(A=K_X N^{-2}\) in \(0\to N\to B_1\to NA\to0\). Its degree is \(2b-2l>2b/3\), and \(A^2=H^{2b-2l}\) by hypothesis. Apply [ordinary character lifting](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) to \(B_1 N^{-1}\), then tensor back. The two possible degree bounds are \(3^g\) for the trivial character and \(2\cdot 3^{g-1}\) otherwise. For an exact differential representing \(N\), the residual degree is \(2b-3l\), which proves the final assertion.

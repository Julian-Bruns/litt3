# Ordinary partitions of hyperelliptic branch points in characteristic three

Let \(X\) be hyperelliptic of genus \(g\ge2\) in characteristic three over an algebraically closed field, with branch set \(S\) of size \(2g+2\). Write \(H\) for the degree-two line of the pencil, \(a(X)=\dim\ker\mathcal C\) on regular differentials and \(b=g-1\).

Call a partition **ordinary** if both parts are even and the double lines they define are ordinary. Allow the empty part, with no ordinariness condition on that part.

* There is an ordinary partition into \(2k\) and \(2(g+1-k)\) points exactly when
  \[
                 a(X)\le k\le g+1-a(X).
  \]
* For a nonempty proper even part \(I\) the corresponding connected étale double of \(X\) has ordinary Prym exactly when the partition is ordinary. Such a double always exists.

## Nearest ordinary partition

Choose a chart with \(S\) finite. For any \(D\subset S\) let \(d(D)\) be the least \(d\ge0\) such that a nonzero polynomial
\[
                        U(x)^3+x V(x)^3,\qquad
                   \deg U,\deg V\le d
\]
vanishes on \(D\). Put \(c(D)=|D|-2d(D)\). Then
\[
  0\le c(D)\le (|D|+2)/3.
\]
For a nonempty even set, \(c(D)\) is twice the \(a\)-number of its double line. The minimum number of points that must change sides to make \(D,S\setminus D\) ordinary is
\[
       \boxed{\quad\max\{c(D),c(S\setminus D)\}.\quad}
\]
The proof gives a greedy algorithm using only linear algebra.

## Ordinary twists of invariant lines

For any line \(A\) fixed up to isomorphism by the hyperelliptic involution, put \(m=\deg A\). Equivalently \(A^2=H^m\). Write
\[
        A=H^{(m-|D|)/2}\Big(\sum_{P\in D}W_P\Big)
\]
where \(W_P\) is the ramification point over \(P\). The set \(D\) is determined up to complementation.

There is an [ordinary character](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) \(T\) with \(T^2=1\) and \(H^0(X,AT)\ne0\) exactly when
\[
                  m\ge \max\{c(D),c(S\setminus D)\}.
\]
In particular this holds for **every invariant line of degree strictly above \(2b/3\)**. Here the trivial character counts only if \(X\) is ordinary.

## Improving exact differentials

For the rank-two [bundle of locally exact forms](../../Definitions/theta_cartier.md) \(B_1\), let \(N\subset B_1\) be a saturated line of degree \(l<2b/3\). If \(N^4=H^{2l}\), there is a connected finite étale \(v:Y\to X\) with a line in \(v^*B_1\) of degree **strictly greater than** \(l\deg v\). The degree can be taken at most \(3^g\), using at most one double and an elementary abelian three-cover. In particular this applies to any invariant \(N\).

Thus no positive [exact-form defect](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md) realized by such a line on a hyperelliptic level can be a minimum on the entire tower. The new source and line need not satisfy the hypotheses again.

[Proof](../../Proofs/jacobians/ordinary_partitions_of_hyperelliptic_branch_points_in_characteristic_three.md)

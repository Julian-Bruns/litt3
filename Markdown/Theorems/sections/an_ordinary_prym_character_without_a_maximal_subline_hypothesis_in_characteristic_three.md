# Ordinary characters and strict improvement from a double in characteristic three

Let \(X\) be a smooth projective connected curve of genus \(b+1\ge2\) over an algebraically closed field of characteristic three. One can always take \(\rho=0\). If \(X\) admits a degree 2 approximate cover (not unramified) \(X\to U\) with \(2r\) branch points, take
\[
                        \rho=\min\{r/b,1/3\}.
\]
In particular \(\rho=1/3\) for every hyperelliptic curve, and whenever \(r\ge g_U-1\).

There is one connected finite étale \(u:Y\to X\) and an [ordinary character](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) \(T\) on \(Y\) with
\[
            H^0(Y,u^*A\otimes T)\ne0
          \quad\text{for every line }A\text{ of degree }>
                                   (3-\rho)b/4 .
\]
One may take \(u\) of two-power degree and \(T\) of order dividing \(4\ell\) for any sufficiently large prime \(\ell\). The threshold \(2b/3\) for \(\rho=1/3\) cannot be lowered on a curve carrying a Tango class.

* **One connected solvable Galois cover of \(X\)** makes every rank-two bundle with a degree-zero subline and degree strictly above \((3-\rho)b/4\) contain a positive line. If all line quotients are positive, one also obtains global generation and zero pullback on first cohomology, simultaneously. The same cover can be chosen to separate jets of any fixed bounded length upstairs.
* With \(B_X=F_*\mathcal O_X/\mathcal O_X\) for absolute Frobenius, every saturated subline \(N\subset B_X\) of degree \(t<(5+\rho)b/8\) can be strictly improved in normalized degree after finite étale pullback. Thus an [exact-form defect](../tango/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md) on \(X\) strictly above \((1-3\rho)/8\) cannot minimize the defect on the tower.

In particular, on **every** tower some \(B_1\) has a subline of degree strictly greater than \((g-1)/2\) at that level.

For \(\rho=1/3\) this improves **every positive defect on \(X\)**. For some invariant lines on a hyperelliptic curve a [much smaller cover](../tango/ordinary_partitions_of_hyperelliptic_branch_points_in_characteristic_three.md#improving-exact-differentials) suffices. For arbitrary higher levels the unconditional choice remains \(\rho=0\), ruling out an attained minimum above \(1/8\). The argument gives no bound on an unattained infimum.

## Trading the threshold for a maximal line

For an integer \(0\le a\le\min(b,r)\) in the double construction, or \(a=0\) on any curve, there is a connected degree-four étale \(C\to X\) with a double \(C\to Z\) branched at \(8a\) points. Write \(T_C\) for the largest subline degree of \(B_C\) and \(\nu_C\in\{0,1\}\) for the dimension of the locus of those lines in the Picard variety.

If \(T_C+\nu_C\le 3b-a\), the assertions about ordinary characters, positive lines and strict improvement hold with \(\rho=a/b\), even above \(1/3\). Otherwise \(C\) already carries a subline of degree at least \(3b-a\), with a positive-dimensional family of maximal line classes in case of equality.

In particular, on a hyperelliptic curve with \(3\mid b\), take \(a=b/3+1\). Either one ordinary character detects **every** line of degree at least \(2b/3\), or this \(C\) has a Tango class or a one-dimensional family of maximal line classes of degree \(8b/3-1\).

[Proof](../../Proofs/sections/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md)

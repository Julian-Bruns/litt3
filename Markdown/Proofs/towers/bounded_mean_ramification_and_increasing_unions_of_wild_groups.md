# Proof by integer upper breaks

[Statement](../../Theorems/towers/bounded_mean_ramification_and_increasing_unions_of_wild_groups.md)

Set \(P=\bigcup P_n\) and \(L_j=\{\sigma\in P:\sigma z\equiv z\bmod z^{j+1}\}\). The finite jet assumption says each \([P:L_j]\) is finite. Suppose \(|P_n|\to\infty\). For any fixed \(h\), eventually the first \(h\) lower indices of \(P_n\) agree with those of \(P\). Thus
\[
 \phi(h)=\sum_{j=1}^h\frac1{[P:L_j]}
        =\lim_n\frac{\sum_{j=1}^h(|P_{n,j}|-1)}{|P_n|}
        \le\liminf_n\frac{\epsilon_n}{|P_n|}.
\]
This strictly increasing function of the positive integers is bounded, so it takes integer values only through some fixed index \(h_0\).

Every nonzero homomorphism \(P\to\mathbf F_p\) factoring through a finite jet kills \(L_{h_0+1}\). Indeed, if \(j\) is the last index where the restriction is nonzero, its complex character on all sufficiently large \(P_n\) has [integral Swan conductor](ramification_constraints.md#break-differences) \(\phi(j)\). Choose a single \(P_n\) surjecting onto \(P/L_{h_0+1}\). It surjects onto every finite jet image, since a proper subgroup of a finite \(p\)-group lies in the kernel of a nonzero homomorphism to \(\mathbf F_p\). Jets separate elements, so the finite group \(P_n\) is all of \(P\), a contradiction.

For the affine formula, \(DK\) is integral. At a break \(b\le h\), put \(p^s=[P_n:P_{n,b+1}]\). [Swan divisibility](../../Theorems/towers/ramification_constraints.md) gives
\[
              p^{\lceil s/2\rceil}\mid D(K+b)
\]
because \(p^s\mid |P_n|\). The right side is nonzero unless \(K=-b\). Use the last break through \(h\), or the trivial quotient if there is none. For the trivial quotient use \(D(K+1)\ne0\) in the nonexceptional case. Boundedness along the indicated subsequence suffices by monotonicity.

If some fixed jet image is unbounded, take the least such break \(b\), using quotients by \(L_{b+1}\). The divisibility forces \(K=-b\). By minimality \(L_b\) has finite index. Any *fixed* later break would contradict the divisibility, as its quotient maps onto the unbounded jet image. If some element had a later break, that same break would persist on all larger levels. Thus \(L_{b+1}=1\). The coefficient of \(z^{b+1}\) embeds \(L_b\) in the additive group of the residue field and is unchanged by conjugation by a series tangent to the identity.

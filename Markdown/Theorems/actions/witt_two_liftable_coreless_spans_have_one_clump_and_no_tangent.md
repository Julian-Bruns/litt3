# Deciding second-Witt lifts of coreless common covers

Let \(X\xleftarrow{f}C\xrightarrow{h}Y\) be a coreless common cover of smooth connected projective hyperbolic curves over \(k=\overline{\mathbf F}_p\). We test a marked lift of **both maps on the same source** to \(W_2(k)\).

## The matched divisor

A lift requires a nonempty finite matched set \(S_C=f^{-1}S_X=h^{-1}S_Y\), necessarily unique. For \(q=p^m\), \(m\ge1\), the same \(n\) must work on both endpoints \(Z\), with
\[
 (n+1)S_Z\sim(q-1)K_Z,\qquad
 \begin{cases}
 n=1 & q\ge4,\\
 n=1\text{ or }2 & q=3,\\
 n=2j-1,\ j\ge1 & q=2.
 \end{cases}
\]
The ratio \(|S_Z|/(g(Z)-1)\) fixes \(q,n\). For \(n=1\) it is \(q-1\). Take a rational section \(\alpha_Z\) of \(\omega_Z^{1-q}\) with divisor \(-(n+1)S_Z\). The two pullbacks agree up to a constant.

## The remaining test

Given these data the following tests are necessary and sufficient. Use either endpoint.

* For \(m>1\), take the simple principal parts of \(T_Z^q\) whose derivatives in horizontal frames have the double-pole coefficients of \(\alpha_Z\). Write \(\beta_Z\in H^1(T_Z^q)\) for their boundary. A lift exists exactly when
\[
                   \beta_Z\notin F^{m*}H^1(T_Z).
\]
* For \(m=1\), the twisted Cartier operator sends \(\alpha_Z\) to a constant in \(T_Z\otimes\omega_Z=\mathcal O_Z\). This constant must be nonzero. That suffices unless \(q=2,\ j>1\). In this last case also require the group of returns at one mark on \(n\)-jets to have odd order. A return follows the étale identifications of the completed discs around a closed path in the matched set.

Except for \(q=2,\ j>1\), **exactly one** of a second-Witt lift and a nonzero marked tangent exists once the divisor conditions hold. In the lift case every Witt length has at most one lift up to unique marked isomorphism. In the exceptional lift case, let \(d\) be the order of the return group on \(n\)-jets. It divides \(2j+1\), and the tangent dimension is the number of multiples of \(d\) in \([2,j]\).

On a clumpless common cover **in every characteristic** the completed marked deformation ring over \(W(k)\) is \(k\). In particular Bolza and \(R_{125}\) have a common cover exactly if they have one with this absolute completed deformation ring. If they do, infinitely many distinct jointly minimal common covers have this property. This uses a change of source via the clumpless Bolza construction. It imposes no lifting hypothesis on the initially given source.

[Proof](../../Proofs/actions/witt_two_liftable_coreless_spans_have_one_clump_and_no_tangent.md)

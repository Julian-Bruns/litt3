# Additive equations and the partition of a Hermitian fibre

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic \(p>0\). Fix \(q=p^e>2,\ L^{q-2}=K_X\), and a section \(s\) of \(L\) with simple zeros \(D\). Put
\[
        V_s=\{t\in H^0(L):s\,dt-t\,ds=t^q\}.
\]
This is a finite \(\mathbf F_q\)-space. Call a line in it **good** if at every point of \(D\) its section either is nonzero or vanishes to order at least \(q+1\). For \(q=p\) this just excludes simple zeros there.

## Detecting an étale map

For a two-dimensional \(\mathbf F_q\)-subspace \(A=\langle t,u\rangle\subset V_s\) the following are equivalent.

* Every line of \(A\) is good.
* The zero divisors of the \(q+1\) lines are \((q+1)D_i\), where the \(D_i\) partition \(D\) into equal parts.
* \(W(t,u)=t\,du-u\,dt=c\,s^q\) for a nonzero constant \(c\), and \(s,t,u\) have no common zero.

Then \(f=s/t,\ y=u/t\) give a **finite étale map on \(X\) itself** to
\[
                         y^q-y=c f^{q+1}.
\]
Conversely every finite étale map to the Hermitian curve supplies such data. Thus finding this two-dimensional space on some étale level over \(Y\) is equivalent to a common finite étale cover. For \(q=4\) this is the class of \(y^2+y=x^5\).

If only the Wronskian equation holds, the map is separable with different divisor exactly \((q-2)B\), where \(B\subset D\) consists of the common zeros. Such points are precisely where the evaluation on \(A\) is identically zero.

Every line of \(V_s\) belongs to **at most one** such subspace, even in the union over finite étale levels with \(s\) pulled back. If a partner for \(t\) exists there, one exists after a Galois étale step of degree dividing \(q\). In particular no space of dimension greater than two has all its lines good.

The [two Gauss steps](two_gauss_steps_and_the_local_scalar_for_hermitian_covers.md) give **one line with divisor \((q+1)D_0\)** on every tower in characteristic two, for \(q=3\) on every tower in characteristic three, and on any tower with a Tango structure. This leaves the other lines to find.

## Evaluation at the marks

If \(V_s\ne0\), choose parameters at \(D\) with \(s^{q-2}=d(z^{q-1})\). The coefficients of \(z^{-1}\) in \(t/s\) embed \(V_s\) into \(\mathbf F_q^D\). Its image satisfies
\[
           \sum_{P\in D}v_{1,P}\cdots v_{q-1,P}=0
                     \qquad(v_1,\ldots,v_{q-1}\text{ in the image}).
\]
In particular every word has weight divisible by \(p\). For \(q=4\) the space is Hermitian self-orthogonal. Pullback repeats the coordinates, and taking deck invariants at a Galois level recovers the space below.

[Proof](../../Proofs/cartier_and_spin/additive_equations_and_the_partition_of_a_hermitian_fibre.md)

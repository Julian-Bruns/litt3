# The full fibre of Roquette phases and a linear descent test

Let \(q\ge5\) be a power of an odd prime \(p\), over an algebraically closed field \(k\). Let \(Y\leftarrow W\to R_q:y^2=x^q-x\) be finite étale maps of smooth projective connected curves. Suppose the pullbacks of a reduced divisor \(D\) on \(Y\) and infinity on \(R_q\) agree. Take the connected Galois closure \(Z\to Y\) of the left leg, with group \(G\). Use \(x,y\) for the functions on \(Z\).

## Descent and changes of source

The character of \(G\) on \(k\,dy\) has order exactly that of \(K_Y(-(q-3)D)\). This order is prime to \(p\), divides \([W:Y]\), and the corresponding cyclic étale cover of \(Y\) is intermediate in \(W\to Y\). Pass to it if necessary and pull up the marking. Thus assume \(dy=\alpha\) comes from \(Y\).

Let \(Y'\) and \(W_0\) have fields \(k(Y)(y)\) and \(k(Y)(y,x)\). The latter gives both actual étale legs. The step \(W_0\to Y'\) is a torsor under a subgroup \(V\subset\mathbf F_q\) of translations of \(x\). Write \(n=[Y':Y]\), and \(y_i\) for the \(n\) distinct conjugates of \(y\). Choose a corresponding conjugate \(x_i\) for each. With \(P(T)=\prod_i(T-y_i)\) one has
\[
             d_Y P+\alpha\partial_T P=0,\qquad
             d e_j(y)=(n-j+1)e_{j-1}(y)\alpha
\]
for the elementary symmetric functions, with \(e_0=1\).

## Linear combinations

At each \(P\in D\) use the [polar coordinate](finite_phase_residue_criterion_for_roquette_covers.md) \(u=b/t+c\) of \(\alpha\). For **every** \(Q\in Z\) above \(P\),
\[
 y_i=z_i(Q)u^q-u^{2-q}/2+O(t^q),\qquad
 x_i=z_i(Q)u^2+O(1),\qquad z_i(Q)^{q-2}=1 .
\]
For scalars \(\lambda_i\) put \(a=\sum\lambda_i\), \(S=\sum\lambda_i z_i\), \(H=\sum\lambda_i y_i\), \(X=\sum\lambda_i x_i\). Then \(S\mapsto H\) is a well-defined \(G\)-equivariant linear isomorphism of their spans. It determines \(a\) by \(dH=a\alpha\), and \(X\) modulo constants.

Every nonzero \(S\) with \(a=0\) is supported on at least half the marks of \(Z\). In particular two distinct ordinates differ in phase on at least half that full fibre. Equality of phases at one lift of each base mark only controls those lifts. It does **not** justify the degree bound \(n\le(q-2)^{|D|}\). If the phase tuples at chosen lifts are separately known to distinguish the conjugates, this bound and \([W_0:Y]\le q(q-2)^{|D|}\) follow. Under that extra hypothesis a primitive left leg of degree above \(\max(p,(q-2)^{|D|})\) descends the whole right leg to \(Y\).

## One nonzero scalar class

Suppose \(S\ne0\) and \(S^{q-2}=c\) wherever \(S\ne0\). Then
\[
                        X^q-c a X-cH^2\in k.
\]
Let \(T\) be the intermediate curve of \(Z/Y\) fixed by the stabilizer of \(S\). Let \(m\) be the number of marks there, \(e\) the size of the support there.

* If \(a=0\), then \(H=h^q\) on \(T\), with simple poles exactly on the support. All zeros of \(h\) have orders divisible by \(p\), including at every remaining mark. Thus \(p\mid e\) and \(e\ge p(m-e)\).
* If \(a\ne0\) and \(e=m\), the subfield \(k(T)(X)\) gives a connected étale translation cover of \(T\) of degree dividing \(q\) and a finite étale map to \(R_q\) after rescaling. The marking still agrees. In particular any invariant such \(S\) gives a replacement over \(Y\).

[Proof](../../Proofs/quotient_geometry/the_full_fibre_of_roquette_phases_and_a_linear_descent_test.md) · [Consequences at a single mark](one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md)

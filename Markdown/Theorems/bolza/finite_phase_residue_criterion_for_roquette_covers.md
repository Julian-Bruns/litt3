# A finite root-of-unity residue test reconstructs Roquette covers up to a translation torsor

Let \(q\) be a power of an odd prime with \(q\ge5\). Over its algebraically closed ground field of characteristic \(p\), fix a smooth projective connected curve \(Y\), a nonempty reduced divisor \(D\) of degree \(n\), and an isomorphism \(\omega_Y\simeq\mathcal O((q-3)D)\). Fix a differential \(\alpha\) with divisor \((q-3)D\). The following test concerns a prescribed pole fibre and needs no search for a quotient function.

At each \(P\in D\) choose a parameter \(t\) and write
\[
 \alpha=(d_0t^{q-3}+d_1t^{q-2}+\cdots)dt.
\]
Choose \(b^{2-q}=d_0\), put \(c=b^{q-1}d_1\), and set \(u_P=b/t+c\).
In \(H^1(Y,\mathcal O(-qD))\) form one vector \(v_P\) per point and one vector \(w\). They are the connecting images of the jet \(u_P^q\) supported at \(P\) and the tuple \((u_P^{2-q}/2)_P\) (equivalently \((\tfrac12 d_0 t^{q-2}+d_1 t^{q-1})_P\), the unique antiderivative of \(-\alpha\) in \(\mathcal O(-(q-2)D)/\mathcal O(-qD)\), independent of \(b\)), respectively, for the quotient \(\mathcal O(qD)/\mathcal O(-qD)\). They can equivalently be evaluated by summed residues against \(H^0(Y,\omega(qD))\).

There is a separable function \(y\) with pole divisor \(qD\) for which \(x^q-x=y^2\) is everywhere étale after normalization over \(Y\) **if and only if**
\[
     w=\lambda \sum_{P\in D}\zeta_P v_P,\qquad
     \lambda\in k^\times,\quad \zeta_P^{q-2}=1.
\]
Here \(w\ne0\). Projective tuples \([\zeta_P]\in\mu_{q-2}^n/\mu_{q-2}\) satisfying this condition correspond bijectively to such functions \(y\) modulo scaling by \(\mu_{2q-2}\) (equivalently modulo the scaling automorphisms of \(R_q\) fixing infinity). For a fixed divisor this is a finite projective test, with at most \((q-2)^{n-1}\) candidates. Membership of \(w\) in the unrestricted linear span of the \(v_P\) is already necessary. If the columns are independent, their unique coefficients must be nonzero with equal \((q-2)\)-th powers, and this condition suffices.

In particular Bolza and \(R_{125}\) have a common smooth connected étale source exactly when the test succeeds for some finite étale \(Y\to B\) and reduced \(D\) as above. A successful test produces a source of degree dividing 125 over \(Y\) and of degree \(n\) times that degree over \(R_{125}\). Every original common source itself supplies eligible data. The search over \(Y,D\) remains unbounded.

[Proof](../../Proofs/bolza/finite_phase_residue_criterion_for_roquette_covers.md)

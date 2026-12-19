# Reciprocal local primitives recognize Roquette and Hermitian covers

Work over an algebraically closed field of characteristic \(p\). Put
\[
 q=p^e,\qquad d\mid\gcd(2,q-1),\qquad m=(q-1)/d>1,\qquad \tau=2/d.
\]
Use the smooth projective target \(Y_d:y^q-y=x^{(q+1)/d}\). For \(d=1\) this is Hermitian. For \(d=2\) it admits a cyclic étale map of degree \((q+1)/2\) to \(R_q:y^2=x^q-x\). In even characteristic \(Y_1\) likewise covers \(S:y^2+y=x^{q+1}\) étale of degree \(q+1\).

## The test on a single curve

On a smooth projective connected \(X\) of genus at least two take a reduced divisor \(D\) with \((m-1)\deg D=2g_X-2\). Put
\[
 V_D=\ker\!\left[H^1(\mathcal O(-\tau D))\xrightarrow{F^e}
                         H^1(\mathcal O(-mD))\right],
\]
where the map raises to the \(q\)-th power then includes. Each \(\alpha\in V_D\) specifies unique local functions \(w_i\in\mathcal O(-mD)\) modulo \(q\)-th powers from \(\mathcal O(-\tau D)\), with \(w_j-w_i=b_{ij}^q,\ [b_{ij}]=\alpha\).

Require \(dw_i=\omega\ne0\). Then \(\operatorname{div}\omega=(m-1)D\). Let \(R(\alpha)\in H^1(\mathcal O(-\tau D))\) be the boundary of the Laurent expansions of \(1/w_i\) at \(D\) through order \(\tau-1\), zero elsewhere. Use the boundary convention of later lift minus earlier lift.

**Require \(R(\alpha)\in k^\times\alpha\).** For fixed data this test is preserved and reflected by every finite étale pullback.

* After scaling to \(R(\alpha)=-\alpha\), solutions are in bijection with functions \(J\) regular and unramified off \(D\) having at each mark the exact formal expression \(J=z^m+z^{-qm}\) in some parameter. The differential is \(dJ=\omega\).
* A solution gives a connected finite étale cover of \(X\) of degree dividing \(q(q^2-1)/d\) mapping finite étale to \(Y_d\). For the targets \(R_q\) at \(d=2\) or \(S\) in even characteristic the last step can be taken of degree **at most \(q(q-1)\)**.
* Conversely each finite étale map from \(X\) to the indicated target gives a solution on \(X\).

**Exact cost for the specified \(J\).** Let \(G=\mathrm{SL}_2(\mathbf F_q)/\mu_d\) and \(H\subset G\) be the geometric monodromy of the normalized \(Y_d\)-pullback to \(X\) over \(J\). The least connected étale degree needed to lift this \(J\) to \(Y_d\) is \(|H|\). For the smaller targets above, let \(T\subset G\) be the image of the nonsplit torus of order \(q+1\). The least degree for a lift to that target is
\[
             \min_{g\in G}[H:H\cap gTg^{-1}]
              =\frac{|H|}{\max\{\operatorname{ord}(h):h\in H
                  \text{ fixes a point of }\mathbf P^1(\mathbf F_{q^2})\setminus
                         \mathbf P^1(\mathbf F_q)\}}.
\]
The identity is allowed. In particular a lift on \(X\) itself is equivalent to a common fixed point there for \(H\). Other choices of \(J\) can have different costs.

Thus existence on **some** connected finite étale level over a given curve is equivalent to sharing a finite étale cover with the target. No common quotient of the original curves is assumed.

## A residue obstruction on the given level

If \(p\nmid\deg D\), the class \(R(\alpha)\) is automatically nonzero, even in \(H^1(\mathcal O_X)\). Every solution then has
\[
             dJ\in\ker C\setminus\operatorname{im} C^e
                \quad\text{on regular differentials},
\]
where \(C\) is Cartier. Thus a nilpotent Cartier block of length at most \(e\) is necessary. For \(q=p\) there must be a block of length one. This restriction can disappear on levels of degree divisible by \(p\).

## Return of a rank-two bundle with a section

Take the extension
\[
        0\longrightarrow\mathcal O\xrightarrow{s} E_\alpha
                    \longrightarrow\mathcal O(\tau D)\longrightarrow0
\]
of class \(\alpha\). For \(\alpha\in V_D\) with nonzero differential, \(F^{e*}E_\alpha(-mD)\) has a unique section lifting \(1\) in \(\mathcal O((q\tau-m)D)\). It is nowhere zero. The test says exactly that this new bundle with its section line is isomorphic to \((E_\alpha,ks)\).

Consequently a solution makes \(E_\alpha\) strongly semistable. After twisting down by any square root of \(\mathcal O(\tau D)\) it is fixed by \(F^{e*}\) and trivialized by a finite étale cover. One may first pass to an étale double to make the degree even when necessary.

## A single differential for prime Roquette curves

For \(d=2,\ q=p\ge5\), differentiation identifies \(V_D\) semilinearly with the regular exact forms vanishing on \((m-1)D\), a space of dimension at most one. For any such nonzero form use local primitives vanishing at the marks. The test reduces to
\[
                      R\ne0,\qquad F R=0\text{ in } H^1(\mathcal O(-mD)).
\]
When \(p\nmid\deg D\) only the vanishing test remains. In particular, for **Bolza** in characteristic five the input is just one regular exact form with simple zeros, available on [every étale tower](../sections/cartier_and_frobenius_are_surjective_on_the_etale_tower.md). The last degree is at most twenty. Here \(D\) pulls back a two-point fibre on Bolza, distinct from the [six-point marking by a cubic differential](../equations/one_cubic_differential_and_two_principal_parts_recognize_bolza_covers.md).

[Proof](../../Proofs/primitives/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md)

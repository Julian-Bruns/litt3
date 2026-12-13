# Finite jets generate local monodromy and preserve it on an affine line

Let \(k\) be a perfect field of characteristic \(p>0\). A finite local group scheme \(G\) is a finite connected \(k\)-group scheme. Let \(T\to U\) be a \(G\)-torsor on a smooth geometrically integral variety. Saturation means there is no reduction to a proper subgroup scheme. Choose \(q=p^a\) killing \(G\) by relative Frobenius. Write \((q)\) for scalar twist.

The map \(F_T^a:T\to T^{(q)}\) factors through \(s:U\to T^{(q)}\) above \(F_U^a\). On a geometric jet \(\gamma:\operatorname{Spec}\bar k[t]/(t^q)\to U\) at \(x\), define \(c_\gamma\) by
\[
                     s(\gamma)=s(x)c_\gamma .
\]
This is a point of \(G^{(q)}\) over the truncated ring. A reduction to \(H\subset G\) exists precisely when all \(c_\gamma\) belong to \(H^{(q)}\).

* On any dense open, at most \(\lfloor\log_2 |G|\rfloor\) such jets generate the twisted monodromy as a subgroup scheme, where \(|G|\) is the order as a finite scheme. One can avoid any fixed proper closed set of jet directions on that open.
* If \(U\subset\mathbf A^n\) is a nonempty open, there is a polynomial graph \(\iota(t)=(t,f_2(t),\ldots,f_n(t))\) over \(k\), meeting \(U\), on which monodromy is unchanged. The same graph works for finitely many torsors, with arbitrary additional congruences on the \(f_i\) modulo a fixed nonzero polynomial. In particular a saturated torsor on affine space restricts to a saturated torsor on a closed affine line embedded by such a graph.

This gives the graph assertion at every height in [Otabe's Bertini problem, Theorem 4.17](https://arxiv.org/pdf/1705.05979#page=25).

If a finite local \(G\) admits a generically free linear representation with **separably unirational** quotient, then \(G\) occurs over \(k(t)\) in the sense of [Romagny–Tonini–Zhang, Conjecture II](https://arxiv.org/pdf/1711.06898#page=3). Here we require a dense free open with a scheme quotient and a separably dominant rational map from affine space to that quotient. Over an algebraically closed field this includes the Frobenius kernels of smooth connected affine groups by [Otabe, Remark 2.10](https://arxiv.org/pdf/2409.08604#page=5).

[Proof](../../../Proofs/quotient_geometry/local_actions/finite_jets_generate_local_monodromy_and_preserve_it_on_an_affine_line.md) · [A single point on a projective curve](one_point_detects_the_monodromy_of_every_finite_torsor.md)

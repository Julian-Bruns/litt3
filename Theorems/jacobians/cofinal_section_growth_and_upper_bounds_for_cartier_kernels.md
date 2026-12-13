# Uniform cohomology on finite étale covers from the Harder–Narasimhan polygon

Let \(X/k\) be a smooth projective connected curve of genus at least two over an algebraically closed field of any characteristic. Put \(b_Y=g_Y-1\). For a vector bundle \(E\) on a curve \(Y\), with Harder–Narasimhan ranks and slopes \((r_i,\mu_i)\), put
\[
 P_Y(E)=\sum_i r_i(\mu_i-b_Y)_+,\qquad
 N_Y(E)=\sum_i r_i(b_Y-\mu_i)_+ .
\]

**One cover works for all further covers and all ranks.** For every \(\varepsilon>0\) there is a connected finite étale \(U\to X\) such that on every connected finite étale \(Y\to U\), for every vector bundle \(E\) on \(Y\),
\[
 \boxed{\quad 0\le h^0(Y,E)-P_Y(E)=h^1(Y,E)-N_Y(E)
             \le\varepsilon b_Y\operatorname{rk}E .\quad}
\]
Equivalently, for **every** connected finite étale \(Z\to X\) the estimate holds on each component of \(Z\times_X U\), for all bundles there. One can take \(U\) characteristic, by iterating the covers from multiplication on the successive Jacobians.

For fixed \(E\) on \(X\) the directed limits over all connected pointed finite étale \(f:Y\to X\) are
\[
 \lim_Y\frac{h^0(Y,f^*E)}{\deg f}=P_X(E),\qquad
 \lim_Y\frac{h^1(Y,f^*E)}{\deg f}=N_X(E).
\]
In particular the normalized line profile for \(t=\deg L/b_X\) is exactly \((t-1)_+\). The bound is uniform even for bundles varying with \(Y\). Large degree alone need not suffice.

## An effective contraction

Define
\[
 c(X)=\sup_{E\ne0\ {\rm semistable}}
       \frac{\min(h^0(E),h^1(E))}{b_X\operatorname{rk}E}.
\]
It is at most \(g_X/b_X\) and never increases under finite étale covers. For \(m>0\) invertible in \(k\), let \(X_m\) be the connected cover obtained by pulling multiplication by \(m\) back along the Abel map. Then
\[
          c(X_m)\le \tfrac12 c(X)+\frac{g_X^2}{m^2 b_X}.
\]
Thus a finite choice of successive integers certifies the uniform bound.

## Consequences for Frobenius

In characteristic \(p>0\), use \(C\) for Cartier on regular differentials and \(a(Y)=\dim\ker C\). On **every** such \(Y\),
\[
 \dim\ker C^e \le e\,a(Y)\le e(p-1)\varepsilon b_Y\qquad(e\ge1).
\]
For any bundle \(E\) trivialized by a finite étale cover, the corresponding bound is
\[
 \dim\ker\big(F^e:H^1(E)\to H^1(F^{e*}E)\big)
 \le\sum_{j=0}^{e-1}h^0(B_1\otimes F^{j*}E)
 \le e(p-1)\varepsilon b_Y\operatorname{rk}E .
\]

Consequently the directed limit of \(a(Y)/b_Y\) is zero on every tower. This also holds for each fixed number of steps. For a varying number of steps the factor \(e\) matters. The result gives no uniform control of the stable rank, which is the \(p\)-rank.

[Proof](../../Proofs/jacobians/cofinal_section_growth_and_upper_bounds_for_cartier_kernels.md) · [Uniform torsion estimate](a_uniform_bound_for_extra_sections_at_torsion_twists.md) · [Bounds on each curve from Cartier powers](../cartier_and_spin/a_genus_bound_from_cartier_rank_and_the_generic_span_of_exact_forms.md)

# Local orders for tensor spectral points on curves

Let \(X/k\) be smooth projective connected over an algebraically closed field. Use any tensor spectral point \(F\) on a fixed list of sites. Thus \(F\ge0\), it sends the unit to one and zero to zero, adds on direct sums, multiplies on grouped tensor products, and cannot increase under separate linear maps at the sites. Matrix rank is one example.

Take a nonzero global section \(T\) of \(L\otimes\bigotimes_i E_i\) for a line \(L\) and vector bundles \(E_i\), one per site. Put \(M=\sup_{P\in X(k)}F(T(P))\). In local frames and a parameter \(z\) define, for \(h>0\),
\[
 g_P(h)=\lim_{n\to\infty}
       \left(\sum_{j\ge0}e^{-hj}F\big([z^j]T^{\otimes n}\big)\right)^{1/n},
 \qquad
 \nu_P(T)=\sup_{h>0}\frac{\log M-\log g_P(h)}h .
\]
These limits and orders are intrinsic. The orders are nonnegative, **positive exactly where the fibre value is below \(M\)**. Under any finite map they multiply by the local index.

For matrix rank and generic rank \(r\), \(\nu_P\) is the smallest order of an \(r\)-minor divided by \(r\).

## A joint degree bound

For trivial \(E_i\) put \(D(T)=\deg L\). In characteristic \(p>0\) allow arbitrary \(E_i\) and put
\[
  D(T)=\deg L+\sum_i\overline\mu_{\max}(E_i),\qquad
  \overline\mu_{\max}(E)=\lim_{e\to\infty}p^{-e}\mu_{\max}(\operatorname{Fr}^{e*}E)
\]
using Frobenius \(\operatorname{Fr}\). Take any finite list of such sections \(T_j\) on possibly different curves, with finite sets \(S_j\) of points. Write their series at the indicated points in **one variable**, with independent choices of frames and parameters. Let \(A\) be the grouped tensor product of all these series, and \(g_A\) the same limit as above. Then
\[
 \sum_j\sum_{P\in S_j}\nu_P(T_j)
 \ \le\ \sup_{h>0}
   \frac{\sum_j |S_j|\log M_j-\log g_A(h)}{h}
 \ \le\ \sum_j D(T_j).
\]
In particular \(\sum_P\nu_P(T)\le D(T)\), where the sum is the supremum of finite subsums. The joint bound allows [a single law of multiplicative local measurements for every curve](simultaneous_adelic_comparison_for_tensors_over_function_fields.md).

## A local estimate without computing the limit

Suppose \(T=\sum_i z^{a_i}T_i(z)\) locally, with \(a_i\ge0\), and each \(T_i\) obtained by substituting formal series into a fixed polynomial family of tensors of value at most \(c_i\) at **every** parameter. Then
\[
         \nu_P(T)\ \ge\ \sup_{h>0}
           \frac{\log M-\log\big(\sum_i c_i e^{-a_i h}\big)}{h}.
\]
In particular a low-value family agreeing modulo \(z^m\) gives a bound linear in \(m\), using the full format for the error.

## Use on an étale span

For \(X\xleftarrow{f}Z\xrightarrow{g}Y\) finite étale, take trivial site bundles and \(L=K_Z^a\). Suppose local estimates from the two legs give nonnegative lower bounds \(u_x,v_y\) for \(\nu_z(T)\) at each \(z\) over \(x,y\), respectively. Then
\[
    \frac{\sum_x u_x}{2g_X-2}+\frac{\sum_y v_y}{2g_Y-2}
       \le a+\frac{\sum_z\min(u_{f(z)},v_{g(z)})}{2g_Z-2}
\]
for hyperbolic endpoints. A strict excess over \(a\) forces overlap at positive density in canonical degree. No common quotient is needed. A particular application must supply a tensor of high value somewhere and the stated local estimates. See the [limitation for tests on finite jet spaces](the_degree_bound_for_tensors_on_spaces_of_parameter_changes.md).

[Proof, including an example invisible to all matrix flattenings](../../Proofs/curve_arithmetic/local_orders_for_tensor_spectral_points_on_curves.md)

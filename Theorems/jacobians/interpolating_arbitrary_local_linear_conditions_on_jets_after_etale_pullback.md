# Interpolating arbitrary local linear conditions on jets after étale pullback

Let \(X\) be smooth projective connected of genus \(b+1\ge2\) over an algebraically closed field of characteristic \(p>0\). Let \(L\) be a line of degree \(d>0\). At finitely many points fix independent linear functionals on finite jets of \(L\) at that point. Let \(l\) be their total number. All frames and parameters are allowed.

**If \(l<d\) and \(l\le 2b\)**, one can prescribe arbitrary values of these functionals on every sheet of a connected finite étale cover, with the data pulled back. In particular, the cost of prescribing a single coefficient is one, however late it occurs in the expansion. Locally independent additional values can simultaneously avoid finite lists without being counted in \(l\).

More precisely suppose the jets are taken modulo \(\mathfrak m^q\), \(q=p^a>1\). It suffices that
\[
                 l<\min\{d,\ 2b+(d-2b)/q\}.
\]
One cover suffices for all such data at fixed \(X,q\). The bound is sharp in general, even with one functional per marked point.

## At the boundary

Let \(0<l=d\le 2b\) and write \(E\subset F^a_*L\) for the kernel of the homogeneous conditions in the Frobenius pushforward. Its degree is \((q-1)b\). Every proper nonzero quotient bundle \(Q\) satisfies
\[
                         \deg Q>(\operatorname{rk}Q-1)b
\]
if \(d<2b\), with weak inequality at \(2b\). For \(d<2b\), \(E\) contains a line of nonnegative degree. It becomes globally generated on an étale level **if and only if** some pullback contains a positive line. In that case all the interpolation and avoidance assertions hold for these conditions.

The bound concerns arbitrary functionals. For special choices such as [nonconstant terms in power frames](../cartier_and_spin/prescribing_nonconstant_jets_in_power_frames_on_an_etale_level.md) one can often do better.

[Proof](../../Proofs/jacobians/interpolating_arbitrary_local_linear_conditions_on_jets_after_etale_pullback.md)

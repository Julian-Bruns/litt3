# Successive corrections of a local map

[Statement](../../Theorems/towers/finite_jet_local_normality.md). The bound on \(q\) follows from \(v(f^{[j]})\ge e-j\). Fix any uniformizer \(x=\lambda z+\cdots\). Changing it by \(cz^r\), \(r\ge q\), leaves \(f(x)\) unchanged below order \(\delta+r\) by the defining inequalities. The change at that order is
\[
 [z^{\delta+r}]\bigl(f(x+cz^r)-f(x)\bigr)=
 \begin{cases}
 \lambda^N A(c/\lambda^q) & r=q,\\
 \lambda^\delta [z^\delta]f'(z)\,c & r>q .
 \end{cases}
\]
Indeed only leading terms attaining equality contribute. In particular \(A\) has nonzero linear term.

In fact \(A\) is additive. For \(x=z+az^q\) the formula at \(r=q\) gives \(A(a+c)-A(a)=A(c)\). Thus its derivative is constant and nonzero. Any desired coefficient at the first free order can be obtained in exactly \(\deg A\) ways. Each subsequent coefficient determines one further correction uniquely. The successive uniformizers converge formally, proving all lifting and uniqueness assertions. If the inequalities are strict the first step is also linear.

An isomorphism over \(k((t))\) preserves the valuation ring and is exactly such a change of uniformizer. The extension has separable degree \(e\), so is Galois precisely when the number of automorphisms is \(e\). Composition agrees with truncation on the stabilizer, giving the group assertion. Finally a target tail changes \(f\) only in order at least \(2e\).

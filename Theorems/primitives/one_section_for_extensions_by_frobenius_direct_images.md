# One section for extensions by Frobenius direct images

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field \(k\) of characteristic \(p>0\). Use absolute Frobenius. Write \(H^i_\infty\) for the limit over pointed connected finite étale levels and \(N=H^1_\infty(\mathcal O)\). Fix a positive line \(A\), powers \(q_i=p^{a_i}\ge1\) and classes
\[
        \beta_i\in H^1(X,A^{-q_i}),\qquad 1\le i\le r .
\]
They define the extension and its boundary
\[
  0\longrightarrow\bigoplus_i F_*^{a_i}\mathcal O
    \longrightarrow E\longrightarrow A\longrightarrow0,\qquad
  \Phi:H^0_\infty(A)\longrightarrow N^r,\quad
          t\longmapsto (t^{q_i}\beta_i)_i .
\]
Use the indicated Frobenius changes of scalar on the targets.

## The image from one kernel element

If \(\ker\Phi\ne0\), the image consists of **all** tuples \(v\) satisfying the following tests for each \(h\) among the \(a_i\), with sums over \(a_i\le h\):
\[
 \sum_i c_i F^{h-a_i}\beta_i=0\text{ in } H^1(X,A^{-p^h})
       \quad\Longrightarrow\quad
 \sum_i c_i F^{h-a_i}v_i=0\text{ in }N,\qquad c_i\in k .
\]
For a single nonzero class, the boundary is therefore **either injective or surjective**. This applies even when the kernel is witnessed on a new level.

The following are equivalent.

* \(E\) admits a [positive line filtration on a level](../sections/positive_line_filtrations_and_cohomology_on_the_etale_tower.md).
* \(\Phi\) is surjective.
* On some level \(E\) has **one section projecting nontrivially to \(A\)**, and the classes \(F^{m-a_i}\beta_i\) for \(m=\max a_i\) are linearly independent.

## After simultaneous Frobenius

Without assuming a kernel, after applying a sufficiently high common power of \(F\) to the outputs of \(\Phi\) the same image theorem holds with \(a_i,\beta_i\) replaced by \(a_i+n,F^n\beta_i\). In particular the resulting map is surjective for all large \(n\) exactly when the classes at height \(m\) stay independent under every further Frobenius pullback.

For a single class \(\beta\), the map \(t\mapsto F^n(t^q\beta)\) is identically zero exactly when \(F^n\beta=0\). Thus the nilpotence height is detected on the tower even though every individual value is nilpotent there.

[Proof](../../Proofs/primitives/one_section_for_extensions_by_frobenius_direct_images.md)

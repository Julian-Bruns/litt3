# Curves of pencils and their first unstable Frobenius pullback

Over an algebraically closed field of characteristic \(p>0\), use smooth projective connected curves. Write \(V^{(i)}\) for the \(i\)-fold Frobenius twist, including inverse twists. Use the same convention for bundles. For a rank-two bundle \(E\) on a curve \(V\) of genus at least two call a step \(n\ge1\) **maximal** if the first unstable Frobenius pullback of \(E\) is the \(n\)-th, with difference of Harder–Narasimhan slopes \(2g_V-2\). The condition is invariant under duality and line twists.

## Two directions

Start with a [complete family of saturated sublines](a_gap_for_complete_families_of_saturated_sublines_of_frobenius_pencils.md) on \(C\), parametrized by \(Z\), for a first-jet pencil \(F^{e*}G\to L\) of level \(p^e\). At each point of \(C^{(e)}\) evaluation gives a basepoint-free pencil of degree \(h\) on \(Z\), taken up to projectivity.

Let \(D\) normalize the resulting image curve in the space of basepoint-free pencils on \(Z\). Let \(E\) on \(D\) be the tautological rank-two space of sections, defined up to line twist. Then \(g_D\ge2\), and for some \(n\ge e\),

* the \(n\)-th step of \(E\) is maximal,
* there is a **finite étale map** \(C\to D^{(-n)}\). On the \(e\)-th twists the map to \(D\) is this étale map followed by relative Frobenius of degree \(p^{n-e}\).

Conversely, any complete curve of basepoint-free pencils on \(Z\) with such a maximal step supplies such a family on \(D^{(-n)}\) and its étale covers, for each \(1\le e\le n\). At \(p=3,\ e=1\) one can always use \(G=B_{1,C}\), the plane of exact forms.

## Evaluation degree three

For \(h=3\) the parameter \(Z\) must be a smooth plane quartic. One has \(D=Z\) and
\[
             E=\ker\big(H^0(K_Z)\otimes\mathcal O_Z\to K_Z\big).
\]
The cost of the family is exactly
\[
             \boxed{\displaystyle c=\frac{r(g_Z-1)}{g_C-1}=p^n-2.}
\]

In **characteristic three**, on a fixed \(C\) the possible costs with \(h=3\) for \(B_{1,C}\) are precisely \(3^n-2\) for the plane quartics \(Z\) with maximal step \(n\) and a finite étale map \(C\to Z^{(-n)}\). In particular
\[
 \boxed{
 C\text{ admits a finite étale map to the Fermat quartic}
 \quad\Longleftrightarrow\quad
 \text{there is a family with } h=3,\quad t>0 .
 }
\]
Here \(t\) is the subline degree. Such a family has \(r=t=(g_C-1)/2\). Thus the infimum over étale levels with \(h=3\) equals one precisely on the Fermat quartic class, and is at least **seven** elsewhere.

All indices occur for individual families. On the smooth quartic
\[
             Z_\lambda:\quad z^4=xy(x+y)(x+\lambda y),
             \qquad \lambda\in\overline{\mathbf F}_3\setminus\{0,1\},
\]
one obtains a family of cost \(3^n-2\) with \(n=[\mathbf F_3(\lambda):\mathbf F_3]\). This does not exclude smaller costs on other levels.

[Proof](../../Proofs/jacobians/curves_of_pencils_and_their_first_unstable_frobenius_pullback.md)

# Hyperelliptic Cartier-fixed forms by the residual divisor

Let \(X:y^2=f(x)\) be hyperelliptic in characteristic three over an algebraically closed field, of genus \(g=b+1\ge2\). Use squarefree binary \(f\) of degree \(N=2b+4\), so a root at infinity is included. For a binary form \(G\) of degree \(3j+4\) put
\[
        L(G)=\sum_{i=0}^j G_{3i+2}^{1/3} x^i
\]
in the affine chart, homogenized to degree \(j\), with \(L=0\) for \(j=-1\).

Choose squarefree binary forms \(c\mid f\) and \(v\) prime to \(f\), of degrees \(m,n\). Take the reduced divisor \(R\) given by the branch points over \(c=0\) and both points over each zero of \(v\). Put \(\ell=(b-2m-n)/3\).

## Exact classes

If \(\ell\) is nonintegral there are no exact classes with [residual divisor](tango_pairs_and_five_term_relations_in_characteristic_three.md) \(R\). Otherwise put \(B=L((f/c)v)\). The class count is as follows.

* **One** class if \(B=0\), represented by \(c^2v\,dx/y\),
* **Two** if \(\ell\ge0\) and \(B=cv u^2\) for a nonzero binary form \(u\) of degree \(\ell\),
* **None** otherwise.

In the second case the two differences are \(\pm h\), where
\[
                   h=c^2v u^3\,dx/y .
\]
This lists **all** nonzero Cartier-fixed regular forms as \(c,v\) vary up to scalars. In particular at \(m=n=0\) one coefficient extraction and a geometric square test count all Tango classes, with no cover involved.

## Maximum number of distinct multiple zeros

To count the \(\mathbf F_3\)-lines attaining \(\lfloor2b/3\rfloor\) on this model, use only the two-class test and require \(u\) squarefree and prime to \(f\). The complete list of candidates has **linear size in \(g\)**.

| \(b\bmod3\) | \((m,n)\) | Candidates |
|---|---|---|
| 0 | \((0,0)\) | one |
| 1 | \((0,1)\) | the critical points of \(f\) as a section of a cube line |
| 1 | \((2,0)\) | unordered branch pairs passing the quadratic test below |
| 2 | \((1,0)\) | the \(N\) individual branch points |

For \((0,1)\) test finite roots of \(f'\), plus infinity if \(f_{N-1}=0\). There are at most \(N-2\). For \((2,0)\) at each finite branch root \(r\) a partner \(s\) must satisfy
\[
   f^{[3]}(r)(r-s)^2-f^{[2]}(r)(r-s)+f'(r)=0 ,
\]
where \(f^{[i]}(r)=[z^i]f(r+z)\). Include \(s=\infty\) when the quadratic coefficient vanishes and infinity branches. There are at most \(N\) unordered pairs. Skip negative \(\ell\).

[All hyperelliptic étale levels in the divisible degrees](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md) · [Proof](../../Proofs/cartier_and_spin/hyperelliptic_cartier_fixed_forms_by_the_residual_divisor.md) · [SageMath test and exhaustive comparison](../../Proofs/cartier_and_spin/hyperelliptic_zero_test.py) · [How frequent the forms are](the_cost_of_multiple_zeros_on_a_hyperelliptic_curve_in_characteristic_three.md)

# Proof by varying the branch form with fixed factors in the differential

[Statement](../../Theorems/cartier_and_spin/the_cost_of_multiple_zeros_on_a_hyperelliptic_curve_in_characteristic_three.md). Work in the open set of squarefree projective binary forms of degree \(N=2b+4\). Passing to hyperelliptic moduli subtracts three dimensions in the ambient space and on every invariant locus, since the stabilizer of the branch divisor is finite.

## Free coefficients

Fix projective \(c,v,u\) of degrees \(m,n,\ell\) from the [classification](hyperelliptic_cartier_fixed_forms_by_the_residual_divisor.md), with \(c,v\) squarefree and disjoint. Write \(f=ce\) and \(j=2\ell+m+n\), so \(\deg(e v)=3j+4\). Set \(L^\#(G)_i=G_{3i+2}\) for \(0\le i\le j\).

The map \(e\mapsto L^\#(ev)\) is surjective. Indeed prescribe these coefficients in a degree-\(3j+4\) form. Its free part in coordinates \(X,Z\) is
\[
                     X P^3+Z Q^3,\qquad \deg P=\deg Q=j+1 .
\]
This adjusts its values arbitrarily on the \(n\) roots of \(v\), since \(j+1\ge n\). Adjust them to zero and divide by \(v\).

We require the image to be nonzero on the line spanned by the coefficientwise cube of \(cvu^2\). This has codimension \(j\) in projective \(e\)-space. The allowed \(e\)'s form an open subset in a projective bundle over the chosen triples, by constant rank. We can make \(e\) squarefree and avoid all roots of \(c,v,u\). Away from \(v=0\) the free part with both \(P,Q\) divisible by \(v\) varies the first jet arbitrarily, so a moving double zero costs at least one dimension. At a root of \(v\) we may vary the derivative of \(ev\) by choosing the values of \(P,Q\) there subject to the one value constraint. Thus each forbidden coincidence costs at least one dimension as well.

Projection to \(f\) has finite geometric fibres. There are finitely many prime-field lines of fixed differentials, and each determines its three projective factors by their multiplicities. Hence the image is irreducible of dimension
\[
                 m+n+\ell+N-m-j=N-m-\ell .
\]
The number of multiple zeros is at most \(m+2\ell\), giving the required codimension bound. Take \(m=s\bmod2\), \(\ell=\lfloor s/2\rfloor\) and \(n=b-3\ell-2m\ge0\). The disjoint open set realizes exactly \(s\), proving equality.

## Counting geometric occurrences over a finite field

In monic degree \(N\) the dimension bound above is unchanged. For monic degree \(N-1\) it drops by one. Indeed putting a branch at infinity cuts a proper hyperplane section of each invariant closure by transitivity on the line.

For clarity the degrees of the images can be bounded uniformly. Use affine charts for the four projective parameters \(c,v,u,e\), normalizing one nonzero coefficient in each. Retain the monic coefficients of \(f\) as coordinates. With two scalar variables impose
\[
                f=\lambda ce,\qquad L^\#(ev)=\mu(c v u^2)^{[3]} .
\]
The brackets cube coefficients. These are at most \(2N+2\) equations of total degree at most thirteen. Keep only the components meeting the indicated open conditions. Successive affine Bézout bounds the sum of their degrees by \(13^{2N+2}\). Linear projection to \(f\) cannot increase this bound on image degrees, by intersecting with general linear spaces and slicing off any fibre dimension. The number of charts and degree triples together is polynomial in \(N\).

An affine variety of degree \(D\) and dimension \(d\) has at most \(D Q^d\) rational points, even if its components are geometric. Apply induction to each component, slicing by the \(Q\) values of any nonconstant coordinate. Dividing by \(Q^a(1-Q^{-1})\) monic squarefree polynomials of degree \(a=N,N-1\) proves the stated estimate, absorbing polynomial factors into \(A^g\).

Finally if \(b=3\ell\), a Tango pair requires \(L^\#(f)\) a nonzero geometric square in degree \(2\ell\). Before conditioning on squarefreeness its \(2\ell+1\) coefficients are independent uniform scalars in both monic models. A geometric square spans a rational line precisely when the line of its square root is rational, by uniqueness. Thus there are \(Q^{\ell+1}-1\) admissible nonzero forms up to and including all scalar multiples. Conditioning gives the sharper bound.

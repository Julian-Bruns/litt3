# Proof by the cubic discriminant

[Statement](../../Theorems/towers/hermitian_genus_two_test.md)

The two matrices belong to \(\operatorname{SU}_3(5)\) and commute up to a scalar cube root of unity. Their projective classes generate a group of order nine. Put
\[
 a=X^3,\quad b=Y^3,\quad c=Z^3,\quad w=XYZ,\qquad
 t=(a+b+c)/w,\quad v=(a-b)(b-c)(c-a)/w^3.
\]
The functions \(t,v\) are invariant. Since \(a^2+b^2+c^2=0\), the ratios \(a/w,b/w,c/w\) are the roots of
\[
                 u^3-tu^2+3t^2u-1.
\]
Its discriminant gives \(v^2=t^6+3\). Adjoining the ordered roots to \(k(t,v)\) costs at most three since the discriminant is a square there. Recovering \(X/Z\) costs at most another three, and then \(w/c\) gives \(Y/Z\). The nine automorphisms force equality, so this is the quotient field.

Choose \(\alpha^6=2\) and \(\beta^4=-1\). Substituting \(t=\alpha(x-\beta)/(x+\beta)\) gives
\[
            t^6+3=-4\beta(x^5-x)/(x+\beta)^6,
\]
identifying the quotient with \(B\). The genus formula \(10-1=9(2-1)\) forces the quotient map to be étale. The atlas degree is the index of \(A\) in the projective unitary group of order \(5^3(5^3+1)(5^2-1)\).

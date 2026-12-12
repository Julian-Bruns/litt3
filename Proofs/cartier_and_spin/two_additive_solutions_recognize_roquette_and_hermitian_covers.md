# From the additive equation to a pencil with a full finite-line fibre

## The binary quadratics

Take the [marked extension](reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md) with its distinguished sections
\[
  0\to\mathcal O\xrightarrow{s} E\to L=\mathcal O(\tau D)\to0,
  \qquad S=t_i^{[q]}-w_i s^{[q]}\ \in E'=F^{e*}E(-mD).
\]
Here \(t_i\) lifts the rational section \(1\) of \(L\) by a local splitting, with \(t_j-t_i=b_{ij}s\) for \(w_j-w_i=b_{ij}^q\). The exponent \(q\tau-2m=\tau\) identifies \(\det E'=L\).

The contact divisor \([S=s^{[q]}]\) equals \((q\tau-m)D=hD\). Indeed the wedge before normalizing has divisor \(q\tau D\). The projective derivative of \(S\) has divisor
\[
                     \operatorname{div}\omega+(q\tau-2m)D=(h-1)D
\]
by wedging the displayed expression with its derivative in Frobenius frames. In particular all the hypotheses of [comparison by two binary quadratics](two_binary_quadratics_compare_a_section_with_its_frobenius_transform.md) hold.

In the rational frame \(s,t_i\), write a determinant-valued quadratic as
\[
           Q(a s+b t_i)=u a^2-B_i ab+A_i b^2
\]
in the rational determinant frame \(1\). Regularity imposes precisely the three line bounds of the statement. Evaluation \(Q(s)=Q^{[q]}(S)\) is precisely the equation there. Conversely, local solutions glue since the coefficients of \(1,w_i\) over \(q\)-th powers are unique and the change of frame gives the same equation. This proves the dimension bound and identifies the discriminant.

## The map given by a return

In the first case of the comparison theorem, \(E=H^{\oplus2}\), \(H^2=L,\ H^{q-1}=\mathcal O(mD)\). Choose constant coordinates by Lang's theorem so that \(s,S\) give the same pencil \((a,b)\) of \(H\). Thus
\[
                    \operatorname{div}(a^q b-a b^q)=hD .
\]
For \(d=2\) use \(H^2=\mathcal O(D)\). For \(d=1\) we need \(H=\mathcal O(D)\), which costs at most an étale double in odd characteristic since their ratio is two-torsion. In even characteristic the ratio also has order dividing \(q-1\), so is trivial. On the resulting level, letting \(\sigma\) be the canonical section of \(\mathcal O(D)\), put
\[
                 t=b/a,\qquad x=c\sigma/a^d .
\]
The divisor identity gives \(x^h=t^q-t\) for a nonzero constant \(c\) chosen by taking an \(h\)-th root. The pencil is separating by the derivative assertion. The map to \(Y_d\) has degree \(\deg D/(q+1)\), since \(t\) has degree \(\deg D/d\) on this level. As \(2g(Y_d)-2=(m-1)(q+1)\), it is étale by Hurwitz. The evaluation formula for the three solutions is the formula for quadratics in \(a,b\) divided by \(\sigma^\tau\).

In the remaining case we are in characteristic two and \(B_i=0\) for all solutions. Write \(u=r^2\), possible since
\[
                  r=A_i^{q/2}+r^q w_i .
\]
Indeed the square root on the right is rational with \(r^q=u^{q/2}\). Then \(dr=r^q\omega\). At each mark \(r\) has a simple pole or vanishes to order at least \(q\), by the order of \(A_i\). Identify \(\sigma^{q-2}\) with \(\omega\). Two independent roots \(r\) give a plane of sections \(r\sigma\) in which every line is good in the [Hermitian partition criterion](additive_equations_and_the_partition_of_a_hermitian_fibre.md). This gives an étale map on the original level.

Conversely, on \(Y_d\) use the \(q+1\) points over the rational line and \(w=x^m\) at finite \(t\). At infinity use \(t'=-1/t,\ x'=x/t^d\), so \(w'-w=(-x^\tau/t)^q\). We have \(t=t^q-x^h\). For \(P\) of degree at most two with coefficients in \(\mathbf F_q\), Taylor expansion gives
\[
        u=P(t)/x^\tau=u^q w^2-P'(t)^q w+P_2 x^{q\tau},
\]
with \(P_2\) the quadratic coefficient. In the other chart use the transformed binary quadratic. This gives three independent solutions. Pullback preserves them, so a space of dimension three never grows.

## One nonsingular solution

In the splitting of the two roots its evaluation is a constant times \(ab\) and also a constant times \(AB\). The comparison proof gives simple zeros off \(D\). At a zero on \(D\) the corresponding orders in both pencils agree. Their common order equals the contact order \(h\), since the comparison of directions takes the \(q\)-th power on just one side. The two possibilities for a uniform location of the zeros now follow from the one-form part of the comparison theorem. Mixed zeros rule out a marked return and rule out any increase in dimension, also on further levels. Scaling the input does not affect the marked return up to isomorphism. Indeed the original extension class scales by a nonzero scalar and so does the new one by the reciprocal formula.

For odd characteristic differentiation gives \(\partial u=B_i^q+2u^q w_i\). Squaring proves the identity in the statement. With nonzero discriminant the hyperelliptic model is smooth after completion and is Roquette by projective equivalence of \(\mu_{q+1}\) and \(\mathbf P^1(\mathbf F_q)\). The invariant \(du/(\partial u)\) pulls back to \(\omega\). Its divisor on that model is \((q-3)/2\) times the two points at infinity. At a pole the index is \(\tau\). At a marked zero of the section the rational function has order \(h-\tau=m\), giving the asserted index since zero is not a branch value. Elsewhere the pullback differential is a unit.

Finally at \(q=p\), \(\partial\) is differentiation in \(w_i\) over the field of \(p\)-th powers. The second derivative equation is exactly the expansion in the statement with rational \(A_i,B_i\). Off \(D\) regularity of \(u\) forces that of \(B_i\) by differentiating, then that of \(A_i\). At a mark the exponents of the three terms are respectively \(0,m,2m\bmod p\), all distinct. The pole bound leaves only exponent zero to exclude among the terms of \(A_i^p\) in the case \(\tau=1\), and exponents \(0,p\) for \(\tau=2\). The only possible negative exponent of \(B_i^p w_i\) is \(-1\) in the case \(\tau=2\). Removing precisely these coefficients gives the required local bounds.

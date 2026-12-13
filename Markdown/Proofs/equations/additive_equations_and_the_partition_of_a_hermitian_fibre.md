# Proof by counting the lines through each zero

[Statement](../../Theorems/equations/additive_equations_and_the_partition_of_a_hermitian_fibre.md). Set \(\omega=s^{q-2}\). Division by \(s\) identifies the solutions with
\[
                h\in H^0(\mathcal O(D)),\qquad dh=h^q\omega .
\]
For any nonzero solution, \(d(h^{1-q})=\omega\), so \(\omega\) is exact. At a mark integrate locally, discard all powers of degree divisible by \(p\) including the constant, and take a \((q-1)\)-st root to get the parameter in the statement.

## The evaluation space

At a simple pole of \(h\) the leading coefficient satisfies \(\rho^q=\rho\) by comparing derivatives. Use \(\rho=0\) elsewhere on \(D\). A solution with no poles is constant and then zero. Evaluation is therefore injective, and the differential equation is additive over \(\mathbf F_q\). The residue theorem for \(h_1\cdots h_{q-1}\omega\) gives the product identity, since only the leading terms can contribute. Repeat one vector \(q-1\) times for the weight claim, and in the case \(q=4\) use \(v_1=v,\ v_2=v_3=w\) for the Hermitian pairing. Pullback and descent are immediate from the equation and the marked parameters.

If \(h\) vanishes at a mark its order must be divisible by \(p\), since differentiation would otherwise lower the order by one. This proves the simplified test for \(q=p\).

## Counting and recovering the map

At each mark the evaluation on \(A\) has a kernel of dimension at least one over \(\mathbf F_q\). Thus some line has a section vanishing there. If all lines are good this accounts for at least \(q+1\) zeros with multiplicity at each mark. The total available is exactly \((q+1)\deg L=(q+1)\deg D\). This forces the partition and all multiplicities, and the converse is immediate.

Write \(h=t/s,\ k=u/s\). We have
\[
                 \frac{W(t,u)}{s^q}=h k^q-k h^q
                     =\frac{t u^q-u t^q}{s^{q+1}} .
\]
The numerator on the right is, up to scalar, the product over the \(q+1\) lines. It is not identically zero by independence over \(\mathbf F_q\). Thus the partition implies constancy and absence of common zeros. Conversely, given both these properties, only one line vanishes at each mark, and the product identity gives order \(q+1\) for that line.

Assume constancy and allow common zeros. The ratio \(f=s/t\) has \(df=-t^{q-2}\ne0\), and \(y=u/t\) has \(y^q-y=c f^{q+1}\). The target is smooth of degree \(q+1\). On it \(df\) has divisor \(q-2\) times the hyperplane divisor at infinity by adjunction. The pullback of that hyperplane divisor is \(\operatorname{div}t-B\), since the common divisor of the three coordinates is reduced and equals \(B\) by simplicity of \(s\). Comparing differentials gives the claimed different.

Conversely start with a finite étale map to the equation with \(c=1\). Use \(t\) for the homogenizing coordinate, \(s=ft,\ u=yt\). Identify \(t^{q-2}=-df\) by adjunction. The fibre over zero is simple and \(f\) has pole order \(q\) at the unique infinite point where \(t\) has order \(q+1\), so \(s\) has only simple zeros. The equations for \(V_s\) follow from \(dy=-f^q df\). The case \(q=4\) uses the [free cyclic quintic quotient](../tango/generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md#converse-and-the-canonical-theta-characteristic).

## Uniqueness with one line fixed

Choose a zero of \(t\). In the marked parameter \(h=a z^q+\cdots\) with \(a\ne0\). For any partner \(u\) the constant \(c\) equals \(a\rho\) where \(\rho\in\mathbf F_q^\times\) is the pole coefficient of \(k\). Hence rescaling one of two partners over \(\mathbf F_q\) makes their constants agree. Subtracting the two equations for \(y\) then makes their difference a constant in \(\mathbf F_q\). This proves uniqueness, also on a common refinement. The field obtained by adjoining \(y\) is Galois with a subgroup of the translation group and is étale when it occurs inside an étale extension.

Finally use \(s=-S,\ t=T\) in the [Gauss construction](two_gauss_steps_and_the_local_scalar_for_hermitian_covers.md). At the poles of \(S/T\) the orders are one and \(q+1\), respectively. Elsewhere zeros of \(S\) are simple by the derivative formula.

# Two Gauss steps and the local scalar for Hermitian covers

Let \(q=p^e>2\), and let \(Y\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic \(p\). Assume \(q=3\) or that some finite étale level has a [Tango structure](affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md). This includes **every curve in characteristic two**.

On some connected finite étale \(X\to Y\) take a line \(L\) with \(L^{q-2}=K_X\). Write
\[
           [a,b]^q=W(a,b)=a\,db-b\,da
\]
when this root exists in \(H^0(L)\). A Gauss step takes a plane of sections (a three-dimensional space) to the span of these roots, requiring the Wronskians to have no common zero.

## Construction

There exist sections \(T,S,U,V\) of \(L\) for which **all six brackets exist**, with
\[
 [T,S]=T,\qquad [T,U]=-S,\qquad [S,U]=-V .
\]
They give two consecutive Gauss steps
\[
 \langle T,S,U\rangle\longrightarrow\langle T,S,V\rangle
       \longrightarrow\langle T,Z,[S,V]\rangle,\qquad Z=[T,V].
\]
The three planes generate \(L\), the first two give immersions locally on the source, and their normalized images coincide up to isomorphism. The maps to that normalization are étale.

There is a reduced divisor \(D\) with \(\operatorname{div}T=(q+1)D\). Both \(S,Z\) have order one there. The function \(f=S/T\) has pole divisor \(qD\), with \(df=T^{q-2}\). At the poles the completed equations are
\[
                 y^q-y=A_P f^{q+1}+B_P f,\qquad A_P\ne0 .
\]

* With a Tango structure the construction gives \(B_P=0\) **at every pole**, using the [monomial construction](../quotient_geometry/tame_covers/one_branch_maps_with_monomial_local_equations_on_tango_towers.md).
* For \(q=3\) without the Tango hypothesis, \(L=K_X\) and all four sections are regular exact differentials. The quadratic term is gone everywhere. A linear term can remain. Each equation individually becomes Hermitian by an affine change of \(f\).

One can moreover make all three planes immersive and birational onto their images, with the last having generic orders \(0,1,2\). Thus the two steps alone allow an example where a third is impossible for these very planes.

## The remaining condition

In these constructions the leading class is read from the **second** Gauss step,
\[
                 (Z/S)(P)^{q^2}=(-1)^q A_P^{q-1}.
\]
In the monomial construction, constancy of \(Z/S\) on \(D\) therefore suffices for a common étale cover with \(H_q:y^q-y=x^{q+1}\). A final étale step of degree dividing \(q\) suffices. If the second step even keeps the pencil \(\langle T,S\rangle\), all three planes coincide and \(X\) itself maps étale to \(H_q\).

For any \(q>2\), sharing a finite étale cover with \(H_q\) is equivalent to obtaining the displayed bracket and divisor conditions on some level with \(V\in\langle T,S,U\rangle\). One may equivalently ask for \(V=U\). This last criterion needs no prior Tango hypothesis.

[Proof](../../Proofs/cartier_and_spin/two_gauss_steps_and_the_local_scalar_for_hermitian_covers.md)

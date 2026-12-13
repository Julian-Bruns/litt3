# Coincidences force a character of large order

Version 1, 19 November 2026. Let \(u:C\to Y\) be a nonconstant map of smooth projective connected curves over any algebraically closed field, with \(\deg u=d\) and \(g(Y)=h\ge2\). Let a finite group \(G\) act on \(C\), and let \(H=\{g:u\circ g=u\}\). Write \(U=u^*\) for the degree-one pullback correspondence, with adjoint \(U^\dagger=u_*\). For every subgroup \(T\le G\), its averaging projector \(e_T\) satisfies
\[
 0\le\frac{\|e_T U\|^2}{\|U\|^2}
 \le \frac1h+\left(1-\frac1h\right)\frac{|T\cap H|}{|T|},
 \qquad \|U\|^2=\operatorname{Tr}(U^\dagger U)=2hd .
\]
Use the Hermitian extension of the positive Rosati trace form in characteristic zero. For a cyclic subgroup \(S=\langle s\rangle\) write \(M=[S:S\cap H]\). Among the characters \(\chi\) of \(S\) active on \(U\), meaning \(e_\chi U\ne0\), at least one satisfies
\[
 \log\operatorname{ord}(\chi)\ \ge\
 \left(1-\frac1h\right)\!
 \sum_{\ell^a\parallel M}
 \left(a-\sum_{j=1}^a\ell^{-j}\right)\log\ell
 \ \ge\ \frac{h-1}{2h}\log M .
\]
In particular if \(G\) is abelian and acts effectively on the map, some active character of \(G\) has order at least \((\exp G)^{(h-1)/(2h)}\). More generally the cyclic assertion applies inside arbitrary first covering groups, including wild groups. Both bounds concern the pullback of the actual map.

[Proof](../../Proofs/recognition/coincidence_bounds_on_character_orders_of_actual_maps.md).

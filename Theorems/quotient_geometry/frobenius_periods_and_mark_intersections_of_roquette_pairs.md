# Frobenius periods and marked elliptic charts for Roquette pairs

Put \(h_j=(5^j+1)/2\) and \(L_j=5^j-2\). For any \(m<n\) the following properties describe families of Roquette pairs.

1. Every nontrivial harmonic character at endpoint \(j\) has Frobenius period \(2j\) exactly when \(j\) is a power of two. Both endpoints have that property and even exponents exactly for \((m,n)=(2^a,2^b)\) with \(1\le a<b\). Their harmonic orders are coprime. More generally the greatest common divisor of \(h_m,h_n\) is \(h_{\gcd(m,n)}\) if their exponents have the same \(2\)-adic valuation, and one otherwise. Requiring a single rational packet of nontrivial harmonic characters at each endpoint adds precisely the two prime-order conditions \(h_m,h_n\) prime.

2. The harmonic ordinary elliptic curve over \(\mathbf F_5\) gives marked charts at every exponent. With full rational two-torsion and Frobenius \(\pi\), write \(M_j=(\ker((\pi^j-1)/2)\cup\ker((\pi^j+1)/2))\setminus\{O\}\). Then \(M_m\cap M_n=M_{\gcd(m,n)}\). On any common scheme atlas of these two ordinary charts the invariant differential pullbacks are independent. For all even \(m=2r,\ n=2s\), the common supersingular chart on \(E:y^2=x^3+1\) instead has double marks
   \[
   N_t=(E[(5^t-1)/2]\cup E[(5^t+1)/2])\setminus\{O\},\qquad t=r,s .
   \]
   Here \(N_r\cap N_s=N_{\gcd(r,s)}\). In either presentation, common scheme atlases and common finite étale covers of the two Roquette curves give one another after connected étale base changes.

3. Full affine independence of the \(L_n\)-phase roots occurs exactly when \(L_n\) is prime and \(5\) generates \((\mathbf Z/L_n)^\times\). For one matched point with descending differential it [controls phase multiplicities](irreducible_phase_cyclotomy_controls_multiplicities_modulo_p.md) modulo five. It is incompatible with \(n=2^{2a}\), \(a\ge1\), where \(7\mid L_n\).

[Proof and arithmetic characterizations](../../Proofs/quotient_geometry/frobenius_periods_and_mark_intersections_of_roquette_pairs.md)

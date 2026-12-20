# Tameness and Hurwitz bounds for effective orbifold atlases in large characteristic

Work over an algebraically closed field \(k\) of characteristic \(p>0\). Let \(\mathcal S/k\) be a smooth proper connected [effective orbifold curve](../../Definitions/orbifolds.md). Suppose there are integers \(g_0\ge2\) and \(n\ge1\) satisfying
\[
 n\deg\omega_{\mathcal S}=2(g_0-1),\qquad e\mid n\quad\text{for every inertia order }e\text{ of }\mathcal S.
\]
For any representable finite étale curve atlas \(X\to\mathcal S\) from a smooth projective connected curve of genus \(g_0\), its degree \(n=\deg(X/\mathcal S)\) satisfies these conditions. More generally, if \(X_i\to\mathcal S\) are such atlases from smooth projective connected hyperbolic curves with \(\gcd_i(g(X_i)-1)=g_0-1\), then \(\deg(X_i/\mathcal S)=n(g(X_i)-1)/(g_0-1)\) for one integer \(n\) satisfying the same conditions.

## Absence of wild inertia and the classical Hurwitz bound

1. **Linear characteristic threshold.** If
   \[
     p > 12(g_0-1),
   \]
   then **\(\mathcal S\) is purely tame** (every inertia order \(e\) is prime to \(p\)) and
   \[
     n \le 84(g_0-1).
   \]
   In particular, for every smooth projective connected curve \(X/k\) of genus \(g\ge2\) in characteristic \(p>12(g-1)\), every representable finite étale effective orbifold atlas \(X\to\mathcal S\) is purely tame and has degree at most \(84(g-1)\).

2. **Sharp bounds for genus two and coprime genus defects for every \(p\ge5\).** Take \(g_0=2\), so \(n\deg\omega_{\mathcal S}=2\) and \(e\mid n\) for every inertia order \(e\). For every prime \(p\ge7\) no wild inertia subgroup of \(\mathcal S\) has order at least \(p^2\), and the sharp upper bound on \(n\) is:

| Characteristic \(p\) | Sharp bound on \(n\) | Wild inertia structure |
| --- | --- | --- |
| \(p=5\) | \(n\le 42000\) | Attained ([genus-two bound in char 5](genus_two_orbifold_bound_characteristic_five.md)) |
| \(p=7\) | \(n\le 336\) | Nine wild signatures, all with \(I_1\cong C_7\), \(b\in\{1,2,4\}\); attained by \(R_7/C_2\) |
| \(p=11\) | \(n\le 660\) | Three wild signatures \((n;e,m)=(165;55,3),(330;110,6),(660;220,12)\), all with \(I_1\cong C_{11}\), \(b=2\); attained by \(R_{11}/V_4\) |
| \(p\ge 13\) | \(n\le 84\) | Purely tame (no wild signatures exist) |

   Here \(R_p:y^2=x^p-x\) is the Roquette curve, and the threshold \(p>12(2-1)=12\) is sharp.

## Automorphism groups of Galois étale covers and cored spans

3. **Unconditional Hurwitz bound on arbitrary Galois covers.** Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) in characteristic \(p>12(g-1)\) (in particular, \(p\ge13\) when \(g=2\)). For **every** connected finite étale Galois cover \(D\to X\) (of unrestricted degree, possibly divisible by arbitrarily high powers of \(p\)):
   * every \(p\)-subgroup of \(\operatorname{Aut}_k(D)\) acts **freely** on \(D\) (equivalently, every point stabilizer in \(\operatorname{Aut}_k(D)\) has order prime to \(p\));
   * \([\operatorname{Aut}_k(D):\operatorname{Aut}_k(D/X)]\le 84(g-1)\), and hence
     \[
       |\operatorname{Aut}_k(D)|\le 84\bigl(g(D)-1\bigr).
     \]

4. **Single-weight core detection and uniform partner bounds.**
   * If \(p>12(g_0-1)\) and \(X\leftarrow Z\to Y\) is an actual finite étale span of smooth projective connected hyperbolic curves with \(\gcd(g(X)-1,g(Y)-1)=g_0-1\), then the span has a core if and only if the shared canonical tensors of weight \(42\) have dimension at least two; in that case their ratios generate the full common field.
   * For every \(g\ge2\) with \(p>12(g-1)\), and for \(g=2\) with every \(p\ge5\), there is an explicit constant \(L(g,p)\) (depending only on \(g\) when \(p>12(g-1)\)) such that for every smooth projective connected curve \(X/k\) of genus \(g\), at most \(L(g,p)\) isomorphism classes of genus-\(g\) curves share a cored finite étale cover with \(X\). In particular, every compact common-cover class containing a curve of genus \(g\) contains at most \(L(g,p)\) isomorphism classes of curves of genus \(g\).

[Proof](../../Proofs/towers/tame_orbifold_hurwitz_bound_in_large_characteristic.md)

# Complete exclusion of twelve-point branch splits and small-split Cartier rigidity on \(R_{125}\)

No étale double \(V \to R_{125} : y^2 = x^{125} - x\) defined by a twelve-point branch subset \(S \subset \mathbf P^1(\mathbf F_{125})\) admits a finite étale map \(V \to B\) to the Bolza curve \(B : y^2 = x^5 - x\), in any degree and with no hypothesis on the monodromy of the Bolza leg.

The proof requires no twelve-point census and establishes three general characteristic-\(5\) structural theorems for small branch splits \(S \subset \mathbf P^1(\mathbf F_{125})\) of size \(|S| = 2g + 2\) (with \(Y : v^2 = G(x)\) of genus \(g\), \(\deg G = 2g + 1\), and complementary factor \(Y' : z^2 = H(x) := (x^{125} - x)/G(x)\) of genus \(61 - g\)):

1. **Exact complementary Cartier kernel for all \(|S| \le 26\) (\(1 \le g \le 12\)).** For every subset \(S \subset \mathbf P^1(\mathbf F_{125})\) with \(1 \le g \le 12\),
   \[
   \ker\bigl(\mathcal C_5(Y')\bigr) = \Bigl\{ v^5 \bigl(B_0(x^5) + x B_1(x^5)\bigr) \frac{dx}{y} \;:\; 5 \deg B_0 \le 58 - 5g,\; 5 \deg B_1 + 1 \le 58 - 5g \Bigr\},
   \]
   so \(a(Y') = \max(0, 24 - 2g)\). In particular, for every \(26\)-point subset \(S \subset \mathbf P^1(\mathbf F_{125})\) (\(g = 12\)), \(a(Y') = 0\) and the complementary genus-\(49\) curve \(Y'\) is automatically ordinary.

2. **Universal Hankel-apolarity rank-\(3\) theorem for the Cartier-pairing matrix \(M_{34}\).** For every smooth hyperelliptic curve \(Y : v^2 = G(x)\) of genus \(g \ge 2\) over \(\overline{\mathbf F}_5\) and every \(k(x^5)\)-linearly independent pair \(\omega_b = r_b(x) \frac{dx}{v} \in \ker(\mathcal C_5(Y))\) (\(b = 1, 2\); automatic whenever \(g \le 5\)), let \(M_{34}(G; r_1, r_2)\) be the \(3 \times 4\) matrix of Cartier blocks \(Q_{b,k} = \mathcal C_5(x^k r_b G^2 \, dx)\) (\(1 \le k \le 4\)). If \(\operatorname{rk}(M_{34}) \le 2\), then there exists a primitive polynomial \(P(x) = a(x^5) x + b(x^5) \in \overline{\mathbf F}_5[x]\) (\(a \ne 0\), \(\gcd(a, b) = 1\)) such that \(P(x)^2 \mid r_b(x) G(x)^2\) for \(b = 1, 2\), \(\deg P \le \lfloor (10g + 1 - 5 \deg \gcd(G, r_1, r_2))/4 \rfloor\), and \(G_2 := G / \gcd(G, P)\) satisfies \(G_2^3 \mid r_1, r_2\) (hence \(\deg G_2 \le \lfloor (g - 2)/3 \rfloor\)). In particular, whenever \(G \mid (x^{125} - x)\) has genus \(g \in \{3, 4, 5\}\) (\(|S| \in \{8, 10, 12\}\)), \(\operatorname{rk}(M_{34}) = 3\) holds unconditionally.

3. **All-split cubic Bolza descent for \(|S| \le 20\) (\(g \le 9\)) and complete \(12\)-point exclusion.** For every \(S \subset \mathbf P^1(\mathbf F_{125})\) with \(1 \le g \le 12\) and every two-plane \(P_Y = \langle \omega_1, \omega_2 \rangle \subset \ker(\mathcal C_5(Y))\), both Cartier-pairing systems (\(\chi_{Y'}\) on \(\ker \mathcal C_5(R_{125})\) and \(\chi_R\) on \(\ker \mathcal C_5(Y')\)) collapse to \(M_{34}\), whose four \(3 \times 3\) minors are divisible by \(G(x)\). Whenever \(\operatorname{rk}(M_{34}) = 3\), the primitive syzygy \((\Sigma_1, \Sigma_2)\) has degree \(d_S \le g - 2\). For all \(g \le 9\) (\(|S| \le 20\)), \(10(12 - d_S) > 5(g - 1)\) forces \(E_{i,2} \equiv 0\), so any separating map \(h : V \to B\) with \(Y\)-trace \(P_Y\) forces a separating map \(f_Y : Y \to B\) (which automatically descends to a separable rational map \(\phi : \mathbf P^1 \to \mathbf P^1\) of degree \(d = \deg(f_Y) \le g - 1\)) and, if \(h\) is étale, satisfies the parameter-free congruence
   \[
   (r_1 \mathrm{Sig}_2 - r_2 \mathrm{Sig}_1)^2 \cdot \Bigl[ G (\mathrm{Sig}_1 \mathrm{Sig}_2^5 - \mathrm{Sig}_1^5 \mathrm{Sig}_2) W_R^2 - 4 (r_1 \mathrm{Sig}_2^5 - \mathrm{Sig}_1^5 r_2)^2 \Bigr] \equiv 0 \pmod{H(x)}.
   \]
   At \(g = 5\) (\(|S| = 12\)), every such \(\phi\) of degree \(d \in \{2, 3, 4\}\) is forced into \(\mathbf F_{125}(x)\): all \(84\) degree-\(2\) \(\mathbf F_{125}\)-split covers fail the mod-\(H\) congruence, and every degree-\(3\) (Profiles 3A, 3B) and degree-\(4\) (Profiles 4a–4d) cover fails \(\mathbf F_{125}\)-rationality of its twelve odd-ramification points.

[Proof](../../../Proofs/quotient_geometry/tame_covers/twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md)

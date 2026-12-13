"""Exact exclusion of two-primary points from one genus-two Raynaud divisor."""
load('cartier_membership.sage')
load('two_power_arithmetic.sage')
load('project_to_mumford_u.sage')

def projected_open(p, exclusions):
    return prod(factor for factor, _ in p.factor() if not factor.divides(exclusions))

def check_low_torsion():
    # Frob^5 fixes J[2] from the Weierstrass points, hence Frob^10 fixes J[4].
    F = GF(5^10,'low',modulus='random')
    ring, ff, J = curve_ring(F)
    order = jacobian_order(F.degree())
    cap = 2^order.valuation(2)
    odd = order//cap
    generators = {J(0)}
    set_random_seed(314159)
    for _ in range(1000):
        q = F.random_element()
        roots = (ring.gen()^2-ff(q)).roots(multiplicities=False)
        if not roots:
            continue
        xpoint = J([ring.gen()-q,ring(roots[0])])
        ppoint = odd*xpoint
        if ppoint in generators:
            continue
        new = set(generators)
        kpoint = ppoint
        while kpoint not in generators:
            new.update(g+kpoint for g in generators)
            kpoint += ppoint
        generators = new
        if len(generators) == cap:
            break
    assert len(generators) == cap
    failures = [P for P in generators if on_theta(ff,P[0],P[1])]
    print('Low field Sylow group:',cap,'Theta points:',failures,flush=True)
    assert not failures

def check_weierstrass_boundary():
    ring,ff,J = curve_ring(K)
    for branch, cpoly in boundary_polynomials(ff):
        if branch is not None and branch != a:
            continue
        bad = []
        for factor,multiplicity in cpoly.factor():
            if not power_of_two(factor.degree()):
                continue
            F,emb,root = adjoining_root(K,factor)
            ring1,ff1,J1 = curve_ring(F)
            z0 = F(root).frobenius(-1)
            if ff1(z0) == 0:
                continue
            E,emb2,_ = extension_for_square(F,ff1(z0))
            ring2,ff2,J2 = curve_ring(E)
            data = boundary_divisors(ff2,None if branch is None else emb2(emb(branch)),emb2(root))
            for uB,vB in data:
                if is_two_primary(E,uB.list(),vB.list()):
                    bad.append((uB,vB))
        print('Weierstrass boundary',branch,'degrees',[(q.degree(),m) for q,m in cpoly.factor()],
              'Theta points of 2-power order:',bad,flush=True)
        assert not bad

def check_other_boundary():
    br = u2.resultant(f2)
    degree_two_boundary = [
        ('constant v', projected_open(A,br), R(theta_polynomial(P(1))), 1),
        ('zero f1', projected_open(A,br), R(theta(-s/2)), 2),
        ('Kummer projection', projected_open(D,A*br), E, 3),
    ]
    for label, p, q, chart in degree_two_boundary:
        if p.degree() == 0:
            continue
        tested = 0
        for F,emb,sv,tv in bivariate_2_power_points(K,p,q):
            ev = lambda c: bivariate_eval(c,sv,tv,emb)
            if ev(br)==0:
                continue
            f0value = ev(R(rem[0]))
            if chart == 1:
                assert ev(A) == 0
                assert not test_mumford_u(F,sv,tv,1,0,f0value)
                tested += 1
            if chart == 2:
                assert ev(A) == 0
                wv = -sv/2
                if wv^2 == tv:
                    continue
                assert not test_mumford_u(F,sv,tv,wv,1,f0value/(wv^2-tv))
                tested += 1
            if chart == 3:
                if not ev(A):
                    continue
                UU = PolynomialRing(F,'vcoord')
                cand = ev(A)*UU.gen()^2+ev(B)*UU.gen()+ev(C)
                for fac,_ in cand.factor():
                    if not power_of_two(fac.degree()):
                        continue
                    F2,emb2,wv = adjoining_root(F,fac)
                    if emb2(sv)+2*wv == 0:
                        continue
                    sq = emb2(ev(A))/(emb2(sv)+2*wv)
                    assert not test_mumford_u(F2,emb2(sv),emb2(tv),wv,1,sq)
                    tested += 1
        print('Other boundary',label,'orbits checked:',tested,flush=True)

def check_intersections():
    for active, d in enumerate([xx-a, (xx-a)*(xx-a^5), (xx-a)*(xx-a^(5^2))]):
        for comp in comps:
            cert = translated_equation(d,comp)
            if cert is None:
                continue
            equation,extra_exclusions = cert
            assert equation
            total_exclusions = boundary*prod(extra_exclusions)
            count = 0
            for F,emb,sv,tv in bivariate_2_power_points(K,comp,equation):
                ev = lambda c: bivariate_eval(c,sv,tv,emb)
                if ev(total_exclusions) == 0:
                    continue
                wv = -ev(E)/ev(D)
                sq = ev(A)/(sv+2*wv)
                assert not test_mumford_u(F,sv,tv,wv,1,sq)
                count += 1
            assert count == (7, 1, 1)[active]
            print('Interior orbit', active, 'residue orbits checked:', count, flush=True)

check_low_torsion()
check_weierstrass_boundary()
check_other_boundary()
from sys import argv
if '--boundary-only' not in argv:
    check_intersections()
    print('Raynaud Theta contains no geometric points of 2-power order.')

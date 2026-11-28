"""Dense polynomials modulo powers of the uniformizer pi, with pi**4 = -5."""

from sage.all import GF, Integers, PolynomialRing, QQ


class RamifiedPolynomialRing:
    def __init__(self, precision):
        self.precision = precision
        self.ground = PolynomialRing(Integers(5**precision), "z")
        self.residue = PolynomialRing(GF(5), "z")

    def zero(self):
        return self.from_ground(self.ground.zero())

    def one(self):
        return self.from_ground(self.ground.one())

    def gen(self):
        return self.from_ground(self.ground.gen())

    def __call__(self, value):
        if isinstance(value, RamifiedPolynomial):
            return value
        if isinstance(value, list):
            return self.from_ground(self.ground(value))
        value = QQ(value)
        denominator = value.denominator()
        loss = int(denominator.valuation(5))
        scalar = self.ground.base_ring()((-1)**loss * value.numerator()) / (denominator // 5**loss)
        return self.from_ground(self.ground(scalar), 4*loss)

    def from_ground(self, value, shift=0):
        return RamifiedPolynomial(self, (value, *(self.ground.zero(),)*3), shift)

    def uniformizer(self):
        zero = self.ground.zero()
        return RamifiedPolynomial(self, (zero, self.ground.one(), zero, zero))


class RamifiedPolynomial:
    """Four modular coefficient polynomials with a shared power of pi below."""

    def __init__(self, ring, parts, shift=0):
        self.ring = ring
        self.parts = tuple(parts)
        self.shift = shift

    def __bool__(self):
        return any(self.parts)

    def degree(self):
        return max(part.degree() for part in self.parts)

    def parent(self):
        return self.ring

    def __getitem__(self, index):
        return RamifiedPolynomial(self.ring, (self.ring.ground(p[index]) for p in self.parts), self.shift)

    def truncate(self, degree):
        return RamifiedPolynomial(self.ring, (p.truncate(degree) for p in self.parts), self.shift)

    def derivative(self):
        return RamifiedPolynomial(self.ring, (p.derivative() for p in self.parts), self.shift)

    def subst_fifth(self):
        return RamifiedPolynomial(
            self.ring,
            (self.ring.ground({5*i: c for i, c in part.dict().items()}) for part in self.parts),
            self.shift,
        )

    def _rescale(self, shift):
        turns, slots = divmod(shift-self.shift, 4)
        ground = self.ring.ground
        scale = ground.base_ring()(-5)**turns
        result = [ground.zero()] * 4
        for i, part in enumerate(self.parts):
            result[(i+slots)%4] = part * scale * (-5 if i+slots >= 4 else 1)
        return result

    def __add__(self, other):
        other = self.ring(other)
        shift = max(self.shift, other.shift)
        return RamifiedPolynomial(
            self.ring,
            (left+right for left, right in zip(self._rescale(shift), other._rescale(shift))),
            shift,
        )

    __radd__ = __add__

    def __neg__(self):
        return RamifiedPolynomial(self.ring, (-p for p in self.parts), self.shift)

    def __sub__(self, other):
        return self + (-self.ring(other))

    def __rsub__(self, other):
        return self.ring(other) - self

    def __mul__(self, other):
        other = self.ring(other)
        result = [self.ring.ground.zero()] * 4
        for i, left in enumerate(self.parts):
            if left:
                for j, right in enumerate(other.parts):
                    if right:
                        result[(i+j)%4] += left*right * (-5 if i+j >= 4 else 1)
        return RamifiedPolynomial(self.ring, result, self.shift+other.shift)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        result = self.ring(1)
        power = self
        while exponent:
            if exponent & 1:
                result *= power
            exponent //= 2
            if exponent:
                power *= power
        return result

    def __truediv__(self, other):
        if isinstance(other, RamifiedPolynomial):
            assert other.parts == self.ring.uniformizer().parts and other.shift == 0
            return RamifiedPolynomial(self.ring, self.parts, self.shift+1)
        return self * self.ring(1 / QQ(other))

    def quo_rem(self, divisor):
        assert not any(divisor.parts[1:]) and divisor.shift == 0
        pairs = [part.quo_rem(divisor.parts[0]) for part in self.parts]
        return tuple(RamifiedPolynomial(self.ring, values, self.shift) for values in zip(*pairs))

    def __mod__(self, divisor):
        return self.quo_rem(divisor)[1]

    def __floordiv__(self, divisor):
        return self.quo_rem(divisor)[0]

    def inverse_mod(self, modulus):
        assert not any(self.parts[1:] + modulus.parts[1:]) and self.shift == modulus.shift == 0
        value, divisor = self.parts[0], modulus.parts[0]
        residue = self.ring.residue
        inverse = residue(list(map(int, value.list()))).inverse_mod(residue(list(map(int, divisor.list()))))
        inverse = self.ring.ground(list(map(int, inverse.list())))
        precision = 1
        while precision < self.ring.precision:
            inverse = (inverse*(2-value*inverse)) % divisor
            precision *= 2
        return self.ring.from_ground(inverse)

    def coefficient(self, index, field):
        pi = field.gen()
        value = sum(field(int(part[index])) * pi**j for j, part in enumerate(self.parts))
        return (value / pi**self.shift).add_bigoh(4*self.ring.precision-self.shift)


class QuarticRamifiedPolynomialRing(RamifiedPolynomialRing):
    """Exploit homogeneity in the grading deg(Z)=1, deg(pi)=-1 modulo four."""

    def from_ground(self, value, shift=0):
        support = value.dict()
        grade = next(iter(support), 0) % 4
        assert all(exponent % 4 == grade for exponent in support)
        compressed = self.ground({exponent//4: c for exponent, c in support.items()})
        return QuarticRamifiedPolynomial(self, (compressed, *(self.ground.zero(),)*3), shift, grade+shift)

    def uniformizer(self):
        zero = self.ground.zero()
        return QuarticRamifiedPolynomial(self, (zero, self.ground.one(), zero, zero), 0, -1)


class QuarticRamifiedPolynomial(RamifiedPolynomial):
    def __init__(self, ring, parts, shift, grade):
        super().__init__(ring, parts, shift)
        self.grade = grade % 4

    def residue(self, part):
        return (self.grade + part - self.shift) % 4

    def degree(self):
        return max(
            (4*p.degree()+self.residue(i) for i, p in enumerate(self.parts) if p),
            default=-1,
        )

    def _raw_coefficient(self, index, part):
        remainder = index-self.residue(part)
        return self.parts[part][remainder//4] if remainder >= 0 and remainder % 4 == 0 else 0

    def __getitem__(self, index):
        return QuarticRamifiedPolynomial(
            self.ring, (self.ring.ground(self._raw_coefficient(index, j)) for j in range(4)),
            self.shift, self.grade-index,
        )

    def truncate(self, degree):
        return QuarticRamifiedPolynomial(
            self.ring, (p.truncate(max(0, (degree-self.residue(i)+3)//4)) for i, p in enumerate(self.parts)),
            self.shift, self.grade,
        )

    def derivative(self):
        t = self.ring.ground.gen()
        result = []
        for i, part in enumerate(self.parts):
            r = self.residue(i)
            derivative = 4*part.derivative()
            result.append(r*part+t*derivative if r else derivative)
        return QuarticRamifiedPolynomial(self.ring, result, self.shift, self.grade-1)

    def subst_fifth(self):
        return QuarticRamifiedPolynomial(
            self.ring,
            (self.ring.ground({5*k+self.residue(i): c for k, c in part.dict().items()})
             for i, part in enumerate(self.parts)),
            self.shift, self.grade,
        )

    def __add__(self, other):
        other = self.ring(other)
        shift = max(self.shift, other.shift)
        assert self.grade == other.grade or not self or not other
        grade = self.grade if self else other.grade
        return QuarticRamifiedPolynomial(
            self.ring,
            (left+right for left, right in zip(self._rescale(shift), other._rescale(shift))),
            shift, grade,
        )

    __radd__ = __add__

    def __neg__(self):
        return QuarticRamifiedPolynomial(self.ring, (-p for p in self.parts), self.shift, self.grade)

    def __mul__(self, other):
        other = self.ring(other)
        result = [self.ring.ground.zero()] * 4
        for i, left in enumerate(self.parts):
            if left:
                for j, right in enumerate(other.parts):
                    if right:
                        product = left*right
                        if self.residue(i)+other.residue(j) >= 4:
                            product = product.shift(1)
                        result[(i+j)%4] += product * (-5 if i+j >= 4 else 1)
        return QuarticRamifiedPolynomial(self.ring, result, self.shift+other.shift, self.grade+other.grade)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, RamifiedPolynomial):
            assert other.parts == self.ring.uniformizer().parts and other.shift == 0
            return QuarticRamifiedPolynomial(self.ring, self.parts, self.shift+1, self.grade+1)
        return self * self.ring(1 / QQ(other))

    def quo_rem(self, divisor):
        assert not any(divisor.parts[1:]) and divisor.shift == 0
        pairs = [
            part.quo_rem(divisor.parts[0].shift(int(self.residue(i) < divisor.grade)))
            for i, part in enumerate(self.parts)
        ]
        quotient, remainder = zip(*pairs)
        return (
            QuarticRamifiedPolynomial(self.ring, quotient, self.shift, self.grade-divisor.grade),
            QuarticRamifiedPolynomial(self.ring, remainder, self.shift, self.grade),
        )

    def inverse_mod(self, modulus):
        assert not any(self.parts[1:] + modulus.parts[1:]) and self.shift == modulus.shift == 0
        residue = self.ring.residue
        value = residue({4*i+self.grade: int(c)%5 for i, c in self.parts[0].dict().items()})
        divisor = residue({4*i+modulus.grade: int(c)%5 for i, c in modulus.parts[0].dict().items()})
        inverse = self.ring(list(map(int, value.inverse_mod(divisor).list())))
        precision = 1
        while precision < self.ring.precision:
            inverse = (inverse*(2-self*inverse)) % modulus
            precision *= 2
        return inverse

    def coefficient(self, index, field):
        pi = field.gen()
        value = sum(field(int(self._raw_coefficient(index, j))) * pi**j for j in range(4))
        return (value / pi**self.shift).add_bigoh(4*self.ring.precision-self.shift)

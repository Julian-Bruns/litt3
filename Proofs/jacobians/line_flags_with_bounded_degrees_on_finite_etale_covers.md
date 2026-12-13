# Proof by removing a line from the appropriate end

[Statement](../../Theorems/jacobians/line_flags_with_bounded_degrees_on_finite_etale_covers.md)

Subtract \(t\) times the rank from every normalized degree. We call the result the degree in this proof. The two sums in the criterion are the largest degree of a subbundle and the largest negative degree of a quotient, allowing zero. The [Harder–Narasimhan filtration pulls back](../quotient_geometry/slopes_and_subbundles_of_frobenius_algebra_representations_are_universal.md#separable-descent-facts), so these bounds persist. Refine this filtration by treating each semistable piece separately. Each has degree in \((-b,b)\).

## The induction step

For a semistable piece of rank \(s\ge2\) and degree \(d\), use the dual with opposite centre if necessary so that \(-b<d\le0\). Choose \(a\) just above
\[
                     a_0=\frac{(s-1)b-d}{s}<b
\]
with \(a<b\). After increasing the degree of the cover, take a line \(L\) of degree \(-a\). The actual normalized slope of \(E\otimes L^{-1}\) is \(d/s+a>(1-1/s)b\). The [uniform generation theorem](changing_the_base_while_preserving_a_finite_etale_action.md) applies. On the resulting level a general section is nowhere zero, since vanishing at a moving point has codimension at least \(s-1>0\). Thus we obtain \(L\subset E\) as a subbundle.

A rank-\(j\) subbundle of \(E/L\) lifts to a rank-\((j+1)\) subbundle of \(E\), so its degree is at most
\[
                 a+(j+1)d/s\le (1-1/s)b+(a-a_0).
\]
It is also at most \(a<b\). A rank-\(j\) quotient has degree at least \(jd/s>-(1-1/s)b\). This proves the criterion for the remaining bundle. Split it into Harder–Narasimhan pieces and repeat. Reversing a dual flag and dualizing its factors returns a flag with the required degrees. Rank one needs no change.

## Bounds and choices

Start at \(t=\mu(E)\) for a semistable bundle of rank \(r\). At every step choose \(0<a-a_0<\delta b\) with \(2\delta<\epsilon\). The preceding estimates on subbundles and quotients bound the absolute degree of **each whole piece** entering any later step by \((1-1/r+\delta)b\). Indeed the sum of positive degrees and the absolute sum of negative degrees are separately bounded by this number. In rank \(s\le r-1\) the next line therefore costs in absolute degree at most
\[
                 (1-1/(rs)+2\delta)b .
\]
This covers rank one as well. The first line costs less than \((1-1/r+\delta)b\), proving the estimate. In rank three start with a subline. Every quotient of the remaining rank-two bundle has nonnegative degree, so the new pieces have nonnegative slope. If it is semistable of rank two its two lines lie within \((1/2+\delta)b\) of this slope. This gives the stated asymmetric interval.

To prescribe jets of the first subline, increase the initial level to separate the marked points, then increase it further, keeping one marked lift per point, until their total length, in normalized units, is less than \(a-a_0\). Choose local generators and apply interpolation and generation to \(E\otimes L^{-1}\) twisted down by the prescribed divisor. These give the required values on every sheet and arbitrary variation off that divisor, so the same dimension argument applies.

For uniformity, first clear the bounded denominators of the centres. At the start of each round, in ordinary degrees on the current curve the available gap \(b-|d|\) is at least one, using the current genus minus one for \(b\). One fixed degree increase makes room for an integral choice in each indicated open interval, including the prescribed accuracy. The uniform generation step works for every bundle of the bounded ranks at once. There are fewer rounds than the rank bound, and the [base-change theorem](changing_the_base_while_preserving_a_finite_etale_action.md) permits all the degree changes and generation steps while preserving the original actions.

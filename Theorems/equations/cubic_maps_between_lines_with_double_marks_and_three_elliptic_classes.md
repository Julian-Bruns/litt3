# Cubic maps between lines with double marks and three elliptic classes

Work over an algebraically closed field of characteristic different from two and three. A map of marked lines here has local degree equal to target order divided by source order at every point. Ordinary points have order one.

## The cubic test

Take \(4+3r\) distinct double marks. A degree-three map to a line with \(4+r\) double marks exists exactly as follows.

Choose four marks and put them at \(\infty,0,1,\lambda\). Partition the others into triples. For every triple let \(s_i\) be its elementary symmetric functions. The following polynomials, with the last two taken for **every** triple, must have a common root \(c\):
\[
 3c^4-4(1+\lambda)c^3+6\lambda c^2-\lambda^2=0,\qquad
 s_1c^2-2\lambda c-s_3=s_2c^2-2s_3c-\lambda^2=0 .
\]
Up to projectivity all such maps are
\[
             f_{\lambda,c}(u)=u\left(\frac{u-\lambda/c}{u-c}\right)^2 .
\]
The target marks are the four images and the values \(s_3/c^2\).

## A common cover in characteristic five

The three elliptic curves with
\[
                 j=1\quad\text{or}\quad j^2+j+2=0
\]
admit simultaneous maps from one smooth connected genus-thirteen curve, each of degree 48 with one uniformly double fibre and no other ramification. In particular their [once-double-marked atlases](../partners/one_marked_elliptic_atlases_and_bolza.md) share a common finite étale cover. The same class is represented by the seven double marks
\[
                  \{\infty\}\ \cup\ \{x:x^6+2x^4+2=0\}.
\]

Thus all three elliptic cases in this list admit the [two-step cycle at eight branch values](eight_branch_values_in_the_bolza_pencil_test.md) on an étale level. The elliptic joint image of that cycle still has \(j=1\). This does not decide whether the minimum is six.

[Proof](../../Proofs/equations/cubic_maps_between_lines_with_double_marks_and_three_elliptic_classes.md)

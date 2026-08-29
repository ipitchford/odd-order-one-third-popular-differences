# A three-layer obstruction for uniformly popular differences

**Anonymous — unrefereed candidate, 29 August 2026**

**Version DOI:** [10.5281/zenodo.22161245](https://doi.org/10.5281/zenodo.22161245)
**Source:** [GitHub repository](https://github.com/ipitchford/odd-order-one-third-popular-differences)

## Abstract

AIM Problem 1.18 asks whether a finite nonempty subset \(A\) of an abelian
group must have \(A-A\) equal to a subgroup or a union of three cosets whenever
every represented difference has more than \(|A|/3\) ordered representations.
We give a negative answer already in the odd cyclic group
\(\mathbb Z/21\mathbb Z\).  More generally, a three-layer construction shows
that for every \(\theta<2/5\) there is such a counterexample in an odd cyclic
group with \(r_A(d)>\theta|A|\) throughout \(A-A\).  This gives only a lower
obstruction: we do not claim that \(2/5\) is sufficient or sharp.
A targeted prior-art search found no direct statement of this construction,
but novelty remains unverified pending unaffiliated specialist review.

## 1. Source question

For a finite nonempty \(A\subseteq G\), write

\[
  r_A(d)=|\{(a,a')\in A^2:a-a'=d\}|,\qquad D=A-A.
\]

The final question in AIM Problem 1.18 (V. Lev) asks whether
\(r_A(d)>|A|/3\) for every \(d\in D\) forces \(D\) to be a subgroup or a union
of three cosets of a common subgroup.  The later published Croot–Lev Problem
7.14 records the neighbouring half-threshold question but omits this final
one-third question; we therefore use the AIM attribution here.

## 2. An eight-point counterexample

**Theorem 1.** In \(G=\mathbb Z/21\mathbb Z\), let

\[
 A=\{0,1,2,7,9,14,15,16\}.
\]

Then \(r_A(d)>|A|/3\) for every \(d\in A-A\), while \(A-A\) is neither a
subgroup nor a union of at most three cosets of a common subgroup.

**Proof.** Use the Chinese remainder isomorphism
\(\mathbb Z/21\mathbb Z\cong C_3\times C_7\).  Under it,

\[
 A=(C_3\times\{0\})\cup(\{0,1\}\times\{1\})
   \cup(C_3\times\{2\}).
\]

The quotient-layer differences are \(0,\pm1,\pm2\), all distinct in \(C_7\).
For each first coordinate, a difference in layer \(\pm2\) has 3
representations, one in layer \(\pm1\) has 4, and a central-layer difference
has 7 or 8.  Thus the representation spectrum on \(D=A-A\) is

\[
 3^{[6]},\quad 4^{[6]},\quad 7^{[2]},\quad 8^{[1]},
\]

where the exponent in brackets is the number of differences with that
multiplicity.  As a checksum,
\(6\cdot3+6\cdot4+2\cdot7+1\cdot8=64=|A|^2\).  In particular,
\(\min_{d\in D}r_A(d)=3>8/3\).

There are \(5\cdot3=15\) elements in \(D\).  Since 15 does not divide 21,
Lagrange's theorem shows that \(D\) is not a subgroup.  If \(D\) were a union
of \(t\leq3\) distinct cosets of a subgroup \(K\leq G\), then
\(15=t|K|\).  No divisor \(|K|\) of 21 satisfies this equation for
\(t\in\{1,2,3\}\).  Hence no such coset representation exists. \(\square\)

For direct inspection, the complete support and multiplicities in
\(\mathbb Z/21\mathbb Z\) are

```text
0:8  1:4  2:3  5:3  6:4  7:7  8:4  9:3
12:3  13:4  14:7  15:4  16:3  19:3  20:4
```

## 3. The three-layer family

**Proposition 2.** Let \(H\) be a finite abelian group of order \(h\), let
\(\varnothing\ne Y\subsetneq H\) have size \(m\), and let \(q\geq7\).  In
\(H\times C_q\), set

\[
 A=(H\times\{0\})\cup(Y\times\{1\})\cup(H\times\{2\}).
\]

Then

\[
 A-A=H\times\{0,\pm1,\pm2\},\qquad |A|=2h+m,
\]

and

\[
 \min_{d\in A-A}r_A(d)=\min(h,2m).
\]

Consequently the strict one-third condition holds precisely when
\(2h/5<m<h\).

**Proof.** Nonemptiness of \(Y\) makes every first coordinate occur in each of
the five quotient layers.  A difference in quotient layer \(2\) or \(-2\)
comes from the two full \(H\)-layers and has \(h\) representations.  A
difference in quotient layer \(1\) receives \(m\) representations from
\((Y,1)-(H,0)\) and \(m\) from \((H,2)-(Y,1)\), for a total of \(2m\); the
layer \(-1\) is identical.  For \(u\in H\), the central difference \((u,0)\)
has \(2h+r_Y(u)\geq2h\) representations, where
\(r_Y(u)=|\{(y,y')\in Y^2:y-y'=u\}|\).  This proves the minimum formula.
Finally,

\[
 \frac{\min(h,2m)}{2h+m}>\frac13
\]

holds exactly when both \(h>(2h+m)/3\) and \(2m>(2h+m)/3\), equivalently
\(m<h\) and \(m>2h/5\). \(\square\)

**Corollary 3.** For every real \(\theta<2/5\), there are an odd cyclic group
\(G\) and \(A\subseteq G\) such that \(r_A(d)>\theta|A|\) for every
\(d\in A-A\), while \(A-A\) is neither a subgroup nor a union of at most three
cosets of a common subgroup.

**Proof.** Choose an odd prime \(p\ne7\) satisfying
\(p>\theta/(2-5\theta)\), put \(H=C_p\), \(q=7\), and take any
\(Y\subset C_p\) of size \(m=(p+1)/2\).  Such primes exist because there are
arbitrarily large primes.  The ambient group \(C_p\times C_7\) is cyclic of
odd order \(7p\).  Proposition 2 gives

\[
 \frac{\min_{d\in A-A}r_A(d)}{|A|}
 =\frac{p}{2p+(p+1)/2}=\frac{2p}{5p+1},
\]

which tends to \(2/5\) from below and eventually exceeds \(\theta\).
Moreover, \(A-A\) has size \(5p\).  The only subgroup orders in \(C_{7p}\)
are \(1,7,p,7p\).  Thus \(5p\) is not a subgroup order, and it cannot equal
\(t|K|\) for any subgroup \(K\) and \(t\leq3\). \(\square\)

## 4. Scope and open boundary

The construction disproves the AIM one-third implication and every proposed
version with a universal threshold strictly below \(2/5\).  It does not decide
what happens at \(2/5\) or above, does not classify extremizers, and does not
claim that the \(C_{21}\) witness is smallest.  Those are separate problems.

## References

1. American Institute of Mathematics, *Palo Alto Problems*, Problem 1.18
   (V. Lev), 2004. <https://aimath.org/WWN/additivecomb/additivecomb.pdf>
2. E. Croot and V. F. Lev, “Open problems in additive combinatorics,” in
   *Additive Combinatorics*, CRM Proc. Lecture Notes 43 (2007), 207–233.
3. J. Hou, W. Li, and K. Yang, “Popular Differences and the Croot–Lev
   Half-Threshold Problem,” arXiv:2606.29297v1 (2026).

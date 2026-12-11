# Free-strip resolvent at long wavelength and across root transitions

For compression $\sigma$ in a Kirchhoff–Love plate of width $b$, rigidity $D$ and thickness $t$, the strip equation at $q\ne0$ is $D(\partial_y^2-q^2)^2w-\sigma t q^2w=p$. All statements below concern its linear inverse at fixed prestress. A Green matrix on distinct stations is positive definite in the coercive regime because point forces there are independent functionals on the energy space. Repeating a station gives an exact null vector in the sampled matrix.

## Why the small wave number is singular

Write $s=y-b/2$. At $q=0$ the kernel is $\operatorname{span}\{1,s\}$. On the $L^2$-orthogonal complement, $\int|f''|^2$ controls the $H^2$ norm. At zero stress condense that complement at fixed coefficients of $1,s$. Reflection makes the two-by-two condensed stiffness diagonal. Expansion in $q^2$ is valid near zero by the bounded inverse on the complement and its Neumann series. For the constant field the term at order $q^4$ minimizes
$$
 D\int_0^b[(f''-\nu)^2+1-\nu^2]\,dy
$$
over its order-$q^2$ correction $f$. The mean-free even quadratic with $f''=\nu$ attains the minimum. For the slope field the leading term is $2D(1-\nu)b q^2$ from its unit slope; its complementary correction starts at order $q^2$ and changes only higher terms. Hence the two condensed stiffnesses in these coordinates are $Db(1-\nu^2)q^4+O(q^6)$ and $2Db(1-\nu)q^2+O(q^4)$ at fixed width. A dense array of large entries can lose its stiff deformation modes when rounded even if its softest compliance is very accurate.

Exactly at $q=0$, the free problem is solvable only on loads with zero resultant and first moment. There the particular solution is $\int |y-z|^3\,dp(z)/(12D)$ with endpoint forces interpreted by limits. An arbitrary affine field may be added, or subtracted to impose two specified gauges. There is no inverse for a single unbalanced unit force at this wave number.

## Entire transfer formula

Use $x=y/b$, $k^2=q^2 b^2$, $\lambda=\sigma t q^2 b^4/D-k^4$. The dimensionless state $Y=(w,w_x,w_{xx},w_{xxx})$ advances by $E(x)=\exp(xA)$, with first three rows shifting to the next derivative and last row $(\lambda,0,2k^2,0)$. Define the boundary rows
$$
 H=\begin{pmatrix}-\nu k^2&0&1&0\\0&-(2-\nu)k^2&0&1\end{pmatrix},
 \quad U=\begin{pmatrix}1&0\\0&1\\\nu k^2&0\\0&(2-\nu)k^2\end{pmatrix},
 \quad j=(b^3/D)e_4,\quad M=HE(1)U .
$$
For a unit force at $\xi=z/b$, propagation of the source jump gives
$$
 G(y,z)=e_1^T\!\left[\mathbf1_{x\ge\xi}E(x-\xi)j
 - E(x)U M^{-1}H E(1-\xi)j\right].
$$
The two columns of $U$ span the homogeneous left boundary conditions. The right boundary conditions determine their amplitudes by a two-by-two determinant. The expression covers repeated, real and oscillatory transverse roots, including a zero root. At endpoints it is the interior-source limit, with shear signs $+1$ on the left and $-1$ on the right. $\det M=0$ is exactly the homogeneous eigencondition; a unit-load inverse generally has a pole. At $\nu=0,\ \sigma t=Dq^2$ the constant transverse mode gives an explicit example. At a simple buckling pole $\sigma_j$ the residue in the convention $(\sigma_j-\sigma)^{-1}$ is the outer product of the station values of its $G$-normalized mode. For a multiple pole of a self-adjoint compact pencil sum these products over an orthonormal eigenbasis. Orthogonal loads admit a projected finite-part response.

## Enclosures and a check on rounding

The [rational evaluator](../verification/green_enclosure.py) encloses the matrix exponential by its Taylor polynomial of order $n$. For any induced norm and $a=x\|A\|<n+2$, the remainder acting on an initial vector $v$ is bounded componentwise by
$$
 \|v\|_\infty {a^{n+1}\over (n+1)!}\,{1\over1-a/(n+2)} ,
$$
using the infinity matrix norm. A diagonal change of derivative units limits $\|A\|$ before taking this bound. Rational arithmetic propagates the radii through the two-by-two inverse, including denominator uncertainty. If zero remains inside the determinant enclosure, more terms are required. Exhausting the user-specified order yields an unresolved enclosure; this alone cannot locate a physical pole. For any fixed off-pole input the convergent series and continuity of division eventually resolve the entries at any prescribed finite precision.

For the binary64 wrapper in the certified stable regime $\sigma t<D(1-\nu^2)q^2$, choose $h$ as the minimum of $b$ and half the smallest spacing of distinct stations (use $b$ for one station). Interpolate arbitrary station values with disjoint $C^1$ cubic bumps $1-3u^2+2u^3$, $u=|y-y_i|/h\le1$, zero elsewhere. Truncation at physical free edges is admissible. The squared norms of a full bump, its first and its second derivative are $26h/35,\ 12/(5h),\ 24/h^3$. By the energy bound and the dual variational principle the exact compliance matrix has $\lambda_{\min}\ge1/E_h$, where
$$
 E_h=D\{(1+|\nu|)[24/h^3+26q^4h/35]+2(1-\nu)q^2\,12/(5h)\}.
$$
Indeed the prescribed-value extension costs at most $E_h$ times the squared value norm, and subtracting compressive geometric work only decreases that cost. If $n$ times the largest certified entry error on rounding is below $1/E_h$, the symmetric quadratic form of the returned raw matrix stays positive. Otherwise the wrapper declines conversion and exposes the rational interval API. Neither rounding nor exact reciprocity can recover information discarded by the final binary64 representation. This sufficient test concerns quadratic-form positivity; it is not a certificate of every eigenvalue to a specified relative tolerance. The fast decaying-exponential path remains a floating-point evaluator at resolved wave numbers. Request enclosures explicitly when guarantees are needed.

## Observation-space cancellation and certified option

The spacing-dependent interpolation bound also provides a conservative trigger for the fast branch. The code estimates the dense rounding scale using boundary conditioning, entry magnitude and number of distinct stations, and compares that estimate to 1/E_h; an unsuccessful Cholesky diagnostic likewise triggers fallback. This is a screening rule, not a rigorous bound on fast-branch rounding. The optional green_matrix(..., certified=True) bypasses the fast branch, interprets decimal inputs exactly and invokes the rational enclosure before conversion. In the sufficient stable regime the exact entry-radius/rounding test above certifies positivity on the distinct observation stations or raises UnresolvedGreenError. For loads outside that sufficient stable regime the rational intervals certify entries, not positive inertia. The full interval API is needed if exact balanced work is much smaller than binary64 entry spacing.

# Connector count and edge clearance in the same limit

Use the full-cone periodic plate model, energies and hypotheses of [the continuous-row theorem](SINGULAR_CLEARANCE_LAW.md). Fix $\sigma_E<\sigma<\sigma_C$. Let $K_{R,N}^\star$ be the least total stiffness for at most $N$ scalar point springs on the two lines $y=\epsilon,o-\epsilon$ attaining $\sigma$, with value $+\infty$ if unattainable. The results concern the leading extreme-row cost at this intermediate target. The sharp *excess* cost for unrestricted placement near onset at fixed clearance is a different observable.

## 1. A joint regime recovering the exact rotational coefficient

Write $n=\lfloor N/2\rfloor$, $h=L/n$ and $\log_+(z)=\max(0,\log z)$. Along every path with $\epsilon\downarrow0$, $n\to\infty$ and
$$
 \frac{1+\log_+(h/\epsilon)}{n}\longrightarrow0,
 \tag{J1}
$$
one has
$$
 \boxed{\epsilon^2 K_{R,N}^\star(\sigma,\epsilon)
 \longrightarrow 2L\kappa_\star(\sigma).} \tag{J2}
$$
In particular (J1) includes every algebraic relation $\epsilon/L=n^{-p}$ with fixed $p>0$. The lower bound relaxes the count restriction and uses (S7). For the upper bound place $n$ equally spaced springs per row, with arbitrary phase on either row and stiffness $\Lambda h$ each. Write $T_{\epsilon,n}$ for the sum of $h g^2$ over these $2n$ sites. We prove convergence of the grid first stress to $F_s(\kappa)$ for every $\epsilon^2\Lambda\to\kappa\in(0,\infty)$.

**Compactness.** A compatible field bounds $B$ from above for a normalized minimizing sequence, and $T_{\epsilon,n}=O(\epsilon^2)$. Removing an affine part from each sheet bounds the remainders in $H^2$ and uniformly in displacement. The discrete root-mean-square values on the two rows therefore bound the values of the relative affine gap at two transversely separated points, hence bound both coefficients. Modulo the common gauge, pass to weak $H^2$, strong $H^1$ and uniform displacement convergence. Uniform convergence and the dense equal grids give zero boundary gap for the limit (use ordinary Riemann sums of the fixed limit gap). Thus the limit is in $\mathcal K_E$, with $G=1$.

**Sampling the inward difference.** At the left edge put $D_\epsilon g=(g(\cdot,\epsilon)-g(\cdot,0))/\epsilon$, and use the inward difference at the right edge. Its fixed-edge continuum limit in $L^2$ along this subsequence is the corresponding inward derivative $p$, by (S4) and compactness of the fixed derivative trace. To compare the sampled and continuum pairings let $g_m(y)$ be the $m$th longitudinal Fourier coefficient and $k=2\pi|m|/L$. Define
$$
 A_m=\int_0^o (|g_m''|^2+k^2|g_m'|^2+k^4|g_m|^2)\,dy .
$$
The sum for $m\ne0$ is uniformly bounded by the plate energy times a fixed geometric constant. For large $k$, on any transverse subinterval of length $1/k$ the one-dimensional bound $\|f\|_\infty^2\le C(k\|f\|_2^2+k^{-1}\|f'\|_2^2)$ applies, including at an endpoint. Using it on $g_m$ and $g_m'$ yields
$$
 |(D_\epsilon g)_m|^2\le C A_m\min(k^{-1},\epsilon^{-2}k^{-3}).
 \tag{J3}
$$
At fixed $\epsilon>0$ this also gives absolute Fourier convergence for the difference. For a fixed trigonometric test frequency $j$, the difference between grid and continuum pairings contains only aliases $m=\ell n+j$, $\ell\ne0$ (up to the sign convention for $j$). Grid phases have modulus one. For $n>2|j|$, the sum of the weights in (J3) over these aliases is bounded by
$$
 \frac{C_L}{n}\big[1+\log_+(h/\epsilon)\big].
$$
Indeed sum $C/(n|\ell|)$ up to $h/\epsilon$ and the inverse-cube tail beyond it; if $h/\epsilon<1$ use the inverse-cube bound everywhere. Cauchy–Schwarz and (J1) now give convergence of *every fixed trigonometric test pairing* to its continuum value on either row.

**Nonpenetration and penalty.** On the grid the scaled opening $g(\cdot,\epsilon)/\epsilon$ is nonnegative and dominates $D_\epsilon g$ pointwise since $g(\cdot,0)\ge0$. The scaled sampled openings, viewed as measures with weights $h$, have bounded discrete square norm. On any subsequence attaining the lower limit of the sum of the two squared norms, take weak measure limits on both edges. Testing against continuous functions, simultaneous Cauchy–Schwarz and convergence of their grid square norms show that the limits have $L^2(dx)$ densities and that the sum of their squared norms is at most that lower limit. The sampled inequality and (J3) show that each density dominates the inward derivative $p$ on nonnegative trigonometric polynomials. Fejér approximation preserves positivity and extends the inequality to continuous nonnegative tests. Since $p\ge0$, this proves $\liminf T_{\epsilon,n}/\epsilon^2\ge T_s[u]$. This proof only samples displacement differences at positive clearance.

**Recovery and inversion.** For fixed $u\in\mathcal K_E$ take its Fejér means in the longitudinal coordinate on both whole sheets. These preserve nonpenetration and the two edge equalities and converge in $H^2$. For a fixed such field of degree $m$, the grid integrates the square of each row gap exactly when $n>2m$. Equation (S4) gives the limiting work after division by $\epsilon^2$. Normalize in $G$, then take the degree to infinity. This proves the grid stress limit. At a fixed $\kappa>\kappa_\star$ sufficiently close to the root, the limiting stress strictly exceeds the target. The grid budget $2L\kappa/\epsilon^2$ is therefore feasible eventually. Let $\kappa\downarrow\kappa_\star$ to finish (J2), including odd $N$ by leaving one position unused.

## 2. Why unrestricted paths cannot obey (J2)

For every **fixed** finite $N$, even optimizing all positions on the extreme rows and imposing perfectly rigid point constraints gives
$$
 \limsup_{\epsilon\downarrow0}\,
 \sup_{\# P\le N}\,
 \inf_{u\in\mathcal K,\ G[u]=1,\ g|_P=0} B[u]\ \le\ \sigma_E .
 \tag{J4}
$$
Here $P$ is confined to the two approaching lines. To prove the uniform statement, take a sequence of layouts approaching the suprema, and extract limits of their point coordinates by compactness, padding the lists with duplicates if needed. There are at most $N$ distinct boundary limit points. Choose a smooth admissible edge-zero field of normalized energy at most $\sigma_E+\eta$. Such fields are dense: take Fejér means in $x$, approximate the finitely many transverse coefficients in $H^2$ by polynomials, repair both endpoint values by an affine function for each coefficient, and add a vanishing multiple of $y(o-y)$ to one sheet. The last correction keeps the gap nonnegative because the repaired gap error has zero endpoints and uniformly small transverse derivative.

Take disjoint half-disks centered at the distinct boundary limit points, viewing $x$ periodically. In each half-disk replace the gap by $\chi g$, changing only the sheet with its free edge there. For example at $y=0$ add $(1-\chi)g$ to $w_2$, since $g=w_1-w_2$. This modifies a full admissible sheet field, leaves the other sheet untouched and preserves the sign of the gap. Choose $\chi=0$ inside radius $r$, $\chi=1$ beyond $R$, with smooth profile in $\log(\rho/r)/\log(R/r)$ flat at both ends. Its first and second derivatives on the annulus are bounded by $C/(\rho\log(R/r))$ and $C/(\rho^2\log(R/r))$ for $\log(R/r)>1$. The smooth edge-zero gap satisfies $|g|\le C\rho$ and has bounded first and second derivatives. Integrating $|D^2((1-\chi)g)|^2$ in polar coordinates bounds the squared $H^2$ error, including lower derivatives on a fixed bounded domain, by
$$
 C\left(R^2+\frac{1}{\log(R/r)}\right)
$$
per half-disk. First choose $R$ small and then $r/R$ small. For all sufficiently late layouts every connector lies inside a zero core. The corrected field converges in $H^2$ as the error tolerance tends to zero, and division by $\sqrt{G}$ restores normalization. Taking successive upper limits and then $\eta\downarrow0$ proves (J4).

Consequently for every $N$ and fixed target above $\sigma_E$, some interval $0<\epsilon<\epsilon_N$ is infeasible at any budget on these two rows. Taking any $N_j\to\infty$ and choosing sufficiently small $\epsilon_j$ for each $j$ yields an infeasible joint path, whereas (J1) yields finite inverse-square cost. Thus the unrestricted two-parameter limit in (J2) does **not** exist, even with optimized longitudinal positions and weights.

A more explicit obstruction applies to equally spaced arrays. If $\log(h/\epsilon)/n\to+\infty$, take one outer half-disk of radius $h/8$ per grid point projected to its boundary, with inner radius $2\epsilon$. The disks are disjoint for small $\epsilon$, and the preceding squared-error bound summed over $2n$ tends to zero since $nh^2\to0$ and $n/\log(h/\epsilon)\to0$. Thus the grid rigid ceiling has upper limit $\sigma_E$. The lower limit follows by compactness for normalized rigid-grid trials and dense sampling of the fixed limiting gap, as in §1. In this regime the equally spaced rigid-grid ceiling tends exactly to $\sigma_E$. The proof of (J4) for arbitrary layouts gives a diagonal obstruction without a uniform explicit rate in $N$. The crossover with $\log(h/\epsilon)/n$ tending to a strictly positive finite value is not evaluated here.

For comparison the *unrestricted-strip* optimum with at most $N$ springs satisfies $K^\star_{P,N}(\sigma,\epsilon)\to K_P(\sigma,0)$ along every path $N\to\infty$, $\epsilon\downarrow0$. Relaxation gives the lower bound. For the upper bound use a near-optimal full-strip design at a slightly higher target, add arbitrarily weak positive stiffness on two separated interior rows for affine coercivity, and clip to a fixed interior strip as in (S8). Partition that compact strip into small cells and move each cell mass to one representative inside it. The work error tends to zero in form norm because the $H^2$ unit ball of gaps is uniformly bounded and equicontinuous. Coercivity and the strict target margin absorb this error. Each resulting design has a fixed finite count and is permitted at every sufficiently small clearance. Finally use continuity of $K_P$ in the target and send the extra budget to zero. The distinction between an extreme-row count law and the unrestricted placement problem persists in the joint limit.

## Subsequent count and critical-regime bounds

[LOGARITHMIC_COUNT_CAPACITY.md](LOGARITHMIC_COUNT_CAPACITY.md) upgrades the supercritical obstruction to arbitrary layouts by a cluster-uniform multiscale cutoff, proves the logarithmic order of the minimum feasible count, and brackets the equal-grid critical regime by two explicit series compliances. The constants in that comparison differ. [Sharp critical capacity](SHARP_CRITICAL_CAPACITY.md) closes the gap and gives the sharp optimal-layout prefactor in H9.

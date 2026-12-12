# Count versus ceiling deficit at fixed positive clearance

Use the conventions, hypotheses and proven estimates of [FZ1–FZ10](FIXED_CLEARANCE_CEILING.md). This is a joint limit with **fixed** $0<e<o/2$ and $\Delta=I(e)-\sigma_\star\downarrow0$. The earlier [H1–H9](SHARP_CRITICAL_CAPACITY.md) concern vanishing clearance at a fixed intermediate target. Their logarithmic count does not apply here.

Let $K_N^\star$ allow at most $N$ point springs anywhere on the permitted strip, including the cuts. Let $N_f(\Delta)$ be the least count with some finite feasible budget and $F_N^{\rm rigid}$ the supremum of the first stress with $N$ rigid points. Put $S=S(e)>0$, $c=(3/4)^{1/3}$ and $K_0=(3/2)LD S^3/\Delta^3$. For the rigid stress limit the count tends to infinity. Then
$$
 \boxed{ I-F_N^{\rm rigid}=\Theta(SL/N),\qquad
 N_f(\Delta)=\Theta(SL/\Delta). } \tag{FC1}
$$
The threshold for recovering the **coefficient** of the continuous law is sharper:
$$
 \boxed{ K_N^\star/K_0\longrightarrow1
 \quad\Longleftrightarrow\quad N\Delta/(LS)\longrightarrow\infty . } \tag{FC2}
$$
Both assertions continue to hold if all points must lie on the two cuts. The constants in FC1 may depend on the fixed model. The [finite-ratio continuation](FINITE_RATIO_CAPACITY.md) determines the leading prefactor by a universal matrix limit.

## 1. Dense equal grids recover the continuous coefficient

Put $n=\lfloor N/2\rfloor$, $h=L/n$, $\Lambda=K/(2L)$, $\ell=(D/\Lambda)^{1/3}$. Place equal grids of arbitrary phases on the two cuts with spring stiffness $\Lambda h$ per site. If $\ell\to0$ and $h/\ell\to0$, their stress is $I-cS\ell+o(\ell)$.

Indeed, on each periodic row write $\|f\|_h^2=h\sum|f(x_j)|^2$. For $f\in H^{3/2}$,
$$
 |\|f\|_h-\|f\|_2|\le C h^{3/2}|f|_{\dot H^{3/2}} .
$$
Keep the strict band $|m|<n/2$ where the norms agree. The continuum tail obeys the estimate by Parseval. For the sampled tail use discrete Parseval by residues modulo $n$. Cauchy–Schwarz in each residue uses the sum of $|2\pi m/L|^{-3}$ over omitted frequencies in that residue, at most $C h^3$, including both Nyquist signs if present.

Apply this to $f=Cw$ at each cut with $w=u-v$ as in FZ3. The two trace values of $v$ vanish. The homogeneous seminorm is bounded by $C B[w]^{1/2}$ by the trace theorem after subtracting each sheet's affine part. Hence the difference of the square roots of the sampled and continuum works is at most $C(h/\ell)^{3/2}B[w]^{1/2}$ with material factors absorbed. Their difference is $o(E_0)$ in the notation of §7, uniformly over fields. For initial compactness the same estimate on $u$ bounds the continuum traces using bounded $B[u]$ and sampled work. The trace norms tend to zero, so normalized nearly minimizing fields converge strongly along subsequences to rigid minimizers as in FZ3. The $o(E_0)$ term is absorbed in the contradiction proving $E_0=O(\ell)$ and is then $o(\ell)$ in FZ10. The uniform upper stress comparison of §8 applies to every grid. This proves the assertion. Testing budgets $(1+\eta)K_0$ for fixed $\eta>0$ and then decreasing $\eta$ proves sufficiency in FC2. The lower budget comparison follows by relaxing the count.

## 2. Empty longitudinal intervals

For any competing layout project **all** sites onto the periodic line. Partition it into $2N$ equal intervals of length $l=L/(2N)$. At least $N$ have empty interiors. In each empty interval place a scaled copy of one fixed smooth nonnegative bump supported strictly inside the unit interval, of positive integral and maximum one. Denote their sum by $b_N$. It vanishes at every projection and satisfies
$$
 0\le b_N\le1,\qquad \int b_N\,dx\ge c_b L>0,\qquad
 \|\partial_x^j b_N\|_\infty\le C_j l^{-j},\quad j=1,2 .
$$
Use one cut at which a fixed normalized maximizing field of FZ8 has $m\ge0$ nonzero. Choose a longitudinal translate of that field such that $\int m b_N\,dx\ge c_b\int m\,dx$ by averaging. FZ4 and the tangential estimates are uniform under translation.

For the rigid bound take a smooth nonnegative compact transverse bump $\psi(s/l)$ crossing this cut, with $\psi'(0)=1$ in the **outer** coordinate, and add to the gap
$$
 \gamma=\tau l^2 b_N(x)\psi(s/l)
$$
by the opposite half-displacements. This preserves all rigid zeros and the cone. The quadratic energy costs at most $C\tau^2 l$ by the two derivative estimates. Its bilinear target work with the ceiling field is
$$
 -D\tau l\int m b_N\,dx+o(\tau l).
$$
Indeed the central gap is zero, FZ4 replaces the outer curvature by $m$, the transverse second derivative integrates to $-\tau l b_N$, and the tangential second derivatives of the base field have norm $O(l)$ on the layer. The forcing term is smaller by the displacement bound. Normalization tends to one uniformly. Choosing a small fixed $\tau>0$ therefore gives $I-F_N^{\rm rigid}\ge c_1/N$.

For the opposite inequality there are constants $C_0,\Delta_0>0$ such that $N\ge C_0 LS/\Delta$ suffices for finite feasibility for $0<\Delta<\Delta_0$. Otherwise choose a sequence with $\Delta\to0$ and $N\Delta/(LS)\to\infty$ violating feasibility, contradicting §1. Using this assertion with $\Delta$ a sufficiently large fixed multiple of $LS/N$ gives the other rigid bound. Monotonicity in count extends the rigid obstruction to bounded counts as the target approaches $I$. This proves FC1.

## 3. A bounded number of sites per layer length loses a strict fraction

Consider a subsequence with $N\ell/L\le C_*$ and $\ell\to0$. The construction of §2 gives a uniform improvement of the **stress upper bound** in §8 of FZ1 against any layout:
$$
 F_{N}(K)\le I-(c S+\eta_*)\ell+o(\ell)
 \quad\text{for some }\eta_*>0, \tag{FC3}
$$
where $F_N$ is the optimal first stress with the count and budget limits. The constant may decrease with $C_*$.

Use the translated and reflected trials of §8 of FZ1, with fixed smooth nonnegative trace approximants $b_i$ and fixed outer cutoff width. Denote their central profiles by $H_{b_i}(r)$, $0\le r\le a$, with $r$ measured in units of $\ell$ into the strip. At **both** cuts superpose the same additional gap
$$
 \tau\ell^2 b_N(x)\,\xi(s/\ell),
$$
where $\xi\ge0$ is smooth, supported in $(-a/2,a/2)$, $\xi(0)=1$ and $\xi'(0)=0$. This term is fixed in the coordinates of the layout while the base and FZ9 trials are translated and reflected. Spring work is unchanged exactly, including for transverse positions inside the layers. Its quadratic cost is at most $C(C_*)\tau^2\ell$ because $\ell/l\le2 C_*$. Its bilinear work with the unperturbed rigid field is $o(\tau\ell)$ by the reasoning of §2, now with zero derivative at the cut. Its work with the exterior FZ9 lift is $o(\tau\ell)$ by Cauchy–Schwarz for fixed lift width.

For the interior cross term one must keep the Poisson coupling if the added bump oscillates on the layer scale. After longitudinal averaging the original interior profile is independent of $x$. The term paired with $b_N''$ therefore integrates to zero over a period. Terms with a longitudinal derivative of the original profile also average to zero. The surviving transverse pairing uses
$$
 \int_0^a H_b''(r)\frac{d^2}{dr^2}\xi(-r)\,dr=-b/a ,
$$
by integration by parts, since $\xi'(0)=0$ and $H_b'''=-b/a$. Thus the averaged **bilinear** work on the central side, summed over the two cuts, is
$$
 -\frac{D\tau\ell}{a}\left(\sum_i L^{-1}\int b_i\,dx\right)\int b_N\,dx .
$$
It is strictly negative of order $\tau\ell$, uniformly when the approximants are close to the two traces, by nonnegativity and FZ8. Choose $\tau$ small relative to the uniform quadratic cost, then make the approximation and cutoff errors in FZ1 smaller than half of the resulting strict gain. All denominator changes tend to zero, and the shifted target numerator is $O(\ell)$. This proves FC3. If $K_N^\star/K_0\to1$, take feasible budgets approaching that infimum in relative error. Then $\ell\sim\Delta/(cS)$, so a bounded subsequence of $N\Delta/(LS)$ would violate feasibility by FC3. This proves necessity in FC2.

The layer length here is set by purchased stiffness. The finite-count error is not obtained by extrapolating the near-onset $N^{-3}$ coefficient to a moving target.

## Further results

[Finite-ratio theorem](FINITE_RATIO_CAPACITY.md) gives the scaled rigid threshold, exact limit characterization and inverse budget for both placement classes. [Dense expansion](DENSE_CEILING_CORRECTION.md) shows that the normalized excess tends to the interior zeta coefficient after the finite-ratio limit and then a separate dense limit. These results leave the sign of finite-count feasibility exactly at the rigid threshold undecided.

# Face slip, finite footprints and the minimum count at onset

**Extension for point opening.** [Theorem 13](../manuscripts/paper-1-journal/article.md#817-how-many-bolts-recover-the-continuous-slope) treats the case excluded by the nonzero mixed coefficient in V6. At zero mixed coefficient perpendicular diameters integrate the free work exactly. It also gives the exact tilt condition at aligned cancellation, the mixed-wave test and the all-ratio classification for both point-opening benchmarks. The average-opening variant below retains its own hypotheses.

[Theorem 3 in the journal paper](../manuscripts/paper-1-journal/article.md#87-how-shear-transfer-changes-the-stiffness-penalty) and [its proof](../manuscripts/paper-1-journal/supplement.md#appendix-v-proof-of-the-shear-transfer-result) treat the inverse-cube coefficient with directional shear stiffnesses. This separate note uses isotropic slip and also studies small counts. Its labels V1–V12 and its four-site tolerance are distinct from the equations V.1–V.7 and the coefficient tolerance in the paper.

This note extends the [periodic two-plate problem](../manuscripts/paper-1-journal/article.md) while retaining nonpenetration on the entire overlap. It specializes the elastic observations in [G15–G16](GENERAL_SPECTRAL_CONTROL.md) to a case in which one can resolve the active mode, the optimal transverse support and the first-order site count. The [bilateral vector benchmark](MECHANICAL_REALIZATION.md) has different contact, prestress and footprint assumptions. Its coefficients are not used here.

**Main distinction.** For point opening and distributed face slip, only the point channel contributes to the leading short-wave compliance. All channels contribute to the work of buying an additional spring. The ratio of these two works changes the cubic coefficient. If the normal observation is also averaged over a fixed rectangle, the same cubic coefficient vanishes. At onset a cancellation between normal and tangential work can change the minimum count from six to four.

## 1. Mechanical specification

Use the identical sheets, periodic length $L$, free long edges, bending form $B$, geometric form $G$, gap $g=w_1-w_2\ge0$ and positive clearance of Sections 2 and 3. The imposed prestress enters only through $G$ on the transverse fields. The plate kinematics are linearized about a pressure-free state. Put $q=2\pi/L$, $d=\sigma_\star-\sigma_0$, $y_-= \epsilon$, $y_+=o-\epsilon$, $\rho=1-2\epsilon/o$. All sizes below are fixed in the count limit.

Add periodic in-plane displacements $v_i\in H^1(\Omega_i;\mathbb R^2)$, with positive plane-stress work in the same doubled-energy convention,

$$
 M[v]=\frac{Et}{1+\nu}\sum_i\int_{\Omega_i}
 \left(|E_i|^2+\frac{\nu}{1-\nu}(\operatorname{tr}E_i)^2\right),
 \qquad E_i=\operatorname{sym}\nabla v_i .
$$

Let $e>0$ be the distance from each midsurface to the transfer plane, so $e=t/2$ for touching identical sheets. With the chosen orientation the face slip is $s=v_1-v_2-e\nabla(w_1+w_2)$. Reversing the sign convention for $e$ and the in-plane displacement variables leaves the minimum unchanged. Let $\mathcal A$ be the normalized area average about a site on $[-h,h]\times[-c,c]$, with $0<h<L/2$, $0<c<\epsilon$, and wrap in $x$. The ratio $r=k_t/k_n>0$ is the same at every site and in each of the two tangential directions. Define

$$
 C u=(P g,\sqrt r\,\mathcal A s_x,\sqrt r\,\mathcal A s_y),
 \qquad
 P=I\ \text{(point opening)}\quad\text{or}\quad P=\mathcal A\ \text{(averaged opening)} .
 \tag{V1}
$$

Here $s_x,s_y$ denote components. A site of normal stiffness $k$ has work $k|Cu|^2$, the square of each average being taken **after** averaging. The variable cost is the sum of normal stiffnesses at the prescribed ratio. With a measure $\mu$ of these stiffnesses, require

$$
 B[w]+M[v]-\sigma_\star G[w]+\int |Cu|^2\,d\mu\ge0
 \quad\text{for all }g\ge0.
$$

Write $K_N$ and $K$ for the minima with at most $N$ points and with arbitrary measures. All costs refer to one period. No strength, preload or assembly cost is assigned. Elastic shear through a connector is compatible with a frictionless interface between connectors. The observation of $H^1$ slip at a mathematical point would be unbounded in two dimensions. The averaging in (V1) is essential.

Remove common in-plane translations and common affine bending motions with the compensating relative translation that preserves $s$. In particular, take the transverse slope of the common affine bending part to be zero. Retain the relative affine gap and the two constant slip coordinates. Periodicity excludes in-plane rigid rotation. Korn and the bending inequality control the stable parts. The two row means control the affine gap, and the mean slips control the remaining translations after subtracting the bounded stable and carrier traces. For $r=0$ discard the in-plane variables and use the scalar problem. For all parts below assume the spectral isolation in Section 3.

## 2. Closed coefficients

Let $\phi_1,\phi_2$ be the normalized shapes of Section 3, $F=\phi_1-\phi_2$, $\Sigma=\phi_1+\phi_2$, $H=-F(0)>0$, $T=\Sigma(0)$, and $z=2y/o-1$. On the carrier harmonic write

$$
 \bar Z(y)=\frac{\sin(qh)}{qh}\frac1{2c}\int_{-c}^{c} Z(y+u)\,du .
$$

Each shifted hyperbolic term of rate $p$ in (4) is multiplied by $\operatorname{sinc}(qh)\sinh(pc)/(pc)$, where $\operatorname{sinc}x=\sin(x)/x$. Thus neither the averaging nor its derivative requires quadrature. Set $F_P,\Sigma_P$ equal to the original shapes for point opening and the barred shapes otherwise. At the upper cut put

$$
 \begin{aligned}
 f&=F_P(y_+),& S&=\Sigma_P(y_+),\\
 X&=e q\bar\Sigma(y_+),& U&=e q\bar F(y_+),\\
 Y&=e\bar\Sigma'(y_+),& V&=e\bar F'(y_+).
 \end{aligned}
$$

All six numbers are positive by (4), reflection and $0<qh<\pi$. Define

$$
 \begin{aligned}
 A_0&=H^2+f^2/2,& A&=A_0+r(X^2+Y^2)/2,\\
 B_o&=(S^2+r(U^2+V^2))/2,\\
 D&=f^2+r(Y^2-X^2),& C_m&=fS+r(YV-XU).
 \end{aligned} \tag{V2}
$$

The dimensions of $A$ are work per unit normal stiffness for $G=L$. Our main sufficient condition is $B_o>A$. Conditions involving $\rho T$ and $C_m$ below are only needed for particular count statements. At $r=0$ with point opening, $A_0=\mathfrak b/2$.

## 3. Continuous placement at small positive increments

**Proposition V3.** If $B_o>A$, then for all sufficiently small $d>0$ equal uniform rows at the two cuts minimize cost. Every minimizing measure is supported on those levels. With point opening the measure is unique. In both cases

$$
 K=\frac{L}{A}d+O(d^2).
 \tag{V3}
$$

**Free calculation.** Let $n=(\cos qx,\sin qx)$, $n_\perp=(\sin qx,-\cos qx)$ and parameterize the two free sheet amplitudes by $a+b,a-b$ for $a,b\in\mathbb R^2$. Then $G=L(|a|^2+|b|^2)$. With affine gap $\ell$ the physical opening is $\ell+(Fa+\Sigma b)\cdot n$. At row $j=\pm1$ the three observations before the factors $\sqrt r$ are

$$
 \ell_j+(jf a+S b)\cdot n,\quad
 p_x+(X a+jU b)\cdot n_\perp,\quad
 p_y-(jY a+V b)\cdot n ,
 \tag{V4}
$$

where $p$ is a free constant slip. Reflection and unit-integral averaging preserve the affine gap. The endpoint constraints give $\ell(\pm1)\ge|\pm H a+T b|$ in the $z$ coordinate. Using the squared sum bound from the triangle inequality gives

$$
 (\ell_+^2+\ell_-^2)/2\ge H^2|a|^2+\rho^2 T^2|b|^2 .
$$

Consequently the work per unit cost of the uniform pair is at least $A|a|^2+(B_o+\rho^2 T^2)|b|^2+r|p|^2$. Equality at the minimum for $G=L$ requires $b=0$, $\ell=H$, $p=0$ and $|a|=1$. These fields satisfy contact throughout the overlap because $|F|\le H$. They are translates of one field. Their exposure at level $y$, averaged over phase, is

$$
 \psi_0(y)=H^2+\tfrac12 F_P(y)^2+
 \tfrac{r e^2}2\big(q^2\bar\Sigma(y)^2+\bar\Sigma'(y)^2\big).
 \tag{V5}
$$

The positive hyperbolic representation (4) writes $F$ as a positive sum of odd hyperbolic sines about mid-overlap and $\Sigma$ as a positive sum of even hyperbolic cosines. Averaging multiplies these terms by positive factors. Hence $\psi_0$ increases strictly with distance from the middle, with a nonzero inward deficit slope at both cuts. Its maximum is $A$.

**Passage to positive cost.** Give the uniform pair total stiffness $k$ and minimize the elastic Rayleigh quotient at $G=L$. The direct method applies by the kernel controls in Section 1. Denote the stable bending and mean-free membrane part by $u_s$. The base trial gives $\|u_s\|=O(\sqrt k)$ and bounded kernel coordinates. Delete $u_s$ and repair the gap by a constant of size at most $C\|u_s\|$, keeping the slip translations. This changes row work per unit stiffness by $O(\|u_s\|)$ and $G$ by $O(\|u_s\|^2)$. Minimality and the stable gap give $\|u_s\|^2\le Ck(\|u_s\|+\|u_s\|^2)$, hence $\|u_s\|=O(k)$. This proves convergence to the free orbit and a stress increment $kA/L+O(k^2)$. The positive limiting work gives strict monotonicity locally by testing the larger-cost minimizer at smaller cost. Invert to obtain (V3) for the pair.

The interchange in Section 3.3 of the article acts on $w$ by minus sheet exchange with $(x,y)\mapsto(x+L/2,o-y)$ and on $v$ by sheet exchange with the matrix $\operatorname{diag}(1,-1)$ and the same change of coordinates. It maps slip to its negative reflected vector. The odd sector has the $b$ carrier. Its unrestricted free row work, after minimizing the kernel, is $B_o|b|^2$ because oscillatory work is orthogonal to constants and affine tilts. The stable gap bounds the reduction by $O(k^2)|b|^2$ in total energy. Indeed project the row traces off the kernel traces, then absorb the $O(k)|b|\,\|u_s\|$ cross term. Thus the odd target form is positive on the gauge quotient for small $k$. Averaging a minimizer with its interchange is feasible. Orthogonality forces the odd part to vanish. All critical fields have equal row exposures. Fixing the surviving carrier determines the complement uniquely by strict convexity.

**Why the sign persists.** On any compact interior strip containing the normal footprints, the physical gaps converge in $C^1$ to the phase-aligned free gap. For detail, the constant-opening test of Section 5 bounds the nonnegative contact measure by $O(k)$ in mass, since the test has zero slip. Opposite transverse variations $(u/2,-u/2)$ in the common interior do not change the sum of slopes. The local equation for $g$ therefore has leading part $D_r\Delta^2g$, a constant multiple of $g_{xx}$ from prestress, and measure loads of total variation $O(k)$ from contact and the normal adjoint. For the difference from the limiting gap the second-order source tends to zero in $L^2$ by strong energy convergence. Localize these sources on a slightly wider interior strip and convolve in local charts with the biharmonic fundamental solution $|x|^2\log|x|/(8\pi)$ in two dimensions. Its value and gradient are continuous and bounded on compact sets, so the particular solution tends to zero in $C^1$. Interior estimates for the biharmonic remainder give the same convergence from its vanishing $L^2$ norm. A finite cover suffices. For slip, convolution of an $H^1$ field with the translated $L^2$ rectangle is $C^1$, by placing one derivative on the field. This proves $C^1$ convergence of total exposure, as well as strict positive separation throughout the closed footprints at both cuts.

Let $\psi_*$ denote the common phase-averaged row work per unit cost at the exact critical field and $\psi(y)$ its transverse profile. The strict slopes and interior deficit in (V5) imply $\psi_*-\psi(y)\ge c_1\operatorname{dist}(y,\{y_-,y_+\})$ on the permitted interval. Testing any design on all translates gives $\int\psi\,d\mu\ge k\psi_*$. Thus $K=k$ and equality forces support on the two cuts. With point opening, subtract stationarity on the open bands for an equal-cost design and the uniform pair. Opposite variations can prescribe arbitrary smooth normal traces separately at the two cuts with zero slip variation. Multiplication by the strictly positive gap is injective on measures there. This proves uniqueness. No injectivity of a rectangular average is assumed.

## 4. When four sites replace six at first order

**Proposition V6.** Assume $r>0$, $B_o>A$ and $C_m\ne0$. Say that a count recovers the slope when $\lim_{d\downarrow0} K_N/d=L/A$. The following statements hold for either choice of $P$.

* If $D\ne0$, the least count is six. Two regular triples, one on each cut, suffice with equal weights.
* If $D=0$ and $\rho^2T^2\ge A$, the least count is four. The four-site solutions of the free problem are aligned antipodal pairs of equal weights, up to translation and relabelling.
* In particular the cancellation occurs at the single positive ratio
  $r_*=f^2/(X^2-Y^2)$ when $X>Y$. If $X\le Y$, positive $r$ cannot give this cancellation.

Here the count concerns the **initial derivative**. No exact finite-increment persistence is asserted. With independent site weights the ratio of the two tangential stiffnesses to the normal stiffness is fixed at every site.

**Necessity.** Testing the free orbit in (V5) gives $K_N\ge Ld/A$. If a sequence approaches equality, normalize the purchases to probability measures and pass to a converging subsequence, padding by zero weights. Each free admissible field of $G=L$ must then have work at least $A$ per unit cost. Phase averaging forces support on the two cuts and equality at every phase of the base orbit. This argument covers moving sites. Exclusion of equality for every such limit also excludes a subsequence with cost slope tending to $L/A$.

Write $\mu_j$ for the limiting angular measures, of masses $p_j$ with $p_++p_-=1$. Set

$$
 m_j=\int n\,d\mu_j,\qquad
 R_j=\int(nn^T-I_2/2)\,d\mu_j .
$$

Stationarity at zero constant slip in the two directions of (V4), for every unit $a$, gives $m_++m_-=0$ and $m_+-m_-=0$ since $X,Y>0$. Inserting this into equality of work for all $a$ gives $D(R_++R_-)=0$. The minus sign on $X^2$ in (V2) follows from $n_\perp n_\perp^T=I_2-nn^T$.

For the remaining conditions vary the opposing amplitude from $0$ to $\delta b$ and interpolate the two physical endpoint amplitudes by an affine gap. At $\delta=0$ the endpoint deficit increases strictly on moving into the overlap and is positive away from the ends. Endpoint amplitudes are nonzero, so these margins persist for either sign of sufficiently small $\delta$. The chord is therefore admissible on the whole overlap. Its derivative at cut $j$ is $j\rho T(a\cdot b)$, while $G$ has zero derivative. Differentiate the work at the minimizing orbit and divide by two. For every $a,b$ the result is the bilinear identity with matrix

$$
 \left(\rho HT+\frac{fS+r(YV+XU)}2\right)(p_+-p_-)I_2+
 C_m(R_+-R_-)=0 . \tag{V6}
$$

The trace gives equal masses. The remaining equation gives $R_+=R_-$. If $D\ne0$, both matrices vanish. On each row the moments of orders one and two therefore vanish, and the Gram matrix of $1,\exp(iqx),\exp(2iqx)$ has rank three. This takes at least three sites per row. When $D=0$, the first moment still requires at least two per row. Two positive sites with zero first moment are equal antipodes. Equality of their second moments fixes the same diameter on the two rows.

**Attainment.** Each regular triple integrates every quadratic expression in (V4) exactly. For aligned equal antipodes the mixed terms between $a$ and $b$ cancel between rows. The constants decouple from the waves. With common diameter $n_0$, the $a$ contribution from the oscillations is

$$
 rX^2|a|^2+D(a\cdot n_0)^2 .
$$

The affine contribution is at least $H^2|a|^2+\rho^2T^2|b|^2$ and the remaining pure $b$ work is nonnegative. At cancellation $H^2+rX^2=A$. This proves attainment under the stated tilt bound. For these designs the same deletion and repair argument as in Section 3 applies because the two cuts control the affine kernel and the sampled constant slips control the translations. Thus each attaining design gives $K_N=Ld/A+O(d^2)$.

**Sensitivity to detuning.** If $\rho^2T^2\ge A$, the exact slope cost of the aligned four-site prescription with equal stiffnesses is

$$
 \lim_{d\downarrow0}\frac{K_{4,\mathrm{aligned}}}{d}
 =\frac{L}{A-|D|/2},\qquad
 \lim_{d\downarrow0}\left(\frac{K_{4,\mathrm{aligned}}}{K}-1\right)
 =\frac{|D|}{2A-|D|}. \tag{V7}
$$

Indeed minimize over the direction of $a$ in the preceding display. A pure $a$ with constant gap attains the smaller eigenvalue, and the $b$ lower bound cannot reduce it. This is a closed sensitivity formula for a specified placement. Away from cancellation a different four-site placement may be cheaper. The formula assigns a positive cost to any nonzero detuning, even though the cost is continuous at $r_*$.

## 5. Large counts at a fixed small positive increment

**Proposition V8.** Fix an increment in the sufficiently small regime of V3 and fixed footprint dimensions. Denote the exact critical row mean squares by $\psi_n=\langle (Pg)^2\rangle$ and $\psi_*=\psi_n+r\langle|\mathcal A s|^2\rangle$, on either cut, using the uniform pair. Put $\chi_n=\psi_n/\psi_*$. With independent site strengths and point opening,

$$
 \lim_{N\to\infty} N^3(K_N-K)
 = \frac{\zeta(3)L^2K^2}{4\pi^3D_r}\,\chi_n .
 \tag{V8}
$$

Every attaining sequence assigns asymptotically half the available sites to each cut by nearest level. With averaged opening one has instead

$$
 0\le K_N-K=O(N^{-4}). \tag{V9}
$$

The second statement is an upper estimate. It supplies no sharp fourth-order coefficient. These are fixed-target results. No uniformity in shrinking footprint or joint limit in $d,N$ is invoked.

**Lower bound in (V8).** Write $b_*=K/2$, $\gamma=L^2/(32\pi^3D_r)$ and $\delta=\mu(\mathcal P)-K$. The grid bound below allows restriction to $\delta=O(N^{-3})$. Use the exact critical translates as in Section 6 of the article, but restrict local variations to $(w_1,w_2)=(v/2,-v/2)$ with zero in-plane perturbation, supported in disjoint open bands around the two rows. Their slip variation vanishes at **all** sites, including sites off the rows. The bare band form is precisely that of the relative plate with rigidity $D_r$ and geometric coefficient $t/2$. Narrow clamped bands give coercivity and a common admissible ball. Its row compliance has the same symbol $\gamma |m|^{-3} I_2$ as (9).

For clarity let $D_\tau$ be the competitor work on a translated critical field minus $K\psi_*$. It is nonnegative, uniformly Lipschitz in phase by the interior regularity above, and has mean $\psi_*\delta-\int(\psi_*-\psi)\,d\mu$. Hence its supremum tends to zero. Testing small steps of both signs bounds the linear residual on the band space by $D_\tau/(2s)+C s$ for small step $s$. The unconstrained quadratic minimizer therefore lies in the admissible ball. Denote the resulting normal forces by $p_i=k_i(g_\tau(X_i)+v_\tau(X_i))$, and let $p_\tau^*$ be the continuous **normal** row force. With $R$ the dual compliance of the bare band form, completion of squares gives

$$
 \psi_*\delta\ge\int(\psi_*-\psi)\,d\mu+
 \left\langle\sum_i |p_i-k_i g_\tau(X_i)|^2/k_i+
             \|p-p_\tau^*\|_R^2\right\rangle .
$$

Only positive weights enter this expression. The identity follows by testing the band stationarity equation with $v_\tau$. The total exposure controls transverse transport. For $1/2<\alpha<1$ moving the relaxed forces to the nearer rows costs $O(\delta^\alpha+\delta)$ in root mean square dual norm, by the trace and weighted Cauchy estimates of Section 6.2. It is $o(N^{-3/2})$. The complex moment argument (11)–(12) now uses only the normal trace on its right side. For limiting count fractions $\alpha_j$ this gives

$$
 \psi_*\liminf N^3\delta\ge
 2\zeta(3)\gamma b_*^2\psi_n\sum_{j=\pm}\alpha_j^{-3}.
$$

The positive mean opening forces both fractions to be positive as in Section 6.4. Their sum is at most one, and the unique minimizing split gives the factor 16.

**Uniform estimates for the upper construction.** At this fixed target use the complementary minimization of Section 7.1 with membrane fields added to the stable space. On the complement of the four carrier coordinates the continuous target form is coercive by Section 1. The minimizers at normalized carrier are compact by transfer of feasibility with a constant opening and strict convexity. In a neighborhood of the critical carrier set the contact pressure has uniformly bounded mass by the constant-opening test and stays a positive distance from the entire transverse footprint bands. Pressure representation on the complement follows by the same positive extension as in Lemma 2, since the constant test is in that complement. The projection reactions have only fundamental frequency.

For a large longitudinal harmonic $m$, write $k=|m|q$. In the bare energy norm, rescaling or the bending square gives $\|w\|_2=O(k^{-2})$ and $\|\nabla w\|_2=O(k^{-1})$ for unit-energy fields. Korn gives $\|v_i\|_2=O(k^{-1})$. Norms here are across the width with fixed longitudinal normalization. The transverse rectangle average is bounded on $L^2$ and its longitudinal multiplier is $O(k^{-1})$. Consequently the observation norms have orders

$$
 \|g(y_j)\|_{\rm op}=O(k^{-3/2}),\qquad
 \|\mathcal A g\|_{\rm op}=O(k^{-3}),\qquad
 \|\mathcal A s\|_{\rm op}=O(k^{-2}).
$$

The first estimate uses the scaled trace bound of Lemma 2. Thus the bare observation compliance matrix has point-normal diagonal $\gamma|m|^{-3}I_2+o(|m|^{-3})$ in row space, normal to slip blocks $O(k^{-7/2})$ and slip blocks $O(k^{-4})$. With averaged opening the entire matrix is $O(k^{-4})$. Adding the continuous row work replaces this positive matrix $R_m$ by $(I+b_* R_m)^{-1}R_m$ and preserves the bounds.

For the bare pressure response the weighted estimate in Lemma 2 applies at every point of the footprint bands. A derivative in the bending response costs at most one additional factor of $k$ by scaled $H^2$ control of the first derivative. There is no direct membrane pressure. Pair feedback therefore gives exponentially decaying Fourier coefficients of the observed row vector, uniformly in the stated neighborhood, by the same bounded inverse $(I+b_*R_m)^{-1}$ in the observation equation. This exponential estimate concerns the constrained row fields. The bare high-frequency compliance still decays algebraically.

**Attainment.** Take $n_j=N/2+O(1)$ regular sites per row with sum $N$ and initial row budgets $b_*$. For a complementary minimizer indexed by carrier $a$, let $l_{a,N}$ denote the grid work error polarized against that minimizer, and $H_c$ the continuous complement form. For point opening,

$$
 \|l_{a,N}\|_{H_c^{-1}}^2 =
 2\zeta(3)\gamma b_*^2\sum_j n_j^{-3}\psi_{n,j}(a)+o(N^{-3}).
$$

Indeed each fixed harmonic $p$ of the observed trace generates force aliases at $p+\ell n_j$, $\ell\ne0$. Only the point-normal diagonal contributes at order three. The remaining blocks are summably smaller, even where aliases of different rows coincide. Truncate first at fixed $|p|$, use the distinct residues below half the count and bound the tail by uniform exponential decay as in Lemma 3. With averaged opening the same argument gives $O(N^{-4})$. Grid work on the unperturbed minimizer has exponentially small error. Grid forms converge in operator norm by uniform trace continuity on the energy unit ball, so the discrete inverse makes only a relative $o(1)$ error in these squared norms.

For point opening increase each row budget by $(2\zeta(3)\gamma b_*^2\chi_n+\eta)n_j^{-3}$ for any fixed $\eta>0$. On the critical set the added work strictly exceeds the leading residual by the definition of $\chi_n$. By continuity the strict margin persists in a possibly smaller neighborhood, since the normalized critical set has one orbit up to positive scale. The added residual itself has norm $O(N^{-3})$. The variational inequality and completion of squares in Section 7.3 give stability throughout this neighborhood. Away from it the continuous margin is strictly positive by compactness. Send $N$ to infinity and then $\eta$ to zero to match the lower bound. For averaged opening, a sufficiently large constant times $N^{-4}$ on each row suffices by the same argument and positivity of the total exposure. This proves (V9).

At point opening $\chi_n\to A_0/A$ as $d\downarrow0$. If $C_3(r,d)$ denotes the fixed-target limit in (V8), the two successive comparisons are

$$
 \lim_{d\downarrow0}\frac{K(r,d)}{K(0,d)}=\frac{A_0}{A},
 \qquad
 \lim_{d\downarrow0}\frac{C_3(r,d)}{C_3(0,d)}
 =\left(\frac{A_0}{A}\right)^3. \tag{V10}
$$

Two factors come from the squared budget and the third from the fraction of work in the point channel. Replacing only the budget in the scalar formula would miss this last factor.

## 6. Example, reproducibility and a tolerance test

Use Section 8.4 of the article, $e=t/2=0.75$ mm and $h=c=2$ mm. This is a **4 mm by 4 mm averaging window**, with coincident or overlapping observations permitted by the model. No bolt diameter or measured material law is inferred. The [rational check](../verification/analytical_validation/slip_count_certificate.py) reads the two archived free-eigenvalue intervals in [intervals.txt](../verification/analytical_validation/paper1_checks/intervals.txt). Conditional on those brackets it checks $B_o>A$, $\rho^2T^2>A$ and $C_m>0$ throughout $0\le r\le2$, and encloses the cancellation ratio for both normal observations. It uses Machin's formula with alternating series bounds, rational square-root brackets and hyperbolic series with a uniform tail bound. Normalization uses the integrated product of two hyperbolic cosines. It does not recompute spectral isolation or prove the functional estimates.

| Overlap (mm) | Normal observation | Enclosure for $r_*$ | $A_0/A$ at $r=1$ | Aligned four-site excess at onset, $r=1$ |
|---:|---|---:|---:|---:|
| 20 | Point | [0.52155451534, 0.52155451535] | 0.824568 | 9.161% |
| 40 | Point | [1.47486741779, 1.47486741780] | 0.930287 | 3.422% |
| 20 | Average | [0.52157362840, 0.52157362841] | 0.824568 | 9.160% |
| 40 | Average | [1.47492122083, 1.47492122084] | 0.930287 | 3.422% |

The last column compares the equal aligned prescription with the continuous cost of the **same** model. Only the algebraically specified ratio gives exact cancellation. Its interval records rounding uncertainty. For point opening at the illustrative value $r=1$, the coefficients in (V10) relative to the scalar coefficients tend to 0.560633 and 0.805102. The lower normal budget at $r=1$ buys tangential work along with each normal spring. This comparison assigns no price to changing the stiffness ratio and predicts no percentage increase in the capacity of a real member.

For a permissible relative first-order cost increase $\delta_4\ge0$, (V7) gives an exact test for the aligned prescription,

$$
 |f^2-r(X^2-Y^2)|\le
 \frac{\delta_4}{1+\delta_4}
 \big[2H^2+f^2+r(X^2+Y^2)\big]. \tag{V11}
$$

For a measured interval of ratios, check both endpoints. The left side minus the right side is convex in $r$, and the slope and tilt screens are affine. Thus the endpoint tests suffice throughout a positive interval at fixed geometry. This test concerns the specified four sites and does not require $C_m\ne0$. For example, at $r=1$ a 5% tolerance excludes the aligned four-site prescription in the 20 mm example and accepts it at onset in the 40 mm example. The first decision does not exclude every other four-site layout.

More explicitly set $J=X^2-Y^2$, $W=X^2+Y^2$ and $\tau=\delta_4/(1+\delta_4)$. When $J>\tau W$, the acceptable interval is

$$
 \left[\frac{f^2-2\tau A_0}{J+\tau W},
       \frac{f^2+2\tau A_0}{J-\tau W}\right]
 \tag{V12}
$$

intersected with positive ratios satisfying the screens. In the point model and within the checked range $0<r\le2$, the 5% test accepts at least $[0.28417,0.78268]$ for 20 mm and $[0.80086,2]$ for 40 mm, rounded inward. In fact the two admissible intervals are disjoint, since the first upper endpoint is below 0.78269 and the second lower endpoint exceeds 0.80085. One common stiffness ratio cannot meet that tolerance on both overlaps using this four-site prescription. For $J\le\tau W$ use (V11) directly.

**Cost convention.** If instead the objective charges one unit per unit normal stiffness and $\lambda$ per unit stiffness in each tangential direction, multiply (V3) by $1+2\lambda r$. Comparison with $r=0$ at the same footprint and normal observation shows a lower initial total price for any screened $r>0$ precisely when $\lambda<(X^2+Y^2)/(4A_0)$. The point-opening break-even values are approximately 0.10638 and 0.03747. This cost comparison is conditional on the chosen linear prices.

Run from the repository root with Python 3.10 or later and assertions enabled.

~~~sh
python3 verification/analytical_validation/slip_count_certificate.py
~~~

## 7. What a member application would require

1. **Identify the tangent law.** Specify the load level and the seated state. Determine incremental opening stiffness and two shear slopes from matched component data, accounting for the gauge length, plate compliance, clearance and offsets. If the two shear slopes differ appreciably, a single ratio is inadequate. For constant uncoupled anisotropy one may substitute $r_x$ on all $X,U$ products and $r_y$ on all $Y,V$ products in (V2)–(V7), since the corresponding work terms add separately. Both must be positive for the two slip stationarity tests. A coupled tangent or a changing active set requires a fresh derivation.
2. **Choose the footprint and check scale.** Determine whether the force law acts on an average displacement or integrates local energy. These operations have different short-wave responses. Impose actual pitch, end, edge and hole restrictions before comparing counts. A fixed positive minimum spacing in a finite strip bounds the number of physical sites, so (V8) and (V9) are mathematical limits.
3. **Transfer to a folded member.** Use compatible wall maps as in [Section 10](GENERAL_SPECTRAL_CONTROL.md), evaluate the face displacements in a common frame and solve the membrane prestate for the actual end load path. Recheck the critical subspace and exposure on every seam. Multiple folds, finite end conditions and competing local or global modes can invalidate the single-orbit argument.
4. **Validate separate observables.** Compare predicted initial stiffness, the buckling load, the mode and measured slip using distinct calibration and validation specimens. [Meza, Becque and Hajirasouliha (2020)](https://doi.org/10.1016/j.tws.2019.106291) provide experimental context for connector spacing, contact and single-lap testing. Their data were not used to tune the illustrative ratios. A normal stiffness measurement is still needed.

V3–V11 are analytical results for the specified incremental model. The scalar high-load certificates, the equal-spring parity coefficient, a sharp exponent for fully averaged ports, and the ultimate resistance of an assembled steel column are outside these results.

## 8. From a measured ratio to a mechanical model

[The bolt-cell derivation B1–B17](BOLT_CELL.md) shows why an elastic shank with rotational seats generally adds a couple. At fixed tilt the apparent shear stiffness can differ from its zero-moment value. For symmetric cells the added averaged relative rotation changes V6–V7 as in B9–B11. B10 also treats the exceptional vanishing mixed term. V1 is recovered when the additional rotational work is absent. The new count result applies at onset and does not extend V8 to the rotational model.

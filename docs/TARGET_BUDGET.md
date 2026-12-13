# Continuous target budget and the two-row test

## [Extended two-row certificate](PAIR_RECHECK.md)

The two extreme rows are certified through increments of 0.020858 and 0.015760 MPa for the two references. This extends the F36 bounds quoted below.

## Local transitions and finite evaluation

The article now includes the support laws (S1)–(S3) and the sign estimates (T1)–(T2) below. Theorem 15 adds a quantitative comparison (S6) using the restricted exposure excess $H$. Under strict inward slopes the stiffness transferred to the interior is comparable to $H$ and the saving is comparable to $H^2$. Under the alternative hypotheses of (S9) the two rows move off the cuts and remain equally weighted. The regularity assumptions and order of limits in Appendix S are essential.

For the smaller cone (T3), use $2M+2$ nonnegative angular entries per transverse node, synthesize densities with translates of the normalized squared Fejér kernel and impose the sum of discrete design norms. The recovery test uses two convolutions, giving the fourth power of the multiplier in the score loss. The $O(n^3)$ count covers scalar sign constraints and variables, excluding dense matrix storage. Use the corresponding error in (T5). The older error for (T2) cannot simply be substituted.

[Review manuscript, Section 8.8 and Appendices Q–T](../manuscripts/paper-1-review/article.md) · [TeX](../manuscripts/paper-1-review/article.tex) · [Arithmetic checks](../verification/analytical_validation/reciprocal_score.py)

## What determines the leading excess?

At fixed stress the decisive question is whether the optimal transverse stiffness has positive area mass. Changing the number or location of discrete rows need not change the inverse cube. The support laws below refer to the continuous design at that stress. The reciprocal error concerns a different limit, refinement of the analytical representation at fixed design class.

## Which conclusion applies?

| Setting | What can be used at a fixed target |
|---|---|
| Installation allowed only on the extreme pair | The inverse-cube coefficient uses the pair budget throughout the strict attainable range by [U2](ALL_TARGET_DISCRETENESS.md). |
| Arbitrary placement with a certified extreme-pair optimum | The same formula uses the full optimum. A positive gap on the rows is unnecessary for this implication of U2. |
| Arbitrary placement without a support certificate | Use (Q3) to (Q5) under [A1](ALL_LOAD_PLACEMENT.md). Use the actual transverse support for the count law. |
| Target approaching the ceiling | [FZ2](FIXED_CLEARANCE_CEILING.md) gives asymptotic equality of the budgets. This limit cannot be used as a finite-stress equality test. |

The [edge-clearance example](EDGE_CLEARANCE_TRANSITION.md) rules out extrapolating the onset hypotheses to every clearance and every attainable stress. It does not prove a change of exponent or a transition in either benchmark.

## Benchmark coverage

The [placement bounds F36](FINITE_LOAD_PLACEMENT.md) and [C26](AREA_CERTIFICATES.md) give the following sufficient ranges. The third column is an upper bound on the ceiling increment, not an attainable endpoint. All stress increments are in MPa.

| Overlap and clearance, mm | Pair certified through $d_B$ | Upper bound $d_U$ | $100d_B/d_U$ rounded | Guaranteed coverage, rounded down | $100d_B/\sigma_0$ rounded |
|---|---:|---:|---:|---:|---:|
| 20 and 5 | 0.020055 | 0.021014 | 95.44% | 95.43% | 1.34% |
| 40 and 10 | 0.014470 | 0.015981 | 90.55% | 90.54% | 0.97% |

Here $d=\sigma-\sigma_0$, $\sigma_0\simeq1.4938330220712622$ MPa and $d_I=I(\epsilon)-\sigma_0$. Since $d_B\le d_I<d_U$, the certified share $d_B/d_I$ exceeds $d_B/d_U$. The latter is approximately 0.9543637575 or 0.9054502221. Ordinary rounding goes upwards in both cases. Only the downward-rounded percentages are asserted as two-decimal lower bounds. The last column measures stress gain relative to free buckling. Neither percentage is the gain in strength of a fabricated joint.

The unresolved windows are $d_B<d<d_I$, inside $(0.020055,0.021014)$ and $(0.014470,0.015981)$ MPa respectively. The upper bounds are not certified attainable targets. In contrast, the [moment-release example](EDGE_CLEARANCE_TRANSITION.md#6-directed-checks-in-the-original-dimensional-sheet-geometry) at $o=20$ mm, $\epsilon=10^{-67}$ mm and $\sigma=1.514995$ MPa is a mathematical counterexample at a different clearance. It establishes $K_P<K_R$ there, without identifying the new support or providing an installation recommendation.

## Evaluating a target without a pressure ansatz

1. Check the strict target interval, the stable spectral gap and the all-design odd-sector inequality (A1). The [screen ledger](ALL_LOAD_PLACEMENT.md#7-directed-checks-and-the-scope-of-the-conclusion) covers both references.
2. Use the two-sheet kernels in (Q2) with the full negative pole retained. In the zero block the force is balanced in both resultant and first moment. The physical energy is not divided by the period.
3. For a finite lower score, any candidate satisfying (Q1), symmetry and mass balance suffices. For a guaranteed two-sided approximation, use the full finite list in Appendix Q with its error (Q4). If $s_n>0$ and $E_n\le \tau s_n$, (Q5) has relative width at most $\tau$. Near the ceiling a small absolute error on the reciprocal can correspond to a large budget uncertainty.
4. Compare the two lists by (R1). For strict equality certificates use the derivative test (R2) with a feasible carrier-normalized trial. Contact reactions need not be located. A zero exposure margin may prevent finite sign certification.

The finite list is a theoretical construction with rapidly growing size. Its rate is in polynomial degree, not in operation count. The example checks do not enumerate that list or certify any new terminal load interval. The exact reciprocal is the limit of the finite scores. The open-arc argument in Q proves why simply truncating the pressure harmonics cannot be exact near onset.

## From support to the count law

Keep the target stress and positive clearance fixed before taking $N\to\infty$. Use the same allowed set in both budgets. For the full strip, [U1–U3](ALL_TARGET_DISCRETENESS.md) give the decomposition $d\mu_*=(dx/L)[\sum_i b_i\delta_{y_i}+f(y)\,dy]$ with no singular continuous part. Write $\mathcal E_N=K_N^\star-K_\infty^\star$. The distinction that determines the power is the presence of **positive area mass**, not the number of active levels.

* If $f=0$ almost everywhere, $\mathcal E_N\sim C_{\rm row}N^{-3}$ with
$$
 C_{\rm row}=\frac{\zeta(3)L^2}{16\pi^3D_r}\left(\sum_i\sqrt{b_i}\right)^4 .
$$
  The leading count fractions are $\alpha_i=\sqrt{b_i}/\sum_j\sqrt{b_j}$ in the weak counting-measure sense of U3. To see the allocation step, write $\sqrt{b_i}=(b_i^2/\alpha_i^3)^{1/4}\alpha_i^{3/4}$ and use Hölder with $\sum_i\alpha_i\le1$. Finite partial sums followed by monotone convergence cover countably many rows. Equality requires use of the full fraction and proportionality to $\sqrt{b_i}$. This step presupposes the mechanical lower and recovery bounds of U2. Two equal rows give $(\sum\sqrt{b_i})^4=4(K_\infty^\star)^2$. A hypothetical stiffness ratio $4:1$ gives a count ratio $2:1$. The reference problem with exactly two reflected rows has equal masses. No exact finite-count rounding rule follows.
* If $\int_P f>0$, [D1–D2](SHARP_AREA_DISCRETENESS.md) give $\mathcal E_N\sim C_{\rm area}N^{-2}$ with
$$
 C_{\rm area}=\frac{\mathcal Q_2 L}{D_r}\left(\int_P f^{2/3}\,dy\right)^3,\qquad
 p_{\rm count}(x,y)=\frac{(f(y)/L)^{2/3}}{\int_{\mathbb T_L\times P}(f/L)^{2/3}\,dx\,dy}.
$$
  This includes mixed distributions. A row can retain positive stiffness while carrying zero limiting fraction of the count. The [planar constant](PLANAR_CUBATURE_CONSTANT.md) is a separate problem. Doubling the count divides the leading excess by eight or four, respectively. These are asymptotic ratios within each regime, with no comparison of absolute costs across geometries.

The preceding count results have their own hypotheses. The odd-sector inequality A1 is required for the Q–R route used here. It is not a prerequisite of U2. A strict pair loss excludes the prescribed extreme pair. It leaves open a different atomic support with the same exponent. Before reporting a change to $N^{-2}$ apply a separate [area-formation test](AREA_FORMATION.md) to the unrestricted optimum or use [certified area bounds](AREA_CERTIFICATES.md). A test on the restricted pair alone cannot identify the new support.

More specifically, use a supporting mixture of critical fields of the **unrestricted** optimum as in U4. Denote its averaged squared gap by $\psi_*$, its maximum by $M_*$, and the continuous residual in (A15) by $R_*$. Under [A15–A18](AREA_FORMATION.md), positive area mass is equivalent to the existence of interior $a<b$ with $\psi_*(a)=\psi_*(b)=M_*$ and $\min_{[a,b]}R_*>0$. If that minimum is bounded below by $r_0>0$, the interval contributes at least $(b-a)r_0^{2/3}$ to the integral in D1. Consequently
$$
 C_{\rm area}\ge\frac{\mathcal Q_2L}{D_r}(b-a)^3 r_0^2 .
$$
This quantitative implication does not require knowing the remaining rows. Neither such an interval nor a change of support has been certified in the two benchmark windows.

## One-sided improvement of the reciprocal error

Under Appendix Q, retain its **same finite list** and exact maximum $s_n$. Let $M=2(n-1)$, $\rho=(n^2+1)(4M+4)/n^5$ and use the kernel bounds $A_m,B_m,A_\Sigma,B_\Sigma$ of (Q4). For every eligible $n$,
$$
 0\le S_Y-s_n\le
 E_n^{\rm sign}=8A_1(1-\lambda_1^2)
 +\frac{8o}{n^2}B_\Sigma+16\rho A_\Sigma,\qquad
 \lambda_1=1-\frac{3}{2n^2+1}. \tag{T1}
$$
Here $A_1$ denotes the absolute kernel bound in Q, not the screen (A1). In particular the right side is $O(n^{-2})$ at a fixed strict target. This sharpens the earlier absolute-sum **upper estimate**. It gives no matching lower estimate for the actual error.

**Proof.** For a maximizing force pair let $d_m=-\iint R_{|m|}\,ds_m\,d\overline{s_m}$, using (Q2) including the negative pole. For $|m|\ge2$ the free block is positive by the next-level assumption. Its inverse is positive as a quadratic form, so $d_m\le0$, even for a signed or complex load. This is not a pointwise kernel sign assertion. The normalized squared Fejér convolution preserves the zero block and multiplies each score by $\lambda_m^2$, with $\lambda_m=0$ beyond $M$. Absolute summability permits subtraction. The **loss** on smoothing is therefore
$$
 \sum_m(1-\lambda_m^2)d_m
 \le(1-\lambda_1^2)(d_1+d_{-1})
 \le8A_1(1-\lambda_1^2)
$$
because $\|s_{\pm1}\|_{\rm TV}\le2$. For the triangular weights $w_j=(n-|j|)_+$, the squared first difference sums to $2n$, and $\sum w_j^2=n(2n^2+1)/3$. The normalized lag-one autocorrelation gives the displayed $\lambda_1$. Apply the transverse assignment and coefficient rounding estimates of (Q4) **after** smoothing. The final admissible score is at most $s_n$. Conversely every enumerated pair is feasible in (Q3). This proves T1. The argument controls a one-sided error in the maximum. It does not give a two-sided norm estimate on the omitted pressure harmonics.

For example $1-\lambda_1^2\le3/n^2$ and $\rho\le10/n^2$ yield the explicit sufficient constant $24A_1+8oB_\Sigma+160A_\Sigma$ divided by $n^2$. In (Q5) and (R1) one may use the smaller valid bound. The smoothing proof still requires an admissible nonnegative pair. Deleting high modes of a pressure without preserving positivity is not justified.

## A finite conic alternative to enumeration

Keep the same transverse nodes and angular degree but allow real coefficients. Use one cosine polynomial per node on each list, with equal total means, both symmetries, and design norm sum at most one as in (Q1). For each polynomial $h=b_0+2\sum_{m=1}^M b_m\cos(m\theta)$ impose
$$
 b_0\ge0,\qquad |b_m|\le b_0,\qquad
 h(2\pi j/J)\ge\delta b_0,\quad 0\le j<J,\qquad
 \delta=n^{-2},\quad J=4n^2 M(M+1).
$$
The derivative is bounded by $M(M+1)b_0$, so the possible drop from a nearest sample is at most $\pi b_0/(4n^2)$. This includes $b_0=0$. The feasible coefficient set is compact by the norm sum and mass balance. Denote its maximum score by $\widehat s_n$. Then
$$
 0\le S_Y-\widehat s_n\le
 \widehat E_n=8A_1[1-(1-\delta)^2\lambda_1^2]
 +\frac{8o}{n^2}B_\Sigma . \tag{T2}
$$
Indeed smooth the maximizing forces as before, then mix each with its own angular mean with weight $\delta$. This preserves every zero-mode moment, contracts the design norm, and multiplies nonzero harmonics by an additional $1-\delta$. Assign to nodes by nearest projection with symmetric splitting at ties. The result satisfies the sample margins and the moment bounds by positivity. The proof of T1 applies with the modified multipliers and no coefficient rounding. Neither T1 nor T2 assumes a transverse contact topology.

**Optimization form.** In real coefficient coordinates $x$ on the balanced symmetry subspace, the signed score is $b(x)^2-\|Fx\|_2^2$ by the single negative direction of (Q3). Here $b$ is the normalized negative-mode force component and $F^TF$ is the stable inverse Gram matrix on this finite space. Equivalently diagonalize the restricted signed matrix, taking the square root of the sole positive eigenvalue if present and the square roots of the absolute negative eigenvalues. Use $b=0$ if none is positive. A half-turn reverses the carrier sign and preserves feasibility and score since $J$ is even. With the spectral choice of $b$, the positive eigenspace is also odd under that half-turn in the ordinary coefficient inner product, since the even subspace has nonpositive score. Thus
$$
 \sqrt{\widehat s_n}=\max t,\qquad
 t\ge0,\qquad \|(Fx,t)\|_2\le b(x)
$$
together with the above linear constraints and the sum of Euclidean design norms (implemented with auxiliary radii). The zero solution covers score zero. This is a second-order cone program with $O(n^3)$ coefficient variables and $O(n^6)$ sampled scalar constraints before symmetry reduction. The orders count model size, not runtime. A floating-point optimum alone is not a certificate.

**Checking a computed result.** If $0<l\le\widehat s_n\le u$ are certified, invert $[l,u+\widehat E_n]$ to get $K_Y\in[1/(u+\widehat E_n),1/l]$. The relative width is $(u-l+\widehat E_n)/l$. A feasible point by itself gives only the lower score $l$. Alternatively an admissible displacement with $Q[v]<0$ gives an independent upper bound on $S_Y$ of $\max_{y\in Y}\|Cv(\cdot,y)\|_2^2/(-Q[v])$ by testing the optimal design. This can be paired directly with any positive feasible force score. No conic solve or new terminal-load sign is reported here.

## Reading the placement certificates

For the one-field test use the **maximum secant** $M_F$ of (R2), including the inward derivative at the installed row. The three cases are $M_F\le -T$ (pair certified), $-T<M_F\le T$ (inconclusive) and $M_F>T$ (strict loss). A zero exact margin may prevent termination. With reciprocal enclosures $0<L_Y\le S_Y\le U_Y$ for both design classes, a dimensionless stiffness penalty is bounded by
$$
 \max(0,L_P/U_R-1)\le\frac{K_R-K_P}{K_P}
 =\frac{S_P}{S_R}-1\le U_P/L_R-1.
$$
The direction of the ratio matters. Overlapping reciprocal intervals alone do not certify equality. Near the ceiling both reciprocals tend to zero, so an absolute score tolerance does not give uniform relative budget precision.

A pressure with finite angular support in frequency would be a trigonometric polynomial on almost every transverse slice. Under the open-arc hypothesis in Q, complementarity would force every such conditional polynomial to vanish. This excludes exact finite Fourier truncation in that regime. It leaves open finite representations in other functions.

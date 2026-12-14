# Supplementary material for the stiffness cost of replacing continuous connections by point springs in plate buckling with unilateral contact

## Guide to the analysis

This Supplement accompanies the article on discrete connections between periodic plates. The article defines the plate energies, the gap $g$, the permitted strip and the stress increment $d$ in Sections 2 and 3. Equations (1) to (15ax), Figures 1 and 2 and Tables 1 to 4 are in the article. The equations numbered (16) to (19) and Table 5 are here. Supplementary results S2 to S16 retain the indices of the corresponding analytical certificates. The article has its own Theorems 1 to 13. Sections Z.20 to Z.22 distinguish recovery of the initial slope from exact cost equality. Sections Z.15 to Z.19 give the finite-count site test, layout recovery and explicit stress bounds. Sections Z.10 to Z.14 give the combined spectral price and its general cone formulation. Appendix Y identifies the transverse distribution. Appendix Z treats redistribution, wave selection, slip cancellation and the exchange of normal and tangential stiffness. Appendices A to U concern the scalar model. Appendix V proves Theorem 3 for tangential work at a fixed footprint. Appendix W proves Theorem 4 and the derivative formula for two prescribed rows. Appendix X proves Theorem 5 for the area contribution including mixed designs.

**Reading the proofs.** For the sharp fixed-target law read Sections 5 to 7 of the article with A and B. For uniformity read J, and for the mandatory identical-spring constraint read K. The small-count statements use E to I and L to P. Notes 1 and 2 identify the limits to which the coefficients belong. The verification data in Note 3 serve a different purpose from the analytic lower bound for arbitrary sites.

**Prescribed stress.** For Theorem 2 of the article the initial interval uses the projected chord estimate F36, with the odd-sector test from the all-load analysis. Appendix U bounds the exposure on the remaining closed cells using the reciprocal force test in Q. A stress cell is accepted only if it has an admissible field, a positive force score and the required strict exposure sign. The extension of the count law uses the separate row theorem in S. The area law is conditional on positive area mass. No area component is inferred from the end of an interval certificate.

**Notation.** The transverse installation clearance is fixed and positive. The harmonic convention uses angular probability for averages and physical length for work. We write $b_*=L\Lambda_\star$, $H_I=\zeta(3)/(16\pi^3)$, $j_0=\mathfrak b/2$ and $k_0=L/j_0$. The total stiffness in the row regime is $2b_*$. Local symbols introduced within a proof have that proof's scope. In particular the index $n$ for approximation of the inverse cost in T is independent of the physical count $N$.

**Proof dependencies and data.** The [projected chord argument](../../docs/FINITE_LOAD_PLACEMENT.md) gives F36. The [odd-sector screen](../../docs/ALL_LOAD_PLACEMENT.md) and [row theorem](../../docs/ALL_TARGET_DISCRETENESS.md) supply the hypotheses used beyond onset. The [interval proof record](../../docs/PAIR_RECHECK.md) calls (U.6) P1. The [closed-cell ledger](../../verification/analytical_validation/pair_certificate_results.txt) reports the chosen trial, the upper bound and the endpoint increments in millionths of a MPa. The [numerical protocol](../../verification/analytical_validation/paper1_checks/README.md) specifies the floating-point calculations. The field and force trials share inputs. Their final directed inequalities are checked separately.

## Supplementary Note 1. Continuous cost and order of limits

Use the two-row quotient (15) of the article. The first construction establishes convergence without a rate. A separate expansion identifies the onset coefficients.

An exact convergent representation can also be given using a finite polynomial optimization at each term, with exact input constants or arithmetic over their ordered coefficient field. Nondimensionalize each axis and enumerate all pairs of finite trigonometric polynomials in $2\pi x/L$ with polynomial transverse coefficients and rational real coefficients. For a definite enumeration at stage $n$, allow Fourier and transverse degrees at most $n$ and rational coefficients $p/q_0$ with $|p|\le n$, $1\le q_0\le n$ in fixed dimensionless coordinates. Append previously unlisted trials in lexicographic coefficient order, with rational numbers in lowest terms and zero padding for the coefficient arrays. Index the resulting list by $j$ in (16).

For each pair add the constant relative opening $[-\min C u]_+$ on the closed overlap, and denote the repaired trial by $v_j$. Its minimum gap before repair is an algebraic extremum over the input coefficient field. Substitute the circle coordinates $(c,s)=(\cos\theta,\sin\theta)$ and minimize a polynomial on $c^2+s^2=1$ and the closed transverse interval, including both endpoints. Real polynomial quantifier elimination handles stationary continua as well as isolated extrema. The forms (1) and $T$ on each trial integrate exactly by Fourier orthogonality and polynomial antiderivatives. Define $h_j$ by (15) on $v_j$ and take $h_j=0$ when $T[v_j]=0$. Then

$$
 \Lambda_\star=\lim_{n\to\infty}\max_{j\le n} h_j .
 \tag{16}
$$

Periodic smoothing, Fourier truncation and polynomial approximation in transverse $H^2$ give density before repair. The repair tends to zero along any approximating sequence for an admissible field by the uniform embedding. At each field with positive $T$ the quotient is continuous. These observations prove (16). It is a monotone variational limit with no asserted finite-term error rate. The following onset formula provides more direct access to the mechanical parameters.

## Second-order continuous budget

Fix the phase and scale of a global minimizer by its free fundamental projection, equal to that of $u_0$. In the sheet-interchange even sector the remaining relative affine displacement is a constant opening. Write $r$ for unit relative opening and $f$ for the even stable complement, excluding the free critical eigenspace and affine kernel while retaining every stable transverse mode at the fundamental longitudinal frequency. Let $H_0=(B-\sigma_0G)|_{\mathrm{stable,even}}$. At fixed small $f$ the energy-minimizing constant correction is $-\min(g_0+Cf)$, since the sum of row openings is positive in a neighborhood of the base solution. The two base zeros $P_-=(0,0)$, $P_+=(L/2,o)$ are interchanged by symmetry. Normalized stable fields have a uniform Hölder modulus, so the correction is $-Cf(P_-)+o(\|f\|)$ uniformly because any minimizing point of the perturbed gap tends to the two-point zero set. Define

$$
 \mathcal L f=f-rCf(P_-),\qquad
 z(f)=T(u_0,\mathcal L f),\qquad
 J=\frac{z(H_0^{-1}z)}{L}\ge0 ,
$$

with $T(\cdot,\cdot)$ the bilinear row form. Expanding the quotient at $\|f\|=O(\Lambda)$ gives $d=\mathfrak b\Lambda+\{H_0[f]+2\Lambda z(f)\}/L+o(\Lambda^2)$ at the minimum. The exact constant repair of $f=-\Lambda H_0^{-1}z$ supplies the matching trial. Thus

$$
 \boxed{\quad \Lambda_\star=\frac{d}{\mathfrak b}
              +\frac{J}{\mathfrak b^3}d^2+o(d^2).\quad} \tag{17}
$$

A convergent spectral expression for $LJ$ is $\sum_\ell |z(e_\ell)|^2/(1-\sigma_0\tau_\ell)$, where $e_\ell$ are $B$-orthonormal on the stable even space, $G(e_\ell,v)=\tau_\ell B(e_\ell,v)$, including an orthonormal basis of the geometric nullspace. Boundedness of $z$ and the stable gap ensure convergence. For each nonzero Fourier harmonic the transverse solutions follow from (3) with the corresponding wave number and eigenstress, or from its four-component transfer exponential. At the zero harmonic the transverse operator is $D_s\partial_y^4$ on the affine-free subspace. Equations (3)–(4), (7) and (17) give the coefficient through cubic order in $d$.

$$
 \lim_{N\to\infty} N^3(K_N^\star-K_\infty^\star)
 = \frac{16 L^4 H_I}{D_r}
 \left(\frac{d^2}{\mathfrak b^2}+\frac{2Jd^3}{\mathfrak b^4}+o(d^3)\right)
 \quad(d\downarrow0). \tag{18}
$$

Equation (18) takes the inner limit at fixed positive $d$. Appendix J supplies the additional estimates for a simultaneous limit and distinguishes the accuracy needed for the cubic correction.

## Comparison with bilateral kinematics

Removing the nonpenetration constraint permits a zero mean relative opening. For two uniform rows, the free critical row quotient then has eigenvalues $\Delta_\epsilon^2$ and $\Sigma_\epsilon^2$ per longitudinal phase. Thus $\Lambda_{\star,\mathrm{bil}}=d/\Delta_\epsilon^2+O(d^2)$ by complementary coercivity. The equal-amplitude phase is simple within each complex harmonic and its transverse gap remains exposed at the permitted extremes. The phase lower bound and grid upper bound of Sections 5–7 apply to the bilateral space since the local test ball requires no contact margin, the positive complement can be minimized without an obstacle, and the nonzero first harmonic replaces the mean in the count argument. Hence the same interior coefficient multiplies $\Lambda_{\star,\mathrm{bil}}^2$. The ratio of sharp excess-stiffness coefficients tends to

$$
 \left(\frac{\Delta_\epsilon^2}{2\Delta_0^2+\Delta_\epsilon^2}\right)^2 .
$$

Taking $\epsilon\downarrow0$ subsequently gives $1/9$. The corresponding continuous-budget ratio tends to $1/3$. These are different observables. Neither number represents a strength multiplier or an instruction to install a connector at a free edge.

## Supplementary Note 2. Fixed counts, identical springs and phase

Let $d=\sigma_\star-\sigma_0$ and $k_0=2L/\mathfrak b$. The stiffness excess follows three distinct laws. Appendices H to K give the proofs. The clearance and plate dimensions stay fixed throughout these limits.

**Location and count.** In the range (H1), which includes both examples, the best single level is the middle line for three sites. Four equal springs on two antipodal pairs in quadrature beat every single-level layout. At six, regular triples on the two outermost lines first integrate all squared free openings exactly. Only the statement about six needs no extra shape bounds beyond Section 3. For a general count below six with positive maximum free work $J_N$, the excess starts at $(L/J_N-k_0)d$. For each fixed count of six or more with selectable strengths, the linear term vanishes but the quadratic term is strictly positive. Equation (I3) accounts for the first change of the design itself, including changes to phases and strengths.

**A common limit.** Write $\mathcal E_N=K_N^\star-K_\infty^\star$. Theorems S5 and S6 connect the count expansion to the onset expansion as follows.

$$
 \mathcal E_N=B_N d^2+o_N(d^2)\quad(N\ge6),\qquad
 \lim_{N\to\infty}N^3B_N=
 \lim_{\substack{N\to\infty\\ d\downarrow0}}\frac{N^3\mathcal E_N}{d^2}
 =\frac{\zeta(3)L^2 k_0^2}{4\pi^3D_r}. \tag{19}
$$

The high harmonics of the continuous spring traces are proportional to the purchased budget. This extra small factor and a separate scaling of the affine opening make the count estimate uniform down to onset. The relative remainder in (J1) is $O(N^{-1})$. It is an upper bound on the error order, with geometry-dependent constants.

**Identical springs.** Exactly $N$ identical springs give the same leading joint cost at even counts. An odd count leaves at least one site of imbalance between the two sides. The admissible tilt of the opening converts that imbalance into a larger loss. Equation (K1) gives the relative excess at odd counts as $C_0^2/(A E_0 N^2)$ to leading order, about $0.666656/N^2$ and $0.666551/N^2$ in the two examples. At seven identical springs (K2) gives normalized free work in $(1.10948795,1.10948796)$ and $(1.10887605,1.10887606)$, respectively. Six already achieve the larger continuous slopes in Appendix F. Seven identical springs require more total stiffness than six near onset. On the same optimal seven positions the loss can be removed to first order by giving each of the three springs in one row $4/3$ times the stiffness of each of the four in the other. Allowing independent stiffnesses removes the integer obstruction. These comparisons concern total normal stiffness at a specified stress.

## Why adding two identical springs can cost more

At six, eight and ten identical sites, exactness of the first two Fourier moments forces regular polygons on each row. At first order the rows can slide past one another. The second-order force at a point has a compliance contribution from the opposite row and another from the contact reactions. Their relative signs change with the number of sites per row. Appendices L to O resolve the resulting competition and prove that the minimizing layouts persist over a positive interval of stress increments in the two examples.

With a common origin and pitch $L/l$ on each row, $l=N/2$, the optimal shift is zero at six, $L/8$ at eight, and zero at ten. The second-order excess coefficients in the 20 mm example are approximately $14.886$, $2.090$ and $2.574$ million $\mathrm{N}/(\mathrm{mm}\,\mathrm{MPa}^2)$, respectively. In the 40 mm example they are $1.527$, $0.208$ and $0.238$ million in the same units. Thus eight identical sites require less total stiffness than ten sufficiently close to onset. The two costs have the same first derivative there. This comparison concerns exactly the specified number of equal springs. With free strengths and an upper count constraint the optimum cannot increase when more sites become available.

At five identical sites the two-line assumption already fails at first order. Appendix N excludes every arrangement on two levels, including arbitrary longitudinal phases. At three identical sites and at four sites with free strengths, Appendix P proves positive-load persistence of the middle triangle and the two quadrature pairs. The intervals of exact persistence are existence results. The much smaller explicit comparison intervals in Appendices H, K and N quantify particular strict inequalities.

## Supplementary Note 3. Field, stiffness and count checks

**Free response.** An independent calculation propagated $(W,W',W'',W''')$ from the two free ends, imposing zero moment and effective shear there, continuity through the second derivative at an interior source and a right-minus-left jump of $1/D_s$ in the third derivative. End sources were evaluated by the interior limit. Before symmetrization, the four-point matrices at harmonics 1, 2, 5, 12 and 24 in each geometry agreed with the decaying-basis construction to relative Frobenius error below $10^{-48}$ at common inputs. This measures agreement of two high-precision evaluations. The free eigenvalue and material constants were shared. At the fundamental, adding the carrier outer product divided by $d$ removed the negative pole. At increments $10^{-5},10^{-8},10^{-11}$ MPa the corrected diagonal approached 7.11116403 and 3.97175482, respectively, at the first permitted level in single-sheet coordinates.

**Continuous layout.** We assembled the two-sheet energy independently of the Green matrices using integrated Chebyshev polynomials and angular cosines orthonormal in angular probability. The symmetric slice retains the constant relative opening. After scaling the stable coordinates $z$ to unit energy and writing $a$ for the negative coordinate, the constraint $a\ge\sqrt{1+\|z\|^2}$ fixes at least one unit of negative free work. Minimizing the largest candidate row norm then estimates the reciprocal square root of the budget. The contact constraints were refined at violated samples. We compared the extreme pair, a pair shifted inward by one transverse step, the cuts with the midpoint, the cuts with a reflected interior pair, and all permitted levels on the grid. Additional levels could receive zero stiffness.

**Table 5.** Strip budget estimates in N/mm under joint refinement. Columns show angular order and transverse polynomial degree. Entries are floating-point diagnostics.

| $o$ (mm) | $d$ (MPa) | (6,12) | (12,20) | (18,28) | (24,32) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 0.000001 | 0.041580262 | 0.041581159 | 0.041581347 | 0.041581416 |
| 20 | 0.010000 | 1410.20 | 1420.39 | 1421.14 | 1421.27 |
| 20 | 0.020055 | 39248.65 | 39699.71 | 39790.74 | 39805.90 |
| 20 | 0.020800 | 715089.01 | 793020.29 | 821596.37 | 825436.14 |
| 40 | 0.000001 | 0.014800588 | 0.014800702 | 0.014800727 | 0.014800736 |
| 40 | 0.010000 | 715.03 | 718.70 | 718.95 | 719.05 |
| 40 | 0.014470 | 4858.02 | 4903.98 | 4908.83 | 4910.02 |
| 40 | 0.015650 | 122668.00 | 133489.10 | 134716.28 | 135071.76 |

Four pairs of angular order and polynomial degree, $(6,12),(12,20),(18,28),(24,32)$, gave 160 solves over the eight targets and five families. The finest design grid had 81 levels. Contact was sampled at 161 transverse points with angular refinement. Of the 160 solves, 81 met the requested solver tolerance and 79 returned reduced accuracy. The largest primal and dual residuals were $1.02\times10^{-6}$ and $1.01\times10^{-7}$ rounded up. A finer angular scan found a minimum scaled gap of approximately $-1.44\times10^{-5}$. The raw fields consequently cannot serve as admissible trials without further checks. The gap scan and solver residuals use the scaled coordinates of the computational supplement. Appendix U verifies a lifted polynomial on the entire overlap and recomputes its energy independently. Its force construction uses the Ritz pressure multipliers as candidate weights. Thus the two tests share inputs. Only positive force scores furnish upper costs. Filtering a fixed pressure more weakly can even produce a nonpositive score.

At $d=10^{-6}$ MPa the finest unrounded strip estimates differ from the directed continuous budgets by relative amounts of $2.24\times10^{-6}$ and $8.03\times10^{-7}$, respectively. These errors exceed the relative grid excess at large counts, which is why Table 1 uses separate interval calculations. At the two targets 0.020800 and 0.015650 MPa, the finest pair and strip estimates differed by relative amounts of about $2.47\times10^{-7}$ and $8.12\times10^{-7}$. Moving each row inward by 0.125 and 0.250 mm, respectively, increased the estimated costs by 10.14% and 11.91%. These finite moves depend on the chosen mesh. Eight additional linear programs allowed 4050 independent purchases on a 50 by 81 grid. They tested only 50 translates of one repaired field. Since its squared gap has angular degree at most 48, exact phase averaging predicts a normalized minimum of one, reproduced to within $2.45\times10^{-15}$. This checks translation and normalization. Stability against all admissible fields still requires the argument in Appendix U.

**Discrete excess.** At the common increment in Table 1, directed calculations enclosed each continuous and aligned-grid budget separately. Two floating-point refinements used 2000 and 3000 harmonics and 8192 and 16384 phase samples, respectively. Each of the 32 resulting budget brackets contained the corresponding directed grid interval. The two implementations share the analytical reduction. Separate tests evaluated (11) in 480 signed complex-moment cases, including equality on regular polygons. Symbolic integration of the whole-line kernel in (9) and the factors of two in (12)–(14) reproduced the coefficient in (7). Tests of the positive reconstruction in Appendix T also verified the two convolution multipliers and norm contraction for 49 orders. These calculations address normalization and the attaining family. The lower bound for arbitrary locations follows from Section 6.

## Appendix A. Free-mode identification and normalization for (1)–(6)

Here $\Omega_i=(0,L)\times I_i$ with periodic traces in $x$. Bilinear forms use polarization, for example $T(u,v)=\sum_r\int(Cu)(Cv)\,dx$ for real fields. Complex Fourier tests use conjugation of the first argument. For a transverse coefficient $W$ at $k=2\pi m/L$, integration in $x$ reduces the free quotient to

$$
 \frac{D_s\int_{-a}^a [|W''-\nu k^2W|^2+
 (1-\nu^2)k^4|W|^2+2(1-\nu)k^2|W'|^2]\,ds}
 {tk^2\int_{-a}^a |W|^2\,ds}. \tag{A1}
$$

Stationarity gives the differential and natural boundary equations (3). At $m=0$ the geometric work vanishes. For $|m|\ge2$ (A1) exceeds $D_sq^2/t$, the constant-trial upper bound for the first level at $m=1$. For $m=1$, the even-sector determinant is

$$
 \det\begin{pmatrix}
 (r_-^2-\nu q^2)\cosh(r_-a)&(r_+^2-\nu q^2)\cosh(r_+a)\\
 r_-[r_-^2-(2-\nu)q^2]\sinh(r_-a)&
 r_+[r_+^2-(2-\nu)q^2]\sinh(r_+a)
 \end{pmatrix}=0 . \tag{A2}
$$

For the odd sector interchange $\sinh$ and $\cosh$ in the two rows. In the interval $\sqrt{1-\nu^2}\le\eta<1$ select the smallest admissible root over both determinants and verify a simple even first shape as assumed. A sufficient isolation check at $m=1$ is $(1-\nu^2)q^2+2(1-\nu)(\pi/b)^2>q^2$. Indeed (A1) on the codimension-one space of zero transverse mean then exceeds the constant-trial quotient by Poincaré. Reflection parity and a nonzero mean imply an even first shape. The factors in the denominator of (4) are positive since $\eta\ge\sqrt{1-\nu^2}>1-\nu$. The absolute scale of the $A_\pm$ follows by integrating their cosh products in (3), using $\int_{-a}^a\cosh(rs)\cosh(ps)\,ds=\sinh((r+p)a)/(r+p)+\sinh((r-p)a)/(r-p)$ with the continuous value at coincident arguments.

Explicitly $\phi_1(y)=\phi(y+a-o)$ and $\phi_2(y)=\phi(y-a)$. At $0,o$ the complex gap amplitudes are $z_\mp=(\mp\Delta_0 a_S+\Sigma_0 a_A)/\sqrt2$. Thus $|z_-|^2+|z_+|^2=\Delta_0^2|a_S|^2+\Sigma_0^2|a_A|^2$ and $|z_-|+|z_+|\ge|z_+-z_-|$. Substitution into the affine interpolation identity in Section 3 gives its bound without assuming real or in-phase modal amplitudes. At the two spring rows use the same formulas with subscript $\epsilon$. The factor $1/2$ in oscillatory row and geometric work comes from $\int_0^L\cos^2(qx)\,dx=L/2$.

The assumptions admit an open parameter range. Fix a width and wavelength satisfying the strict isolation check, fix $0<\epsilon/o<1/2$, and let $o$ approach $b$ from below. The two shifted shapes then coincide in the limit, so both $\Delta$ values tend to zero while both $\Sigma$ values stay positive. Continuity gives both strict tests in (5) for sufficiently close, distinct widths. A representative base field is $(\phi_1\cos(qx)+\Delta_0/2,\ \phi_2\cos(qx)-\Delta_0/2)$.

## Appendix B. From work to the sharp coefficient in (7)–(14)

For row traces use $\widehat g(m)=L^{-1}\int_0^L g(x)e^{-imqx}dx$. For a force **measure** use $p(m)=\int e^{-imqx}dp(x)$, so a discrete force at $x_0$ has moment $p\,e^{-imqx_0}$ and the work is $\sum_m\overline{p(m)}\widehat g(m)$ for the corresponding complex pairing. Thus a compliance defined for a unit line-density harmonic is divided by $L$ in the force-moment metric. The single-sheet transverse Fourier integral is $1/(4D_s|k|^3)$ since $\int_{\mathbb R}(1+s^2)^{-2}ds=\pi/2$. Adding the sheets, dividing by $L$ and substituting $k=mq$ gives precisely (9). In particular neither row count nor a second factor of two for real Fourier phases belongs in $\gamma$.

For (10), the equation for $v_\tau$ reads $Q(v_\tau,w)=\langle p_\tau^*-p,Cw\rangle$ for $w\in V$. Consequently $\|p-p_\tau^*\|_{R^V}^2=Q[v_\tau]$ and $\sum |p_i-k_i g_i|^2/k_i=S_\mu[v_\tau]$. The minimum of the perturbed quadratic at this feasible point is $D_\tau-Q[v_\tau]-S_\mu[v_\tau]\ge0$. Average and insert the identity for $\langle D_\tau\rangle$ to obtain (10). The dual quantity is a seminorm on all force measures. Only the induced functional on $V$ is measured.

On a row with moved forces $\widetilde p_i(\tau)$ at $\theta_i$, define

$$
 P_{rj}(m)=\sum_{i\to r}e^{-im\theta_i}
     \int_0^{2\pi}\widetilde p_i(\tau)e^{ij\tau}\frac{d\tau}{2\pi}.
$$

In the sign convention of Section 5 this gives the reference moment $b_*\widehat g_r(j)\mathbf1_{m=j}$. For (11), the function $f(z)=\sum_i b_i/(1-\sqrt{t_0}e^{\mp i\theta_i}z)$ has constant coefficient $a_0$ and squared Hardy norm $\sum_{\ell\ge0}t_0^\ell|a_{\pm\ell}|^2$. For distinct nodes the squared norm of the projection of the constant onto their kernel span is $1-t_0^n$. Applying Cauchy–Schwarz to $f(0)$ yields (11) for arbitrary complex weights. The integral converting this bound into (12) satisfies

$$
 \lim_{n\to\infty}n^3\int_0^T\frac{u^2\,du}{e^{nu}-1}
 =\int_0^\infty v^2\sum_{s=1}^\infty e^{-sv}\,dv
 =2\zeta(3).
$$

Both signs of $\ell$ contribute and $\Gamma(3)=2$. The minimum of $\alpha_1^{-3}+\alpha_2^{-3}$ at total count fraction one is $16$. Hence $16\cdot2\zeta(3)\gamma(L\Lambda_\star)^2=16L^4H_I\Lambda_\star^2/D_r$. The units of $L^4\Lambda_\star^2/D_r$ are N/mm, exactly those of a purchased stiffness.

For (13), an unshifted grid of $n$ points acts on a trace mode by $n^{-1}\sum_{i=0}^{n-1}e^{2\pi i(j-m)i/n}=\mathbf1_{n\mid(j-m)}$. Adding an origin $\theta_r$ multiplies this by $e^{i(j-m)\theta_r}$. Subtracting the continuous work removes $j=m$. The squared force scale is $b_*^2$. The two tails give $2\sum_{\ell>0}\ell^{-3}$. This independently reproduces the coefficient in the upper bound.

**Reproducing the attaining design at a specified count.** The explicit margin in (14) suffices for all sufficiently large counts. To test a given count directly, use the following common-density construction. For $N\ge2$ take $n_1=\lfloor N/2\rfloor,\ n_2=N-n_1$ and set

$$
\begin{aligned}
 T_N[u]&=\sum_{r=1}^2\frac{L}{n_r}\sum_{i=0}^{n_r-1}g(x_{ri},y_r)^2,\quad
 x_{ri}=L(i/n_r+\theta_r/(2\pi))\pmod L,\\
 \Lambda_N^{\mathrm{grid}}&=\sup_{\mathcal K,\,T_N[u]>0}
 \frac{(\sigma_\star G[u]-B[u])_+}{T_N[u]}. \end{aligned}\tag{B1}
$$

If a field with $T_N=0$ has negative target energy, no finite stiffness on that grid suffices. For sufficiently large $N$ Section 7 excludes this case. The exact common-density design has $k_{ri}=L\Lambda_N^{\mathrm{grid}}/n_r$. Compute the supremum as the limit (16) using $T_N$ in place of $T$. It is a one-sided, convergent characterization without a certified truncation error. The budget $2L\Lambda_N^{\mathrm{grid}}$ is bounded below by $K_N^\star$ from (2) and above by twice the larger corrected row budget (14) because raising either smaller budget preserves feasibility. The two corrections differ by $O(N^{-4})$ because the counts differ by at most one. The exact grid design therefore attains the same leading coefficient. At a fixed finite count, using the continuous budget on the grid can leave the target unstable.

## Appendix C. Explicit strip calculation of the second-order coefficient

This appendix gives a second route to $J$ in (17), including the zero-frequency contribution and the subtraction at the critical pole. Use physical transverse coordinates and $s_1=1,s_2=-1$. For a sheet $i$, $\delta_z$ denotes the transverse evaluation functional at $z\in I_i$. On the even stable space the functional $z$ of Supplementary Note 1 equals the restriction of a reflection-invariant functional on the full space given by

$$
 z_{\mathrm{ext}}(v)=\sum_r\int_0^L [\Delta_0+F(y_r)\cos(qx)]Cv(x,y_r)\,dx
       -L\Delta_0[Cv(0,0)+Cv(L/2,o)] . \tag{C1}
$$

Indeed $T(u_0,r)=2L\Delta_0$ for a unit relative opening and the two point values coincide on even fields. The extension annihilates all affine fields (including relative tilt since $y_1+y_2=o$) and odd-sector fields. Its Fourier **density** coefficients are

$$
 h_{im}=s_i\left[\sum_r
 \left(\Delta_0\mathbf1_{m=0}+\tfrac12F(y_r)\mathbf1_{|m|=1}\right)\delta_{y_r}
 -\Delta_0(\delta_0+(-1)^m\delta_o)\right]. \tag{C2}
$$

In particular $z_{\mathrm{ext}}(v)=L\sum_{i,m}\langle h_{im},\widehat v_{im}\rangle$ for real fields, with conjugate harmonics paired. In the notation below $U_{im}(\sigma)=\langle h_{im},H_{im}(\sigma)h_{im}\rangle$, where $H_{im}$ is the free strip inverse for a unit Fourier **density**. A unit force moment requires the Fourier normalization below.

For $k=|m|q>0$ translate $I_i$ to $[0,b]$ and apply the same translation to test and source positions. For state $(W,W',W'',W''')$, put

$$
 A=\begin{pmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\
 \sigma t k^2/D_s-k^4&0&2k^2&0\end{pmatrix},\quad
 E_k(y)=\exp(yA),
$$

$$
 D_k=\begin{pmatrix}-\nu k^2&0&1&0\\0&-(2-\nu)k^2&0&1\end{pmatrix},
 \quad U=\begin{pmatrix}1&0\\0&1\\\nu k^2&0\\0&(2-\nu)k^2\end{pmatrix}.
$$

The boundary conditions at the left end admit precisely the initial columns $U$. For a source at $\xi$, propagate a jump $j=e_4/D_s$ and solve the two right boundary equations. Away from a pole this gives

$$
 H_{im}(y,\xi;\sigma)=e_1^T\!\left[
 \mathbf1_{y\ge\xi}E_k(y-\xi)j
 -E_k(y)U[D_k E_k(b)U]^{-1}D_k E_k(b-\xi)j\right]. \tag{C3}
$$

Take endpoint sources by interior limits. The interior shear $D_s[W'''-(2-\nu)k^2W']$ at a loaded left edge is $+1$ for a positive unit force, and at a loaded right edge is $-1$. These signs follow by integration by parts. $W,W',W''$ are continuous at an interior force and $D_s[W''']=1$ there. These conventions preserve reciprocity.

The constant harmonic has balanced resultant and first moment on each sheet. Its unit moment diagram rises linearly from zero to $\epsilon$, stays constant to $o-\epsilon$, and falls linearly to zero at $o$, up to an immaterial overall sign. Complementary energy gives $U_{i0}=\Delta_0^2(o\epsilon^2-4\epsilon^3/3)/D_s$. At $m=1$ the normalization $tq^2\int\phi_i^2=1$ gives a pole residue $|\langle h_{i1},\phi_i\rangle|^2$. For sheet 1 the two row terms in (C2) pair with $\phi_1$ to give $\Delta_\epsilon^2/2$ and the endpoint terms give $\Delta_0^2$. Both differences reverse for sheet 2 and so does $s_i$. Thus the pairing is $\mathfrak b/2$ on each sheet. With the normalization in (3), the singular part at $\sigma_0-\delta$ is therefore $\mathfrak b^2/(4\delta)$ per sheet and per signed harmonic. This gives

$$
 J=\sum_{i=1}^2\left[ U_{i0}
 +2\lim_{\delta\downarrow0}\left(U_{i1}(\sigma_0-\delta)
                  -\frac{\mathfrak b^2}{4\delta}\right)
 +2\sum_{m=2}^{\infty}U_{im}(\sigma_0)\right]. \tag{C4}
$$

One may evaluate the finite part algebraically using derivatives at the pole. With $d_1(\sigma)=\det[D_q E_q(b)U]$ and $n_i(\sigma)=d_1(\sigma)U_{i1}(\sigma)$, form $n_i$ from (C3) using the adjugate before setting $\sigma=\sigma_0$. The simple first transverse eigenvalue gives a simple zero of $d_1$ (the derivative pairing of the pencil with the normalized eigensolution is $-tq^2\int\phi_i^2=-1$). Taylor division yields

$$
 \operatorname{FP}_{\sigma_0}U_{i1}
 =\frac{n_i'(\sigma_0)}{d_1'(\sigma_0)}
 -\frac{n_i(\sigma_0)d_1''(\sigma_0)}{2d_1'(\sigma_0)^2}.
$$

Here the primes differentiate stress at fixed geometry and wave number. All entries are entire in stress by the matrix exponential series. This formula avoids subtracting divergent compliance values.

The inverse pole is simple in the spectral parameter in each sheet and phase. Projecting out the normalized first mode gives exactly the finite part in (C4), since the other eigenvectors are $G$-orthogonal to it. The factor $L$ from integrating Fourier work cancels the $1/L$ in the definition of $J$. The factors 2 now count positive and negative longitudinal harmonics. The variational derivation of (17) gives $d=\mathfrak b\Lambda-J\Lambda^2+o(\Lambda^2)$. Inverting this scalar relation gives $+J/\mathfrak b^3$, and squaring yields $2J/\mathfrak b^4$ in (18).

A tail bound allows independent truncation of (C4). Choose $M\ge1$ with $(M+1)qb\ge1$ and set $c=\min\{1-\nu^2-\sigma_0t/[D_s(M+1)^2q^2],\,2(1-\nu)\}>0$. For $m>M$, rescale by $|k|$ in (A1). The target energy controls $cD_s|k|^3(\|W\|_2^2+\|W'\|_2^2)$ in scaled variables. On a scaled unit interval containing any source, $|W(y)|^2\le2(\|W\|_2^2+\|W'\|_2^2)$ by the fundamental theorem of calculus. Each high-harmonic load in (C2) has total variation $2\Delta_0$. Duality, two sheets, two frequency signs and $\sum_{m>M}m^{-3}\le1/(2M^2)$ therefore give

$$
 0\le J-J_{\le M}\le\frac{16\Delta_0^2}{cD_s q^3 M^2}. \tag{C5}
$$

This bounds only the omitted Fourier tail. A determinant root approximation, subtraction near a pole and finite-precision evaluation of (C3) require their own error control.

**Evaluation sequence.** Specify $b,o,L,t,E,\nu,\epsilon$. Identify and normalize the lowest mode by (A1)–(A2) and (4). Check (5). Compute $\mathfrak b$ and, if a second-order onset budget is wanted, (C2)–(C5). For an exact fixed target use (15)–(16). (17) is its small-$d$ expansion. Insert the resulting line stiffness in (7), using the total count of both rows. Use (B1) for the specified finite grid. Neither the little-$o$ in (7) nor the one-sided limit (16) provides a universal finite-count or fixed-target accuracy tolerance.

## Appendix D. Bounds for the total budget

Write $\Gamma$ for the gap above $\sigma_0$ on the stable complement. A lower bound follows from Appendix A by taking the smaller of the zero-mean fundamental bound and the bound for the second longitudinal harmonic, then subtracting $\sigma_0$. Suppose a feasible field $w$ vanishes in relative opening throughout the permitted strip, with $B[w]\le(\sigma_0+d_U)G[w]$ and $d<d_U<\Gamma$. Use a trial whose free projection is the equal-sheet carrier of $u_0$, after scaling and translation. Then $G[w]\le L/(1-d_U/\Gamma)$ by the gap. Apply the target test to $w+s u_0$ for $s\ge0$, translating both fields together and averaging. The constant is at most $(d_U-d)G[w]$, the linear term is $-2sdL$, and the quadratic coefficient is at most $K\mathfrak b/2-dL$. Nonnegativity gives
$$
 K_\infty^\star\ge\frac{2Ld}{\mathfrak b}
 \left(1+\frac{d(1-d_U/\Gamma)}{d_U-d}\right). \tag{D1}
$$
For Table 2 the two trial increments are 0.021014 and 0.015981 MPa. The piecewise polynomials in the accompanying rigid-field calculation match value and slope at each join. With $z=y-o/2$ and $V=C(|z|-o/2+\epsilon)_+^2$ their gap on the overlap is $V(1+\operatorname{sign}(z)\cos(qx))^2$. The reflected sheets have equal fundamental projections. This construction permits opening outside the strip. The quotient is bounded by direct polynomial integration.

For the upper bound take the first harmonic on one sheet. Let $C_-$ and $C_+$ be the stable compliances at the target for the difference and sum of the two row evaluations. Compute them by (C3), adding $\phi_i\otimes\phi_i/d$ to remove the negative free mode. In the even and odd sectors of Section 3.3 the fundamental trace on one row is respectively the difference and sum of the two evaluations on one sheet. The opposite row has the same amplitude in modulus. With a unit free carrier the stable correction to a row amplitude is bounded by $\sqrt{C_\pm}X$, where $X^2$ is the stable fundamental target work divided by $L$. Indeed the factor two for the reflected sheet cancels the longitudinal mean of the squared cosine. The same bound holds for the complex amplitude by applying it to both components.

The even projection of an admissible field has nonnegative gap. For a nonnegative trace $g$ of first harmonic amplitude $f$, rotate the phase and use $|f|\le2\langle g(\cos)_+\rangle\le\langle g^2\rangle^{1/2}$. The odd projection only gives $\langle g^2\rangle\ge|f|^2/2$. Hence the target work divided by $L$ in either sector is bounded below by
$$
 -d+X^2+c\Lambda(a-\sqrt{C}X)_+^2,
$$
where $(c,a,C)=(2,\Delta_\epsilon,C_-)$ or $(1,\Sigma_\epsilon,C_+)$. Other harmonics have nonnegative elastic minus geometric work. Fields with zero carrier need no estimate. Minimizing in $X$ and adding the orthogonal sectors shows that, for positive denominators,
$$
 K_\infty^\star\le
 \frac{2Ld}{\min\{2(\Delta_\epsilon^2-dC_-),\,\Sigma_\epsilon^2-dC_+\}}. \tag{D2}
$$
This argument certifies feasibility without assuming that either sector has a prescribed contact set.

## Appendix E. Two sites at the onset of buckling

Use the two geometries of Section 8, with all positions and positive strengths free. Write $v=2y/o-1$, $P=F/\Delta_0$, $S=(\phi_1+\phi_2)/\Sigma_0$ as functions of $v$, and $\chi=(\Delta_0/\Sigma_0)^2$. For $0\le z\le1$ put
$$
 T(z)=\frac{1+P(z)}{S(z)+z},\qquad
 \tau=T(z_*),\qquad
 P'(z_*)[S(z_*)+z_*]=[1+P(z_*)][1+S'(z_*)]. \tag{E1}
$$
Primes here mean derivatives in the dimensionless coordinate. The root in $(0,1)$ is unique.

**Theorem S2.** At fixed count two, as $d\downarrow0$,
$$
 K_2^\star=\frac{Ld}{\Delta_0^2}(1+\chi\tau^2)+O(d^2). \tag{E2}
$$
The unique layout attaining this first-order coefficient, up to translation and interchange, has equal weights, both heights $o/2$ and longitudinal separation $L/2$. Every sequence optimal to first order approaches this family.

**Shape estimates.** The positive hyperbolic sums in Section 3 give $P(1)=S(1)=1$, $P$ odd, $S$ even, with nonnegative derivatives on $[0,1]$. Direct interval substitution gives
$$
 P'(0)>.995,\quad S(0)>.997,\quad S'(1)<.01,\quad
 0<\chi<.001,\quad P'''(0)S(0)>P'(1)S''(1)+2S'''(1).
$$
Thus the numerator $N$ of $T'$ with denominator $(S+z)^2$ satisfies $N''=P'''(S+z)+P''(1+S')-P'S''-(1+P)S'''>0$. The same substitution gives $N(0)<0<N(1)$. Hence there is one crossing, a strict minimum of $T$, and $.99<\tau<1$ since $P(z)\ge.995z$ and $T(1)=1$. The two values of $\tau$ are approximately $0.999933795$ and $0.999721312$, respectively.

**Reduction to free fields.** In units of $\Delta_0$ write the free gap and normalization as
$$
 H+Dv+(P(v)a+S(v)b)\cdot n,\qquad
 G/L=|a|^2+\chi|b|^2,\qquad n=(\cos qx,\sin qx).
$$
Here $a,b$ are real two-vectors local to this proof. For a probability on the sites let $J$ be the minimum physical mean square gap at unit normalization $G/L=1$, subject to $H+Dv\ge|Pa+Sb|$ everywhere. The minimum exists and depends continuously on the design. Indeed $H\ge|D|$, the oscillatory part is uniformly bounded and the permitted strip has $|v|\le1/2$, so large $H$ can be discarded uniformly.

A free trial requires $KJ\ge Ld$. Conversely at unit carrier normalization the stable component has target work $X^2$ controlling its squared energy norm uniformly for small $d$. Absorb the relative affine part into the free field. Removing the stable component and adding a constant opening to repair contact changes the root mean square gap by at most $C X$, uniformly in the design, by the trace bound. Total target work is therefore at least
$$
 -Ld+X^2+K(\sqrt J-CX)_+^2\ge -Ld+\frac{KJ}{1+KC^2}.
$$
Zero carrier needs no estimate. Thus maximizing $J$ determines the leading cost, with a quadratic remainder wherever $J$ is bounded away from zero.

**Middle pair.** By homogeneity set $H=1$, possible since $H=0$ forces both endpoint amplitudes to vanish. Write $A=|a|$ and resolve $b$ along $a$ with scalar component $u\ge0$, reflecting the transverse coordinate if necessary. For $A=0$ choose the axis along $b$. The endpoint tests give $A\le1$, $D\ge A+u-1$ and $|a+b|+|a-b|\le2$. The last inequality describes the ellipse with foci $\pm a$, so $u\le1$ and $|b|^2-u^2\le(1-A^2)(1-u^2)$, also in the degenerate case $A=1$. Project the constraint at $-z_*$ along this axis. It gives
$$
 (S(z_*)+z_*)u\le 1+P(z_*)A+z_*(1-A),
 \qquad u\le\tau+1-A .
$$
Consequently $|b|^2\le\tau^2+4(1-A)$ and $A^2+\chi|b|^2\le1+\chi\tau^2$. The equal antipodal middle pair has normalized mean square at least one in these units, since its oscillations cancel in the mean.

For any unit $e$ take $a=e$, $b=\tau e$, $D=\tau$. This field is feasible. At $v=-z$ the upper amplitude inequality follows from $\tau\le T(z)$ and the lower one from $P(z)\le z\le S(z)$. At $v=z$ use $P(z)\le z$, $S(z)\le1$ and $\tau\le1$. Taking $e$ perpendicular to the pair makes both gaps one. Hence $J=\Delta_0^2/(1+\chi\tau^2)$ there.

**All competing layouts.** Keep this trial and write $B(v)=P(v)+\tau S(v)>0$ on the permitted strip. If both sites are in one closed half, reflect to make their heights nonpositive and take $e$ with both phase projections nonpositive. Both gaps are at most one and any off-center site gives strict inequality. For mixed heights reflect and reorder to write them as $-x,y$ with $0<y\le x\le1/2$. Put $c=\tau y/B(y)<1$. Choose $e\cdot n_2=-c$ and the sign of the perpendicular component so $e\cdot n_1\le-c(n_1\cdot n_2)\le c$. Since $B(-x)<B(y)$, the first gap is strictly below one and the second equals one. Thus no off-center design ties the middle pair.

At the center, two directions which are not opposite admit a common strictly negative projection. For opposite directions of weights $w,1-w$, the mean square is $1+2(2w-1)s+s^2$ with $s=\tau S(0)e\cdot n_1$. Small signed $s$ improve the test unless $w=1/2$. This also excludes a single site. Compactness and continuity of $J$ now give the sequence assertion. Appendix G addresses persistence at positive stress increments.

**One site.** With the notation of (E1), $S_c=S(0)$, the maximum of $J$ for a single site is
$$
 J_1=\frac{\Delta_0^2(1-S_c\tau)^2}{1+\chi\tau^2}. \tag{E3}
$$
Only the middle line attains it. To prove the lower bound there, scale $|a|=1$, set $t=|b|$ locally, and reflect to make $a\cdot b\ge0$. The endpoint conditions give $H\ge\max(1,t)$. We need a lower bound on $(H-S_ct)/\sqrt{1+\chi t^2}$. For $t\le\tau$ the bound from $H\ge1$ decreases to the required value. For $t\ge2$ the bound from $H\ge t$ increases from a strictly larger value, and its limit covers $a=0$.

For $\tau\le t\le2$ put $z=z_*$ and $c=a\cdot b/t$. Interpolation of the actual constraints at $1,-z$ gives
$$
 (1+z)H\ge z|a+b|+|S(z)b-P(z)a|.
$$
Projection along $b$ gives $|S(z)b-P(z)a|\ge S(z)t-P(z)c$. Furthermore $|a+b|\ge t+c+(1-c^2)/6$ by rationalizing the square root. Since $z-P(z)\le.005z$, the sum is at least $z(1+t)+S(z)t-P(z)$. Hence $H-S_ct\ge d_0+d_1t$ with
$$
 d_0=\frac{z-P(z)}{1+z},\qquad d_1=\frac{z+S(z)}{1+z}-S_c .
$$
The interval tests give $d_1>2\chi d_0>0$ and $2(1-S_c)/\sqrt{1+4\chi}>(1-S_c\tau)/\sqrt{1+\chi\tau^2}$. The normalized affine lower bound is therefore increasing up to $t=2$, and at $\tau$ it is exact by (E1). The trial above with $e$ opposite the site direction attains (E3). At a noncentral site the same trial and its transverse reflection give mean gap $1-\tau S(v)<1-\tau S_c$. At least one of the two nonnegative gaps is strictly smaller, proving strict loss.

## Appendix F. Fixed-count coefficients for the reference plates

In the notation of Appendix E define $p=P(1/2)$ and $V_N=\max J/\Delta_0^2$ over probability layouts on at most $N$ sites. The free test and stable correction give
$$
 K_N^\star=\frac{Ld}{\Delta_0^2 V_N}+O(d^2)\qquad(d\downarrow0,\ N\ \text{fixed}). \tag{F1}
$$
The following classification uses independently selectable stiffnesses. The complete proofs, including the finite inequalities for five sites, are in [Sections 17, 19, 21, 22 and 26 of the supplement](../../docs/FINITE_LOAD_PLACEMENT.md).

| Count | $V_N$ | Overlap 20 mm | Overlap 40 mm |
|---:|---|---:|---:|
| 1 | $(1-S_c\tau)^2/(1+\chi\tau^2)$ | 0.0000004070 | 0.0000062275 |
| 2 | $1/(1+\chi\tau^2)$ | 0.99995365 | 0.99986869 |
| 3 | $1$ | 1 | 1 |
| 4 | $R_4$ | 1.04161543 | 1.04146623 |
| 5 | $R_5$ | 1.06727954 | 1.06699370 |
| 6 or more | $1+p^2/2$ | 1.12479097 | 1.12416816 |

The one-site penalty is large because a free field can almost close at the spring while preserving the gap constraint. A second site half a period away prevents that cancellation. Three equally spaced middle sites attain the third value. Four sites use equal antipodal pairs on the outermost permitted lines with phase axes in quadrature. The two algebraic branches $R_4,R_5$ are given by (F33) and (F34) of the supplement.

At five sites the negative row in the reflected coordinates carries an equal antipodal pair on axis two with total mass $1-w$. The positive row carries three directions $(1,0),(-k,\pm\sqrt{1-k^2})$ with conditional weights $k/(1+k),1/[2(1+k)],1/[2(1+k)]$, where $k=c/w$ in (F34). This is one attaining triangle. The row fractions $w$ are approximately 0.41922 and 0.41945. The proof first excludes layouts outside a narrow range of the median height and phase bisector. In the remaining range it bounds a positive combination of trial squares at every admissible site using convex hulls in the phase and height variables. The finite certificate uses integer arithmetic for the trial comparisons. Equality requires balanced rows with the second moments in Section 26.3. Five identical springs cannot realize these row fractions.

For six or more sites, place half the stiffness on each outermost line and use a regular polygon of at least three phases on each. Their first and second moments vanish. They integrate every free squared gap exactly as the continuous rows do because a free gap has only the constant and fundamental harmonics. The phase average of the translated critical wave supplies the matching upper bound. Matching this first derivative of cost does not eliminate the excess at fixed positive stress.

## Appendix G. Persistence of the one-site and two-site layouts

**Theorem S3.** In each reference geometry there exists $d_c>0$ such that for every $0<d<d_c$ the unique optimal one-site location is on the middle line. For the same range the unique optimal two-site layout consists of two equal springs on that line separated by half a period. Uniqueness allows translation and permutation. The assertion concerns exact positions and fractions at positive load. It gives no numerical lower bound for $d_c$.

**A critical test at the proposed design.** In each case let $K_c$ be the minimum budget for the stated layout and $\lambda_c$ its probability. By Appendix E, $K_c=Ld/J_c+O(d^2)$ where $J_c$ is its free value. There is a field with zero target work at this budget. Indeed the minimum at $G=1$ is attained and continuous in positive budget. Bending bounds the field modulo affine modes. Contact bounds the relative affine opening below at the two endpoints after the bounded remainder is removed, and a purchased interior value bounds it above at the middle. Compactness in $C^0$ and $H^1$ gives attainment and lower semicontinuity. A fixed test gives upper semicontinuity. Minimality then gives equality at the target.

Split a zero field as $U_d+f_d$ where $U_d$ contains the free fundamental and affine parts. Fix the affine decomposition by a bounded linear projection on the zero harmonic. The stable part $f_d$ is orthogonal to the fundamental in $G$. The carrier is nonzero by the gap, so normalize $G[U_d]=L$. If $X^2=Q[f_d]$, the estimate of Appendix E implies
$$
 0\ge -Ld+X^2+K_c(J_c-2C\sqrt{J_c}X).
$$
Thus $X=O(d)$, $\|f_d\|_{H^2}=O(d)$ and the affine coefficients stay bounded by the same contact and site argument. Every limit of $U_d$ minimizes the free problem at the proposed design. Likewise any competing feasible layout of cost at most $K_c$ has $J\ge Ld/K_c$ and must approach the same design family by Appendix E.

It suffices to exclude a sequence of distinct competing layouts with $d\downarrow0$. Pass to a convergent subsequence of the smooth fields. For two sites at phases $0,\pi$, equality in the ellipse estimate forces $A=1$, $b$ parallel to $a$, $|b|=\tau$ in the scale $H=1$, and the endpoint constraints fix $D$. The phase projection vanishes at both sites. After reflection the limiting gap divided by $g_b=\Delta_0/\sqrt{1+\chi\tau^2}$ is
$$
 1+\tau v+[P(v)+\tau S(v)]\sin\theta,\qquad \theta=qx .
$$
For one site at zero the corresponding expression replaces $\sin\theta$ by $-\cos\theta$. Indeed equality in (E3) forces $t=\tau$, $c=1$ by the strict projection estimate for $c<1$, and the constant and tilt follow from endpoint equality. Both limits have a strictly positive gap on a fixed band around zero at all phases because $1-\tau S_c>0$.

**Transport of the stable part.** Write $T$ for a small longitudinal translation of the argument and $X_i$ for the nearby proposed sites, with reference sites $X_i^0$. Use the trial
$$
 U_d\circ T+ f_d\circ A,\qquad A(X_i)=X_i^0 .
$$
Here $A$ agrees with $T$ outside the open band. In local phase and transverse coordinates take $A=T+\sum_i\zeta_i(X_i^0-TX_i)$, using smooth disjoint cutoffs supported inside the band and equal to one around the reference sites. For sufficiently small parameter changes this is a diffeomorphism on both sheets, identical on the overlap. Outside the band contact is preserved by translation, inside by strict positivity and the small uniform norm of $f_d$. At zero parameters both maps are the identity.

Divide target work by $K_c g_b^2$. As a function of positions, fractions and translation, its difference from the reference value zero converges in $C^2$ on a small parameter neighborhood to the difference of the corresponding normalized free spring squares. To see this, the smooth part alone has translation-invariant $Q$. The cross term is $-2dG(U_d\circ T,f_d\circ A)$ by the free eigen-equation. Changing variables by $A$ in this integral and in $Q[f_d\circ A]$ puts all parameter derivatives on smooth bounded coefficients and on the smooth fundamental. The remaining factors contain derivatives of the fixed stable field of order at most two. Both contributions are $O(d^2)$ including two parameter derivatives, while $K_c$ is of order $d$. The stable values in the spring terms are frozen at the reference points. This argument uses no point slopes of a plate field.

**One site.** Take $T$ to be the identity. The limiting squared gap has derivative $2(1-\tau S_c)(\tau-P'(0))>0$ at zero by the interval tests. Reflection supplies the opposite derivative. Hence one trial gives negative work at every sufficiently close nonzero height, uniformly along the sequence.

**Two sites.** Use translation and interchange to write the two phases as $-\eta/2,\pi+\eta/2$ with $\eta\ge0$. Use heights $m+z,m-z$ in the $v$ coordinate and fractions $(1+\delta)/2,(1-\delta)/2$. Put $B_0=\tau S_c$ and $D_1=\tau+P'(0)/B_0$. For each $\rho=\pm1$ reflect the reference field transversely if necessary so the limit has $v$ replaced by $\rho v$. Take $T$ to add $s/B_0$ to phase, where
$$
 s=-\delta-\rho D_1 z.
$$
Average the resulting normalized work with the test for $(-z,-\delta)$ pulled back by $\theta\mapsto\pi-\theta$. This reflection exchanges the sites at the given $\eta$. The average $W_{d,\rho}$ is even under simultaneous reversal of $z,\delta$ and zero at the origin. Both tests must have nonnegative work for a feasible design at budget $K_c$.

The limiting derivatives in $m,\eta$ at the origin are $2\rho\tau,-B_0$. For $m=\eta=0$ the limiting quadratic term is
$$
 \tau^2z^2+s^2+2\rho D_1 zs+2\delta(s+\rho\tau z)
 =(\tau^2-D_1^2)z^2-\delta^2+2\rho(\tau-D_1)z\delta .
$$
Indeed the two gaps through second order are $1\pm(\rho\tau z+s)+\rho P'(0)zs/B_0$. The quadratic form is strictly negative definite for either sign, since $D_1>\tau$ and its determinant is $2\tau(D_1-\tau)>0$. Evenness cancels the linear terms in $z,\delta$ exactly at every $d$. Uniform $C^2$ convergence therefore gives $W_{d,\rho}(0,z,\delta,0)\le-c(z^2+\delta^2)$ for some $c>0$, with arguments ordered as $m,z,\delta,\eta$. In a sufficiently small common neighborhood choose $\rho$ opposite the sign of $m$. Integration of the first derivatives in $m$ and $\eta$ then gives
$$
 W_{d,\rho}\le-c(z^2+\delta^2)-\tau |m|-B_0\eta/2 .
$$
Every distinct nearby layout fails at budget $K_c$, hence also at any smaller budget. This contradicts the proposed sequence and proves the theorem.

## Appendix H. A geometric range for the count thresholds

**Theorem S4.** In the model of Section 2, a sufficient range, with independent variation subject to the displayed bounds, is

$$
 \frac14\le\nu<\frac12,\qquad
 0<\frac bL\le .16,\qquad
 0<\frac ob\le .30,\qquad
 \frac oL\le .042,\qquad
 .10\le\frac{\epsilon}{o}\le .48 . \tag{H1}
$$

For independently selectable positive strengths at onset, all optimal triples are centered. The first count at which a single transverse level is strictly suboptimal is four. The first count attaining the continuous slope is six. The conclusions about these two first counts also hold for identical springs. For the latter class only even counts from six on attain the slope. The four-site construction below proves strict improvement throughout (H1). The stronger identification of the global four-site optimum in Appendix F uses additional tests specific to those examples.

**Shape estimates.** Use the normalization of Appendix E, put $r=\rho$, $z=qo/\sqrt2$, $\delta=z^2/6$ and let $S_c=S(0)$. The isolation test in Appendix A holds since $2(1-\nu)(\pi/b)^2>\nu^2q^2$. Here $z<.19$. The two positive hyperbolic terms of the mode imply that $P$ and $S$ are convex combinations, separately, of $\sinh(\xi v)/\sinh\xi$ and $\cosh(\xi v)/\cosh\xi$ with $\xi=r_\pm o/2\le z$. The common shift $(b-o)/2$ is positive. Thus

$$
 1-\delta\le P(v)/v\le1,\qquad
 .98<S_c\le S\le1,\qquad |P''|,|S''|\le z^2 .
 \tag{H2}
$$

Use the continuous ratio at zero and $\sinh z/z\le(1-z^2/6)^{-1}$ by the series. Also $P/S$ is strictly increasing since the two sheet shapes in their ratio increase and decrease respectively on this overlap. The moment condition gives $\phi''(b/2)=\nu q^2\phi(b/2)$. Throughout $[0,b/2]$ the curvature lies between this value divided by $\cosh(qb/\sqrt2)$ and the value itself. Integrating twice from the symmetry plane and taking the difference at $b/2,b/2-o$ gives

$$
 .82\delta<\frac{\nu q^2o(b-o)}{4\cosh(qb/\sqrt2)}
 \le\sqrt\chi\le\frac{\nu q^2o(b-o)}{2(2-.064)}<.034<.04\le r .
 \tag{H3}
$$

Indeed $\cosh(qb/\sqrt2)<2$, $(b-o)/o\ge7/3$ and $o(b-o)\le b^2/4$. The upper curvature bound gives $\Delta_0/\phi(b/2)\le\nu q^2o(b-o)/2<.064$, so $\Sigma_0/\phi(b/2)>2-.064$. Thus (5) holds, including $S(r)^2>\chi(2+P(r)^2)$.

**Feasible tests.** In units of $\Delta_0$ use a unit vector $a$, a vector $b'$ with $t=|b'|\le .82$, and phase direction $n=(\cos qx,\sin qx)$. The sampled opening and denominator are

$$
 H+vD+P(v)a\cdot n+S(v)b'\cdot n,\qquad
 1+\chi t^2,\qquad H\pm D=|a\pm b'|.
$$

These endpoint choices are feasible everywhere. In fact $1\le H\le\sqrt{1+t^2}$, $|D|\le t$, and $(H+vD)^2-|va+b'|^2=(1-v^2)(1-D^2)$. Dividing by the sum gives a margin of at least $.07(1-v^2)$ since the sum is at most $2(\sqrt{1+t^2}+t)$. Linear interpolation in (H2) costs at most $(1+t)z^2(1-v^2)/2$. If $b'=u a$, the affine part is $1+uv$.

On a single level take $u=-v$ and average over opposite directions. The mean square is at most $(1-v^2)^2+v^2<1$ off center. At the center the value is at most one by $b'=0$. A regular triple achieves one since the true affine midpoint is at least $|a|$ even for general amplitudes, and $S_c^2/2>\chi$. More generally equality there requires and suffices that $\mathbb E n=0$ and $S_c^2\mathbb E(nn^T)\succeq\chi I$, by taking signed small parallel tests and then using the midpoint bound. Here $\mathbb E$ uses the purchased probability weights.

**Excluding mixed triples.** Repeat a site with split weight if necessary. In a single closed half order $0\le v_1\le v_2\le v_3$ after reflection. Set $u=-P(v_2)/S(v_2)$ and choose $a$ perpendicular to $n_1$ with $a\cdot n_3\le0$. All gaps are at most one and the denominator exceeds one if $v_2>0$. If $v_2=0<v_3$, use $a=-n_3$, $u=0$. It remains to exclude heights $-x<0\le y\le w$, $w>0$.

Suppose the minimum quotient is at least one. Put $c_i=a\cdot n_i$, $E_2=\mathbb E(Pc)^2$ (mean of the squares), $M=\mathbb E(Sn)$. Opposite tests at $b'=0$ give $2|\mathbb E(Pc)|\le E_2$. Average opposite $a$ with the same $b'$ of length $t=\sqrt{E_2}$ opposed to $M$. The affine slope changes sign. The averaged numerator is at most $1+2t^2-2t|M|+(\sqrt{E_2}+.8t)^2$. Consequently

$$
 2|\mathbb E(Pc)|\le E_2,\qquad |M|\le2.62\sqrt{E_2}.
 \tag{H4}
$$

For $E_2=0$ take $t\downarrow0$. At $y=0$, testing perpendicular to $n_1$ forces $c_3=0$ by the first inequality, then $M=0$ and all phases are collinear.

For $y>0$ set $T=P(y)/S(y)$ and use $u=-T$. Choose $a$ with

$$
 c_1=k=\frac{xT}{P(x)+S(x)T},\qquad
 c_3=k\cos\alpha-\sqrt{1-k^2}|\sin\alpha|,
$$

where $\alpha$ separates $n_1,n_3$. Here $k\le T/.99<.83$. The first gap is one and the second at most one. The third must exceed one, forcing $c_3>wT/(P(w)-S(w)T)\ge T$. Comparing with $k$ gives

$$
 .01>P(w)/w-P(x)/x>T(S(x)/x+S(w)/w).
$$

Hence $T<.01021w$, and $\sqrt{1-k^2}|\sin\alpha|<k-T$ gives $|\sin\alpha|<.019T$, $\cos\alpha>.999$. Reset $a\perp n_1$. Then $\sqrt{E_2}<.0082$ and $|M|<.022$. Denote the three weights by $w_i$. Projection onto $n_1$ and the reverse triangle inequality yield $.98(.999)(1-w_2)-w_2<.022$ and $.98w_2-(1-w_2)<.022$. Thus $.48<w_2<.52$, and projection also gives $n_1\cdot n_2<-.75$. Taking $a=n_1$, $b'=0$ bounds the gaps by $1,1-.75P(y),1+P(w)$, hence $w_2P(y)\le3w_3P(w)$.

Return to $a\perp n_1$. If $E_2>0$, the two nonzero terms $w_iP(v_i)c_i$ have opposite signs and absolute ratio between $3/7$ and $7/3$ by (H4) and $E_2\le .8\mathbb E|Pc|$. Therefore

$$
 \begin{aligned}
 E_2&\le w_2c_2^2 P(y)[P(y)+7P(w)]<.046w_2c_2^2,\\
 |M|&\ge [.98-(7/3)P(y)/P(w)]w_2|c_2|>.95w_2|c_2|.
 \end{aligned}
$$

This contradicts $.95^2(.48)>2.62^2(.046)$. Thus $E_2=0$ and $M=0$, again forcing collinearity.

Write $n_i=\sigma_i n$, $\sigma_i=\pm1$. Stationarity at the perpendicular test, rotating $a$ and varying $u$ separately, gives $\mathbb E(\sigma P)=\mathbb E v=0$. Since $\mathbb E(\sigma S)=0$, the singleton sign occurs at the middle height by strict increase of $P/S$ and weighted averaging. Orient $n$ so $\sigma_2=-1$. Then $(1-w_2)/w_2\le1/.98$. For $X=v-\sigma P$, $\mathbb E X=0$ and $|X|\le .8\delta$ except at the singleton. The mean identity bounds its second moment by

$$
 \mathbb E X^2\le (.8\delta)^2(1-w_2)/w_2<\chi .
$$

Choosing $a\cdot n=-u$, $b'=ua$ now gives gaps $1+uX-u^2\sigma S$ whose mean square is $1+u^2\mathbb E X^2+O(u^3)$, below the denominator for small positive $u$. This excludes all mixed triples. At most two centered sites cannot have both zero mean and full rank. Thus the best one- and two-site designs cannot reach one. For two sites (E2) and its unique centered attaining pair extend to (H1) with $\tau=\min_{0\le u\le1}T(u)$, taking any minimizing $z_*$ in the proof. Indeed $\tau\in(.99,1]$ by (H2), $S(u)\ge u$ since $S'(1)\le z^2<1$, and the ellipse argument uses $4\chi<1$. For the competing layouts $B(v)=P(v)+\tau S(v)$ is strictly increasing and positive on $[-.8,.8]$ by (H2) and $P'\ge1-\delta$. Hence the same projection gives $B(-x)<B(y)$, $\tau y/B(y)<1$ for $0<y\le x\le .8$. No uniqueness of the scalar minimizer is needed.

For one site (E3) also extends. Put $h_c=1-S_c$. The same curvature bound used in (H3), integrated on the two halves of the overlap about its midpoint, gives $h_c\ge\nu q^2o^2/[8\cosh(qb/\sqrt2)]\ge3\delta/16$. Also $1-\tau\le\delta$ and $z_*>0$ since $T(0)>1$. Repeat the interpolation proof of (E3) up to $t=10$, replacing $1/6$ by $1/22$ in the rationalization and $.005$ by $\delta<1/22$. Since $d_0\le z_*\delta/(1+z_*)$ and $d_1\ge z_*h_c/(1+z_*)$, one has $d_1>10\chi d_0$. For $t\ge10$ the bound from $H\ge t$ suffices since $10h_c/\sqrt{1+100\chi}>h_c+\delta$. The same reflected trials exclude all off-center positions.

**Four and six.** Put $p=P(r),s=S(r)$. Place two equal antipodal pairs on the extreme levels with perpendicular axes and equal row budgets. For arbitrary amplitudes the affine mean square is at least $|a|^2+r^2|b'|^2$ by the endpoint bound. The oscillatory contribution is $[(pa_1+sb'_1)^2+(-pa_2+sb'_2)^2]/2$. The least generalized eigenvalue $R$ of either block solves

$$
 (1+p^2/2-R)(r^2+s^2/2-\chi R)=p^2s^2/4. \tag{H5}
$$

The smaller root exceeds one by positive definiteness at one, since $r^2>\chi$. Equality uses $a$ along the first axis, $b'=-psa/[2(r^2+s^2/2-\chi R)]$. This is feasible since $R\le 1+p^2/2$ and $r^2>\chi R$ in (H1) by the upper bound $\sqrt\chi<.034$ from (H3). Thus $|b'|\le r/.98<.82$.

Finally the phase average of the base wave bounds the normalized value by $1+p^2/2$. Equality requires support on the extreme levels and constant phase work. This kills the first moment of the row difference and second moment of the sum. Stationarity under $b'=ua$ kills the mass difference, first moment of the sum and second moment of the difference, with respective factors $r+ps/2,s+rp,ps/2$. Conversely these conditions integrate every free squared opening exactly. Each row needs three sites since the weighted Gram matrix of $1,e^{iqx},e^{2iqx}$ must be the identity. Equality at three forces equal weights and cube-root phases by unitarity. This last argument only needs (5) and the spectral hypotheses, since infinitesimal parallel tests are feasible by strict interior slack and the positive inward slopes at the endpoints. It will be used in Appendix I.

**A comparison at positive load.** If two design classes have free works bounded respectively below by $J_a$ and above by $J_b<J_a$, the first is strictly cheaper when $LC^2d<J_a-J_b$ in the norm of Appendix E. Indeed its upper cost is $Ld/(J_a-LC^2d)$ and the other costs at least $Ld/J_b$. This compares the quadrature pairs in (H5) with every single level using the gap $\Delta_0^2(R-1)$. It also compares regular triples on the two rows with every five-site design in Appendix F using $\Delta_0^2(A-R_5)$, $A=1+p^2/2$. The trace estimate (F26) of the placement supplement gives $LC^2<1512$ in the reference units through $d=.022$ MPa. Conservative inclusive endpoints for the two comparisons, respectively, are $5.8\,10^{-7},8.0\,10^{-7}$ MPa at 20 mm and $1.6\,10^{-6},2.2\,10^{-6}$ MPa at 40 mm. These bounds certify strict ordering. Persistence of every maximizing coordinate requires a separate argument.

## Appendix I. The exact second-order problem at fixed count

**Theorem S5.** Assume Sections 2 and 3, including (5), and independently variable strengths. Set $j_0=\mathfrak b/2$, $k_0=L/j_0$. Let $\mathcal M_N$ consist of probability measures on at most $N$ sites satisfying the equality conditions at the end of Appendix H. Write $\lambda_*$ for the equal uniform row probability. For every fixed $N\ge6$,

$$
 K_N^\star-K_\infty^\star=B_Nd^2+o_N(d^2),\qquad 0<B_N<\infty .
 \tag{I1}
$$

For smaller counts the difference is $(L/J_N-k_0)d+O_N(d^2)$ when $J_N=\max_\lambda J(\lambda)>0$, using the free work of Appendix E. Its linear coefficient is strictly positive. A zero $J_N$ precludes any positive increment. Thus in particular both examples pass from linear to quadratic loss at six.

**An explicit coefficient formula.** Use the full stable space $F_s$ after removing the affine kernel and all four free carrier coordinates. Equip it with the energy $H_s=B-\sigma_0G$, without division by $L$. For a phase $\theta$ let $g_\theta^0=\Delta_0+F(y)\cos(qx-\theta)$. Its two zeros $P_\pm^\theta$ are the translates of those in Supplementary Note 1, indexed by $v=\pm1$. Define

$$
 \begin{aligned}
 D_\theta f&=Cf-\tfrac{1-v}2 Cf(P_-^\theta)-\tfrac{1+v}2 Cf(P_+^\theta),\\
 Z_{\lambda,\theta}f&=\int g_\theta^0 D_\theta f\,d\lambda,\qquad
 W_\lambda(\theta)=\|Z_{\lambda,\theta}\|_{H_s^{-1}}^2 .
 \end{aligned} \tag{I2}
$$

Let $\mathcal P_2^0$ be the real zero-mean trigonometric polynomials of degree at most two. Then

$$
 \boxed{
 B_N=\frac{k_0^2}{j_0}
 \left[\min_{\lambda\in\mathcal M_N,\ h\in\mathcal P_2^0}
  \max_\theta\{W_\lambda(\theta)-h(\theta)\}-W_*\right],
 \qquad W_*=\frac{J}{4L}.
 } \tag{I3}
$$

Here $J$ without a design argument denotes (17). In fact $Z_{\lambda_*,0}=z_{\rm ext}/(2L)$ by (C1), and $W_{\lambda_*}$ is constant. Formula (I3) is a finite design and phase extremum with explicit spectral kernels. It does not assert that the optimizing coordinates have elementary expressions.

One may compute (I2) by (C3) with the load $g_\theta^0\lambda$ minus its two affine resultant weights at the moving zeros. The weights are $\int g_\theta^0(1\pm v)/2\,d\lambda=\Delta_0/2$ by the moments. Use force moments, dividing the density inverse by $L$, and remove both sheets' fundamental poles. The zero harmonic is equilibrated. Equivalently sum $|Z_{\lambda,\theta}e_i|^2$ over any $H_s$-orthonormal stable basis. Beyond spatial harmonic $M$ satisfying (C5), each sheet's force variation is bounded by $2\Delta_0$, giving uniform error at most $16\Delta_0^2/(LcD_sq^3 M^2)$ by the same proof. A uniform kernel error perturbs the minimum of maxima by at most that error. For fixed $\lambda$ the inner minimum of maxima also equals the largest average of $W_\lambda$ on at most five phases with probability weights integrating the first two harmonics to zero. Indeed at a minimizing polynomial the convex hull of the four harmonic coordinates of its active phases contains zero, or strict separation yields a descent direction by compactness. In four dimensions any such convex combination reduces to five points by eliminating affine dependencies. Conversely any such average is a lower bound. Existence follows from compactness of $\mathcal M_N$, norm continuity of point evaluation on the stable dual, and boundedness of the polynomial coefficients on sublevels by the zero mean and the lower bound on $h$.

**Necessity.** Finitely many sites and weights form a compact parameter space with collisions allowed. Take a sequence $d\downarrow0$ and feasible designs $\lambda_d$ of budgets $K=k_0d+c_dd^2$ with bounded $c_d$. Such near-minimizers exist by Appendix E and a pair of polygons. Extract $\lambda_d\to\lambda$, $c_d\to c$. Free testing gives $\lambda\in\mathcal M_N$. Put $U_d(\theta)=\int(g_\theta^0)^2d\lambda_d$. Its mean is at most $j_0$ and $U_d\ge Ld/K=j_0-O(d)$. Consequently $h_d=(U_d-\langle U_d\rangle)/(k_0d)$ is bounded in $\mathcal P_2^0$ by its Fourier integrals. Pass to a limit $h$.

Test the carrier with added stable displacement $df$ and affine correction producing the gap $g_\theta^0+dD_\theta f$. A further constant $o(d)$ restores feasibility uniformly for bounded $f$ and all phases. Indeed possible negative minima approach the two base zeros, and $D_\theta f$ vanishes there with a common Hölder modulus. The target work is

$$
 -Ld+KU_d(\theta)+d^2\{H_s[f]+2k_0 Z_{\lambda,\theta}f\}+o(d^2).
$$

Minimize the braces by the negative Riesz representative times $k_0$. Dropping the nonpositive mean deficit now requires $cj_0\ge k_0^2\max_\theta(W_\lambda-h)$. This lower test allows the actual sites to move off the rows and the limiting sites to coalesce.

**Realizability of the correction.** Fix $\lambda\in\mathcal M_N$. Within just one row vary positive masses at fixed row total and vary phases. The differential of the first two complex moments has real rank four. Otherwise a nonzero real combination of the four harmonics would take one constant value and have zero derivative at every positive site of the row. Subtracting that constant gives at least three double zeros, impossible for a nonzero trigonometric polynomial of degree two by multiplying by $e^{2iqx}$. The coefficients of both harmonics in $(g_\theta^0)^2$ are nonzero on this row. Thus an $O(d)$ perturbation of weights and phases realizes

$$
 U_d=j_0+k_0d h+O(d^2)
$$

for any prescribed $h$, with the same count. A linear path in local coordinates suffices. On any free field of bounded amplitudes and affine opening the change of work is $O(d)$, and after division by $d$ the first variation converges continuously in these coordinates.

**Sufficiency on the entire cone.** Use this path and $K=k_0d+cd^2$ with $cj_0>k_0^2\max(W_\lambda-h)$. If negative tests existed along a sequence, normalize the free carrier to $G=L$. A zero carrier is stable. Write $f_d$ for the stable part. The free gap repair in Appendix E and $J(\lambda_d)\ge j_0-O(d)$ imply $\|f_d\|=O(d)$ by solving the quadratic bound for negative work. For the latter estimate, affine openings of free minimizing fields stay bounded since the strip is strictly interior, and the unperturbed work is at least $j_0$. The actual affine coefficients are bounded as well, since the purchased mean square is bounded, the carrier is bounded and the physical endpoint inequalities bound the negative parts of the affine endpoint values. Passing to a subsequence, the limiting free gap must minimize for $\lambda$. By exact integration of free squares and Section 3 it is $g_\theta^0$ for some $\theta$.

For clarity, write the current carrier amplitude as the complex function $A(y)$, with gap oscillation $\Re(e^{iqx}A(y))$. Let $l$ interpolate $|A(0)|,|A(o)|$. The gap $g^b=l+\Re(e^{iqx}A(y))$ is feasible near the limiting orbit by strict interior slack and strict inward slopes of $l-|A|$ near both endpoints. At each endpoint choose the phase position $P_\pm^d$ minimizing the current oscillation. These converge to $P_\pm^\theta$. The actual affine opening at each end is at least $l-Cf_d(P_\pm^d)$ there. Interpolation gives a lower gap on both rows by adding to $g^b$ the expression $D_\theta f_d$ with the current points substituted. This lower gap is positive there for small $d$ by strict row slack. Hence squaring preserves the bound. The unperturbed work on $g^b$ is at least $j_0$, and the path variation on it is $k_0dh(\theta)+o(d)$. The stable cross term uses $Z_{\lambda,\theta}$ with $o(d)$ error by uniform continuity of stable unit traces. The resulting work divided by $d^2$ is bounded below by

$$
 cj_0+k_0^2 h(\theta)+H_s[f_d/d]+2k_0 Z_{\lambda,\theta}(f_d/d)+o(1)
 \ \ge\ cj_0-k_0^2(W_\lambda(\theta)-h(\theta))+o(1).
$$

This contradicts negativity. Letting $c$ decrease to the bound and subtracting (17) proves the formula.

**Strictness and six sites.** Translation averaging and polarization give

$$
 \langle W_\lambda\rangle-W_*=
 \left\langle\|Z_{\lambda,\theta}-Z_{\lambda_*,\theta}\|_{H_s^{-1}}^2\right\rangle .
 \tag{I4}
$$

Indeed translating back to phase zero averages the design to $\lambda_*$ and acts isometrically on $F_s$. Equality would annihilate every stable test. The mean in the original phase coordinates of the difference functional is $\Delta_0\int Cf\,d(\lambda-\lambda_*)$, as the endpoint terms cancel. High spatial harmonics $|m|\ge2$ admit arbitrary independent smooth row values, so all those moments of the row differences vanish. The other moments already agree. Fourier uniqueness contradicts atomicity. Compactness now gives strict positivity for fixed $N$.

At six sites the rows are equilateral triples. Translation by one third of a period preserves the design, so averaging any competing $h$ over the three translations removes it without increasing the maximum. Up to reflection and translation only a relative angle $\alpha\in[0,\pi/3]$ remains. Thus the exact six-site coefficient is

$$
 B_6=\frac{k_0^2}{j_0}
 \left[\min_{0\le\alpha\le\pi/3}
 \max_{0\le\theta\le2\pi/3}W_{\lambda(\alpha)}(\theta)-W_*\right].
 \tag{I5}
$$

Here $\lambda(\alpha)$ gives mass $1/6$ to phases $2\pi i/3$ on one row and $2\pi i/3+\alpha$ on the other, $i=0,1,2$. Unperturbed equal springs already realize this coefficient at the minimizing offset. Appendix L resolves this angle in both examples.

## Appendix J. Uniform count law down to onset

**Theorem S6.** Fix the geometry and hypotheses of Theorem 1. There are $d_1>0$, a count $N_0$ and a finite constant $C$ independent of $d,N$ such that

$$
 \left|\frac{N^3(K_N^\star-K_\infty^\star)}
 {32\zeta(3)\gamma b_*^2}-1\right|\le\frac C N
 \qquad (0<d\le d_1,\ N\ge N_0).
 \tag{J1}
$$

Here $b_*=K_\infty^\star/2$ and $\gamma$ is (9). The constants may depend on clearance. In particular

$$
 \lim_{\substack{d\downarrow0\\N\to\infty}}
 \frac{N^3(K_N^\star-K_\infty^\star)}{d^2}
 =\lim_{N\to\infty}N^3B_N
 =\frac{\zeta(3)L^2 k_0^2}{4\pi^3D_r}.
 \tag{J2}
$$

The joint limit concerns the leading coefficient. The cubic correction in (18) follows along joint paths with $N^{-1}=o(d)$ in fixed stress units. No condition on the path is needed in (J2).

**Upper estimate.** Write $b'=b_*$ locally, so $b'\asymp d$. A difficulty at onset is the loss of stiffness on the two relative affine modes. In Section 7 give the complement $w=f+l$, stable plus relative affine, the norm

$$
 \|w\|_{b'}^2=\|f\|_{H_s}^2+b'(|l(y_1)|^2+|l(y_2)|^2).
$$

The continuous form $H$ is uniformly equivalent to this norm. Indeed the stable target energy controls $f$ and the row work controls the two affine values after subtracting its stable traces. Constants below are uniform after reducing $d_1$.

Normalize the carrier by $G=L$. At fixed carrier, comparison with a bounded feasible affine opening gives bounded row traces in mean square and $f=O(\sqrt{b'})$ for the continuous constrained minimizer. The affine coefficients are bounded. Removing $f$ and repairing by a constant of order $\|f\|$ improves the estimate to $f=O(b')$ by minimality. At zero order the affine minimizer is unique. It interpolates the endpoint amplitudes when feasible, and in general minimizes a strictly convex two-row work over the closed feasible affine set. This minimum and its minimizer are continuous in the carrier by compactness and the constant repair argument. More explicitly, along any sequence tending to a carrier at $d=0$, the stable part vanishes and comparison with each feasible free opening gives the unique limiting affine minimizer. By Section 3 the limiting minimum row work minus $j_0$ vanishes only on the base orbit. Hence on a fixed closed neighborhood $U$ of that orbit there is a common open gap on fixed bands around the two rows, with $\sum_r\psi_r$ bounded below. Outside $U$ the margin $\Phi$ is at least $c b'$ for some $c>0$, by the same compactness argument and $Ld/(2b')\to j_0$.

For carriers in $U$, the constant-opening test gives pressure mass $O(b')$. The scaled estimate of Lemma 2 therefore gives

$$
 |\widehat g_{a,r}(m)|\le C b'e^{-\beta|m|}\qquad (|m|\ge2).
 \tag{J3}
$$

The finitely many noncarrier harmonics omitted from the large-frequency proof obey the estimate by the stable bound. The low carrier coefficients are bounded. For $n_r\asymp N$, quadrature of the square thus costs $O(b'^2 e^{-cN})$ in work, since the low polynomial square is integrated exactly for $n_r\ge3$. In the residual of Lemma 3 the affine test sees only the mean alias, of size $O(b'^2 e^{-cN})$ before scaling. Its scaled norm is $O(b'^{3/2}e^{-cN})$. The other low blocks are uniformly bounded on the stable space. The zero block couples stable and affine components, but all its scaled residuals are exponentially small with norm $O(b'^{3/2}e^{-cN})$.

For precision, the compliance expansion of Section 7 is uniform for stress in this compact interval by the same scaled coercivity and cutoff proof. The paired aliases of $|j|<n_r/2$ have scalar error bounded by $C(1+j^2)n_r^{-5}$ after summing over the nonzero multiples. The matrix error is bounded by the sum of squared row components times $C|m|^{-5}$. Equation (J3) bounds the discarded tail including any alias into the zero block. Thus (13) has absolute error $O(b'^2N^{-5})$. In the scaled complement norm the grid form error is $O(N^{-3/2})$ by the product estimate of Section 7 applied to the traces multiplied by $\sqrt{b'}$. The affine-affine error vanishes for the uncorrected grid. The inverse changes by $O(N^{-3/2})$ in these norms.

Purchase on each row

$$
 b_{r,N}=b'+2\zeta(3)\gamma b'^2 n_r^{-3}
               +\gamma b'^2 N^{-4}. \tag{J4}
$$

This adds $O(b'N^{-3})$ to the scaled operator and $O(b'^{3/2}N^{-3})$ to the scaled residual. The original residual has norm $O(b'N^{-3/2})$ on $U$. The inverse and residual changes therefore affect its squared norm by $O(b'^2 N^{-9/2})$. The margin in (J4) dominates this and the quadrature error for large $N$. Outside $U$, even the general trace estimate bounds the work perturbation by $O(b'N^{-3/2})$ and the squared residual by $O(b'N^{-3})$, since the minimizing row traces are bounded in $H^{3/2}$ by the stable and affine estimates. The margin $c b'$ suffices. Section 7.3 proves feasibility. Rounding the equal split changes the sum of inverse cubes by $O(N^{-5})$. This gives the upper half of (J1).

**Lower estimate.** By the upper bound restrict to feasible budgets with $\delta=K-2b'\le C b'^2 N^{-3}$. The bands, exposure slope, perturbation radius and positive lower bound on $\psi_*$ in Section 5 can all be chosen uniformly. So can (10). Indeed $D_\tau$ has bounded Lipschitz constant and vanishing mean uniformly, by the uniform first derivative bounds. The small-step test in Section 6.1 then puts the minimizing perturbation inside the common radius. In moving the forces to the rows use exponent $5/6$ in Section 6.2 and retain the mass factor. The root mean square movement in the dual norm is at most

$$
 C(K^{1/6}\delta^{5/6}+\delta)\le C N^{-1}\sqrt{\delta}.
$$

Here $\sum k_i\ell_i=O(\delta)$ and the second term follows by weighted Cauchy-Schwarz in (10). Thus the moved mean square error is at most $\psi_*\delta(1+C/N)$.

There exists $A\ge1$ such that uniformly for every integer $m$,

$$
 R_m^V\succeq\frac{\gamma I}{(|m|+A)^3}.
$$

For large $m$ use the uniform $O(|m|^{-5})$ remainder of the clamped band symbol. For the finitely many remaining indices use continuity and positive definiteness. At phase harmonic $j$ of row $r$ let $P=P_{rj}(j)$, $G_j=b'\widehat g_r(j)$ and $a=A+|j|$. The diagonal and the shifted moments together contribute at least

$$
 \frac{\gamma}{a^3}|P-G_j|^2+
  2\gamma |P|^2\sum_{k\ge1}(kN_r+a)^{-3}.
$$

For the second term integrate (11) with weight $u^2e^{-au}/2$ on $(0,\infty)$ for both signs. With no sites take $P=0$ and retain only the diagonal. Since $kN_r+a\le k(N_r+a)$, minimizing the resulting quadratic over complex $P$ gives a lower bound

$$
 \frac{2\gamma\zeta(3)|G_j|^2}{(N_r+a)^3+2\zeta(3)a^3}
 \ \ge\ \frac{2\gamma\zeta(3)|G_j|^2}{(N_r+D a)^3},
 \qquad D=1+(2\zeta(3))^{1/3}.
$$

This last bound holds for $N_r=0$ too. Sum in $j$ and use Jensen with probabilities $|\widehat g_r(j)|^2/\psi_*$. Their mean $|j|$ is uniformly bounded by $M_1$ by Section 5 or (J3). A second application of convexity across rows gives

$$
 \delta(1+C/N)\ge
 2\gamma\zeta(3)b'^2\sum_r [N_r+D(A+M_1)]^{-3}
 \ge \frac{32\gamma\zeta(3)b'^2}{[N+2D(A+M_1)]^3}.
 \tag{J5}
$$

This proves (J1). Substitute (6) to obtain the joint limit. Alternatively first take $d\downarrow0$ at each fixed $N\ge N_0$ using (I1), then send $N$ to infinity. Both give (J2). Together with strictness at the finitely many smaller counts this yields constants $0<c_1<c_2$ and a common small interval on which

$$
 c_1d^2/N^3\le K_N^\star-K_\infty^\star\le c_2d^2/N^3
 \qquad(N\ge6).
$$

The constants and the onset of the asymptotic count range in (J1) are existence bounds. A specified coarse grid still requires a separate test such as (B1).

## Appendix K. The cost of requiring identical springs

Here $K_N^{=}$ requires **exactly** $N$ equal positive strengths. Counts include multiplicities. With at most $N$ one could omit a site. Put $r=\rho$, $p=P(r)$, $s=S(r)$ and

$$
 A=1+p^2/2,\qquad B_0=r^2+s^2/2,\qquad
 C_0=r+ps/2,\qquad E_0=B_0-\chi A>0.
$$

**Theorem S7.** Under Sections 2 and 3 including (5), along arbitrary joint paths $d\downarrow0$, $N\to\infty$,

$$
 \boxed{
 K_N^{=}-K_\infty^\star\ \sim\
 \begin{cases}
  32\zeta(3)\gamma b_*^2/N^3,& N\ \text{even},\\
  K_\infty^\star C_0^2/(A E_0 N^2),& N\ \text{odd}.
 \end{cases}} \tag{K1}
$$

The even result follows from (J1) and the equal allocation in (J4). The odd result includes arbitrary placements, even away from the rows. Two regular grids with counts differing by one attain its leading coefficient. This inverse square arises from integer allocation on two lines. It needs no continuously distributed area of springs.

**Exact odd counts at onset.** For every sufficiently large odd $N$ the exact normalized maximum free work for equal strengths is the smaller root

$$
 (A-R)(B_0-\chi R)=C_0^2/N^2.
 \tag{K2}
$$

In (H1) this holds for every odd $N\ge11$. In both reference geometries it holds for **every odd $N\ge7$**. To see why transverse motion cannot improve the two rows, set

$$
 c(v)=v+P(v)S(v)/2,\quad m=\min_{[0,r]}P',\quad
 M=\max_{[0,r]}c',\quad E=B_0-\chi R.
$$

The smaller root lies in $(0,A)$ by $C_0^2\le A B_0$ and $E_0>0$. It suffices that the parallel tests of Appendix H are feasible for $0\le t\le C_0/(NE)$ with $u=-t$ and that

$$
 N\ge7,\qquad NE_0>2M^2/m^2 . \tag{K3}
$$

For fixed geometry satisfying (5), $m>0$ by the positive hyperbolic sums and $M$ is finite. The tests are feasible in an interval about zero. Within (H1) we have $m>.99$, $M<1.53$ by $P'(1)\le1+z^2/2$ and $S'(1)\le z^2$. Use $E_0\ge r^2+.98^2/2-.04^2(1+.8^2/2)$, retaining $r^2=1/4$ in the examples. These estimates give (K3) and $C_0/(NE)<.26$ in the stated ranges.

Assign each site to its closer row, breaking ties arbitrarily. Reflect so that the positive row has a majority. Put $h_i=r-|v_i|$, $h=\sum_i h_i$. Averaging the parallel tests over directions gives numerator $(1-tv_i)^2+(P(v_i)-t S(v_i))^2/2$ at site $i$. The sum of the linear coefficients is $-2\sum_i c(v_i)$ with $\sum_i c(v_i)\ge C_0-Mh$. Define $x=\min(h,C_0/M)$, so $0\le x\le r$. The total loss in the constant terms satisfies

$$
 D_0=\tfrac12\sum_i(p^2-P(v_i)^2)
 \ \ge\ \tfrac12m^2\sum_i(2rh_i-h_i^2)
 \ \ge\ \tfrac12m^2(2rx-x^2).
$$

For the last step reduce the $h_i$ to nonnegative numbers summing to $x$ and use the square of their sum. Choose $t=(C_0-Mx)/(NE)$, which vanishes if $h\ge C_0/M$. Since $v_i^2+S(v_i)^2/2\le B_0$, the summed mean work minus $NR(1+\chi t^2)$ is at most

$$
 \frac{C_0^2-(C_0-Mx)^2}{NE}-D_0
 \le\left(\frac{M^2}{NE}-\frac{m^2}{2}\right)(2rx-x^2)\le0.
$$

Here $C_0\le Mr$. Any inward motion gives strict inequality, as does a count difference greater than one at the extreme levels. These bounds apply for arbitrary phases.

Conversely take regular polygons of $(N\pm1)/2$ sites on the respective rows. For the least endpoint interpolant $H+Dv$, $HD=a\cdot b'$ and $D^2\le |b'|^2$ in the notation of Appendix H with general vectors. The affine square averaged with the actual row fractions is at least $|a|^2+r^2|b'|^2+2a\cdot b'/N$. Increasing the endpoint openings only increases this affine work. The first two moments of each row integrate the oscillations exactly, yielding the two equal blocks with diagonal $A,B_0$ and cross entry $C_0/N$. This proves attainability. In the stated ranges of (H1), equality also requires both row moments of orders one and two to vanish separately. Indeed at $t=C_0/(NE)$ every direction must give the minimum, and the derivative of work minus target times denominator with respect to $t$ must vanish identically. The first harmonic coefficients on the two rows are proportional to $(1\mp rt)(\pm p-st)$, and the second to $(\pm p-st)^2$. Each pair and its derivatives form an invertible two-by-two matrix, since $p>st$ and $p>rs t^2$ by $t\le1.5r/(NE_0)$ and (K3) with the preceding numerical bounds. Thus all four moments vanish. The same block calculation proves sufficiency. In particular $A-R=C_0^2/(E_0N^2)+O(N^{-4})$. The fixed-count expansion alone would not justify (K1).

**A design consequence at seven sites.** In each reference geometry the rows must contain a regular triangle and a square, with arbitrary relative shift at this order. For four unit complex phases the first two power sums give zero first and second elementary symmetric functions. The third is the product times the conjugate first, also zero. Thus the four phases are the roots of $z^4+\text{constant}=0$. With independently adjustable strengths these same positions match the continuous slope by giving the triangle and square half the budget each. The stiffness per triangle site then exceeds that per square site by a factor of $4/3$. Relative to the best seven identical sites this saves a fraction $1-R/A$ in the limiting total stiffness, between $.0135$ and $.0137$ in both examples. Using six identical springs instead also matches the continuous slope. By the finite comparison in Appendix H with gap $\Delta_0^2(A-R)$, the six-site design and the independently weighted seven-site construction each cost strictly less than every seven-identical design through $d=2.1\,10^{-7}$ and $6.0\,10^{-7}$ MPa respectively for the 20 and 40 mm overlaps.

**Odd lower bound in the full field.** Write $\eta=1/N$, $K_*=K_\infty^\star$. It suffices by the construction below to treat feasible costs $K=K_*[1+O(\eta^2)]$. Normalize the continuous critical field $u_*$ by the free projection of Supplementary Note 1. Then $u_*-u_0=O(d)$ in the energy space including the affine coordinates, by the stable estimate and constant repair. Take an odd free field $h_0$ with gap $\Delta_0(v+S(v)\cos qx)$ and $G[h_0]=L\chi$. Define

$$
 h_d=h_0+v(u_*-u_0)
$$

by multiplying both sheet differences by the affine coordinate extended across the sheets, choosing fixed gauges. This field is odd under Section 3.3. Its gap is $v g_*+\Delta_0(S-vP)\cos qx$. The last coefficient vanishes at both ends and is bounded by a constant times distance to the nearer end. Uniform $C^1$ convergence and the strict inward derivatives at the base zeros imply $g_*\ge c\,\operatorname{dist}(y,\{0,o\})$ on the overlap. Indeed integrate from the nonnegative boundary values near those zeros and use compact slack elsewhere. Thus $u_*+u h_d$ is feasible for both signs of all sufficiently small $u$, uniformly in $d$.

Average its translates. By (8) at $u=0$ the equal-weight mean distance to the assigned rows is $O(\eta^2)$. The phase-averaged cross trace is uniformly Lipschitz, with opposite row values tending to $\pm\Delta_0^2 C_0$. Orient as above, so its discrete mean is at least $\eta(\Delta_0^2 C_0+o(1))-O(\eta^2)$. The averaged unpurchased cross form vanishes by parity. The unpurchased quadratic term $Q[h_d]$ equals $-Ld\chi+O(d^2)$ by free orthogonality, while the mean squared trace tends to $\Delta_0^2 B_0$. At $u=0$ the work is at most $(K-K_*)\psi_*$. With $u=-\eta C_0/E_0$, divide the nonnegative averaged work by $K_*\Delta_0^2\eta^2$. Since $\psi_*/\Delta_0^2\to A$, this requires

$$
 \liminf\frac{K-K_*}{K_*\eta^2}\ge\frac{C_0^2}{A E_0}.
$$

**Odd upper bound.** Use the two polygons above with total cost $K_*(1+c\eta^2)$, $c>C_0^2/(A E_0)$. Let $M_\pm$ be the bilinear continuous row means of gap products, $M=(M_++M_-)/2$, $D=(M_+-M_-)/2$. Relative to $Q_*=Q+K_*M$ the purchased form changes by

$$
 K_*[\eta D+c\eta^2 M+c\eta^3 D+\mathcal R_N],
 \qquad \|\mathcal R_N\|=O(\eta^{3/2}).
$$

The norm uses the ordinary energy space with affine coordinates. Section 7.2 gives the operator estimate and (J3) gives $\mathcal R_N[u_*]=o(\eta^2)$ uniformly. Under the involution $M$ is invariant and $D$ changes sign.

If there were negative tests along a joint sequence, the even free carrier must be nonzero. Otherwise the even complement and entire odd sector are coercive with lower bound $c' d$ times the ordinary squared norm, absorbing the perturbation. For the odd sector this follows by separating the odd free wave and affine tilt, whose leading diagonal coefficients are positive by (5) and $r>0$, and absorbing stable cross terms by the free gap. The stable part keeps a fixed positive coefficient. Translate the field to align the even carrier and scale it to that of $u_*$. This merely changes grid origins in the uniform estimates. Write the test as $u_*+w+z$, with $w$ even and carrier-free, $z$ odd. Let $R_*(v)=Q_*(u_*,v)$. Its nonnegative pressure representation in Section 5 and feasibility of both $u_*+w\pm z$ imply

$$
 R_*(w)\ge \int |Cz|\,d\omega_*\ge0 .
$$

The unperturbed work is exactly $2R_*(w)+Q_*[w]+Q_*[z]$. With $X=\|w\|+\|z\|$, the perturbation is bounded in magnitude by $C d(\eta^2+\eta X+\eta X^2)$ since $D[u_*]=0$. Absorption yields $X=O(\eta)$, stable components $O(\sqrt d\,\eta)$, and $R_*(w)=O(d\eta^2)$.

Pass to a subsequence. The gap of $z/\eta$ converges uniformly to $\Delta_0(l v+S(v)(a_1\cos qx+a_2\sin qx))$. The measure $\omega_*/d$ concentrates at the two base zeros with positive limiting masses by symmetry and the constant-opening test, since $K_*/d\to k_0$. Hence the preceding absolute-value estimate forces $l=a_1$. This step retains the coupling of the tilt to the carrier even though the contact pressure is small.

Divide by $K_*\Delta_0^2\eta^2$. Discard the nonnegative even work and stable target work. The odd quadratic contributes in the limit at least $r^2l^2+(s^2/2-\chi A)|a|^2$. The skew term contributes $2rl+psa_1$, since $D(u_*,w)=0$. The extra purchase contributes $cA$ and the quadrature remainder vanishes by the estimates above. The lower limit is at least

$$
 cA+E_0 a_1^2+2C_0a_1+(s^2/2-\chi A)a_2^2
 \ \ge\ cA-C_0^2/E_0>0 .
$$

This contradicts negativity and proves (K1). For any fixed sufficiently small positive $d$ the same estimates give two-sided order $K_*/N^2$ along odd counts. In the lower test the row cross value stays bounded away from zero, so a sufficiently small fixed multiple of $-\eta$ suffices. For the upper bound, coercivity absorbs the skew cross term at a cost bounded by a constant times $d\eta^2$, covered by choosing $c$ large. The explicit odd coefficient in (K1) uses $d\downarrow0$.

**When sites may be omitted.** If one can choose any count up to $N$ with identical strengths within the chosen design, the free-strength optimum at $N$ is a lower bound. The largest even count at most $N$ gives a matching upper bound at leading order by (J1) and (J4). Thus the leading law is again the even one. For large odd $N$ the ratio of the exact-count excess to that at $N-1$ diverges along every joint path, although the ratio of the total costs tends to one.

## Appendix L. Resolving the six-site angle

**Theorem S8.** In both reference geometries (I5) is minimized only by aligned row triangles, modulo symmetry. Their worst carrier phases relative to a common vertex are $\theta=\pi/6+j\pi/3$, $j=0,\ldots,5$. The coefficient is given by (L4) below with no remaining optimization. The same assertions hold at any geometry of Theorem S5 satisfying (L3).

Let $R_m(y,z)$ denote the real symmetric relative compliance at stress $\sigma_0$ for a longitudinal force moment of order $m\ge2$. Add the two sheet inverses (C3) and divide by $L$. Write $e=\epsilon$, $f=o-e$, $p=\Delta_\epsilon/\Delta_0$ and $c_0=1$, $c_{\pm1}=-p/2$. Define, summing over $j=-1,0,1$ with $m=3n+j$,

$$
 \begin{aligned}
 U_n&=\sum_j c_j^2 R_m(e,e),\\
 V_n&=\sum_j (-1)^j c_j^2 R_m(e,f),\\
 D_n&=\sum_j c_j [R_m(e,0)+(-1)^m R_m(e,o)] .
 \end{aligned}\tag{L1}
$$

For row origins $0,\alpha$ put $x=3(\theta-\alpha/2)$ and $y=3\alpha/2$. By (I2),

$$
 \begin{aligned}
 \frac{W_{\lambda(\alpha)}(\theta)-W_*}{\Delta_0^2}
 &=\sum_{n\ge1}\{U_n+V_n\cos(2ny)-2D_n T_n(x,y)\},\\
 T_n(x,y)&=
 \begin{cases}
 \cos(nx)\cos(ny),&n\ \text{even},\\
 -\sin(nx)\sin(ny),&n\ \text{odd}.
 \end{cases}
 \end{aligned}\tag{L2}
$$

Indeed the two triangles integrate the moments at $m=0,1$ exactly. At every positive index $m\ge2$ their additional force in units of $\Delta_0$ is
$c_j e^{-ij\theta}(\delta_e+(-1)^j e^{-3in\alpha}\delta_f)/2$.
The common contact correction is $-e^{-im\theta}(\delta_0+(-1)^m\delta_o)/2$. Square the sum, subtract the contact square and include the negative frequency. Reflection about $o/2$ interchanges the row kernels. This gives (L2), including the alternating sign of the far contact. All nonlocal kernels have exponential tails by Section 7.1, while $U_n=O(n^{-3})$.

A sufficient pair of strict tests is

$$
 \begin{aligned}
 P_*&=-D_1-\sum_{n\ge1} n|V_n|-\sum_{n\ge2} n|D_n|>0,\\
 Q_*^{\rm ang}&=D_2-\sum_{k\ge2} k^2|D_{2k}|>0 .
 \end{aligned}\tag{L3}
$$

At $y=0$ the decrease from $x=-\pi/2$ to any $x$ is at least $2Q_*^{\rm ang}(1-\cos(2x+\pi))$ by $1-\cos(ku)\le k^2(1-\cos u)$. Now keep $x=-\pi/2$ as $y$ ranges over $[0,\pi/2]$. The $n=1$ contact term increases by $-2D_1\sin y$. For every $n$, $\sin^2(ny)\le n\sin y$, and for even $n$, $1-\cos(ny)\le n\sin y$. For odd $n$ use $|\sin(ny)|\le n\sin y$. The increase of the full expression is therefore at least $2P_*\sin y$. Thus the minimum of the maximum is strict at alignment. In particular the one-sided derivatives of the two reflected active tests in the relative angle have opposite nonzero signs. The phase derivative vanishes at either active phase, so this holds also if the physical phase is held fixed. Substitution yields

$$
 \boxed{B_6=\frac{k_0^2\Delta_0^2}{j_0}
 \left[\sum_{n\ge1}(U_n+V_n)-2\sum_{k\ge1}(-1)^k D_{2k}\right].}
 \tag{L4}
$$

**Enclosures.** In order of increasing overlap the directed lower bounds on $10^9(P_*,Q_*^{\rm ang})$ are $(3503544,172315)$ and $(4099390,251981)$. With length in mm, force in N and stress in MPa, the respective $B_6$ enclosures are $(14885877.152,14885877.387)$ and $(1526732.252,1526732.282)$ in $\mathrm{N}/(\mathrm{mm}\,\mathrm{MPa}^2)$. They concern the excess, with the continuous second-order term already subtracted. Equation (L4) gives the coefficient as an absolutely convergent spectral series.

**Reproducing the bounds.** The script six_offset.py evaluates 500 groups in (L1) by directed integer intervals. For clarity the following gives the inversion and the omitted-tail proof. Use physical distances in a sheet of width $b$. Put $k=mq$, $h=\eta/m$, $a=\sqrt{1-h}$, $c=\sqrt{1+h}$. In units $1/(4hD_s Lk^3)$ the whole-line response to a source at $z$ is
$e^{-ak|x-z|}/a-e^{-ck|x-z|}/c$, with $x$ here a transverse coordinate. This follows by factoring the fourth-order operator. Add homogeneous decays from both ends. For $\xi=a,c$ set $M_\xi=\xi^2-\nu$, $S_\xi=\xi(\xi^2-2+\nu)$, $E_\xi(t)=e^{-\xi kt}$. In the sum and difference of the two end systems, $\sigma=\pm1$, put
$l=(E_a(z)+\sigma E_a(b-z))/a$, $w=-(E_c(z)+\sigma E_c(b-z))/c$. The coefficient pair solves

$$
 \begin{pmatrix}
 M_a(1+\sigma E_a(b))&M_c(1+\sigma E_c(b))\\
 S_a(1-\sigma E_a(b))&S_c(1-\sigma E_c(b))
 \end{pmatrix}
 \binom{u_a}{u_c}=
 \binom{-M_a l-M_c w}{S_a l+S_c w}.
$$

These are the moment and shear conditions (3), with opposite signs of the shear for incident and reflected waves. Add $\sum_{\sigma,\xi}u_\xi [E_\xi(x)+\sigma E_\xi(b-x)]/2$ to the whole-line response. Use endpoint limits and add the sheet with coordinates $o-x,o-z$. For $m\ge1502$, $.9/m<h<1/m$, $.99<a<c<1.01$. The determinant without end exponentials is $aM_c^2-cM_a^2=h[2(1-\nu)(a+c)-2((1-\nu)^2+h^2)/(a+c)]>2h$. The perturbation is below $10e^{-.99kb}<h$, using $b=150$ and $q=2\pi/1000$. Thus each inverse entry is at most $2/h$. All reflected evaluations have the observing row at least 5 mm from either end, and every nonlocal direct evaluation has separation at least 5 mm. With $|l|,|w|\le3$, $|M_\xi|,|S_\xi|<1$ and $D_s Lq^3>10$, each of $U_n,V_n,D_n$, after removing only the direct diagonal of $U_n$, is bounded in absolute value by $10^5 e^{-.09 n}/n$ for $n>500$. Indeed the homogeneous coefficients are each bounded by $24/h$ and $.99(5q)m>.09n$. Multiplying by $n^2$ gives a tail bounded by its first majorant divided by $.08$ since the successive ratio is below $.92$.

The remaining two-sheet direct diagonal is $(1/a-1/c)/(2hD_s Lk^3)$, within factors $.998,1.002$ of $1/(2D_s Lk^3)$ by the mean value theorem. Integrating $(3t+j)^{-3}$ from 501 and 500 bounds its tail from below and above before applying these factors. The verifier brackets negative exponentials by Taylor degrees 23 and 24 after halving to argument at most $1/8$, then squares the intervals. It uses the same free-level enclosure as Appendix H. At $m=2$ a separate scaled transfer calculation via (C3) cross-checks all four response entries in each geometry. The transfer exponential uses 100 Taylor terms beyond the identity and a norm-series tail bound.

## Appendix M. Persistence of the aligned triangles

**Theorem S9.** Under the assumptions of Theorem S8 there exists $d_6>0$ such that for every $0<d<d_6$ the unique optimal design with at most six sites consists of aligned equilateral triples on the outermost permitted rows, with all six strengths equal. Here and below uniqueness is up to common translation, reflection and relabelling. This is a positive-load statement. Its proof gives no numerical value of $d_6$.

**Localization and active phases.** Denote the aligned probability by $\lambda_0$ and its exact critical budget by $K_c(d)$. The necessity and sufficiency proofs of Appendix I applied to this fixed design use $h=0$ and give
$K_c=k_0d+(k_0^2/j_0)\max_\theta W_{\lambda_0}(\theta)d^2+o(d^2)$.
Any sequence of competitors feasible at this budget as $d\downarrow0$ must converge, along subsequences and modulo symmetries, to $\lambda_0$. Indeed the free tests force the limiting moments, and the necessity argument of Appendix I bounds the limiting cost below by the maximum of $W_\lambda$ after averaging the polynomial correction over three shifts. Theorem S8 then forces alignment. This also excludes lost sites and collisions.

At $K_c$ choose a zero field $u_d=U_d+f_d$ as in Appendix G with free projection normalized by $G=L$ and $f_d$ stable. Write $g_d=Cu_d$. Along a subsequence $CU_d\to g_\theta^0$ smoothly, $\|f_d\|=O(d)$. Equality in the lower estimate for the work in the sufficiency proof of Appendix I requires
$W_{\lambda_0}(\theta)=\max W_{\lambda_0}$ and $f_d/d\to-k_0 H_s^{-1}Z_{\lambda_0,\theta}$ strongly by completion of squares. In particular $\theta$ is one of the six phases in Theorem S8. The gap convergence for $Cf_d/d$ also holds in $C^1$. The reaction measure has mass $O(d)$ by the constant-opening test, the six forces have total variation $O(d)$, and Section 5.1 gives a uniformly summable $O(|m|^{-2})$ first-derivative tail after division by $d$. Fixed harmonics converge by the one-dimensional embedding. Thus all phase translates by multiples of $2\pi/3$, their longitudinal reflections and their transverse sheet interchanges give a finite family of critical tests. The interchange here reflects $y$ and exchanges the sheets with reversed signs, without the half-period translation. Its effect on the limiting phase is a shift by $\pi$. The limiting phases of the family contain all six angles of Theorem S8.

**Nearby designs and tests.** Label the nearby sites by their reference vertices. Let $x$ collect the six changes of probability mass and six phase displacements, each group summing to zero after fixing the origin. Let $Y$ collect the six nonnegative inward distances. For one member of the critical family transport $f_d$ by the local maps of Appendix G with identity translation, freezing its values at the displaced sites. Write $u_X=U_d+f_d\circ A_X$ for this test, where $X=(x,Y)$. The same map acts on both sheets in disjoint patches around the six sites. The map is the identity outside the patches. Each test is feasible by the fixed strictly open bands. The maps can be chosen equivariantly under the finite group by using translates and reflections of one radial cutoff in local coordinates.

In addition to this test use $u_X+t h_X$, where

$$
 h_X=h_{\theta}+v(u_X-u_\theta^0),\qquad
 Ch_{\theta}=\Delta_0(v+S(v)\cos(qx_{\rm long}-\theta)).
$$

Here $x_{\rm long}$ denotes the longitudinal coordinate, $u_\theta^0$ is the base free field and $h_\theta$ is the free parallel variation in Appendix K. In the definition of $h_X$ use for $\theta$ the actual phase of the symmetric free carrier of that test at $d$, converging to its limiting phase. This carrier is nonzero for small $d$. The construction in Appendix K works uniformly for both signs of small $t$. Near the endpoints the maps are the identity, the gaps converge in $C^1$ with strict inward slopes near the base zeros, and elsewhere there is uniform slack. In particular $Cu_X$ bounds a fixed positive multiple of distance to the nearer end, and $Ch_X-v Cu_X$ vanishes at both ends with bounded slope.

Write $F_i(X,t)$ for the work of test $i$ under the proposed design at $K_c$, divided by $K_c$. At $X=0$ both $F_i$ and its $t$ derivative vanish at $t=0$ by criticality and two-sided admissibility.

We record the quantitative estimates needed for this family. With the actual carrier phase just specified, $U_d-u_\theta^0=O(\sqrt d)$ in smooth norms up to the common gauges. Indeed after adding a constant $O(d)$ to restore feasibility of $U_d$, the resulting free row work exceeds $j_0$ by at most $O(d)$, by zero target work and the stable bound. The strict amplitude inequality of Section 3 controls the squared antisymmetric amplitude. The repaired endpoint openings exceed their amplitude bounds by $O(d)$ because the affine row work is strictly increasing with each endpoint near the base orbit and the lower estimate already holds at the amplitude bounds. Normalization controls the remaining magnitude. Consequently $Q[h_X]=O(d)$ uniformly. The free part $h_\theta$ has target work $O(d)$ and pairs with any field by $-dG$, while the remainder is $O(\sqrt d)$ in energy norm. This proves a uniform bound on the quadratic coefficient of $F_i$ in $t$.

At $t=0$ subtract the free spring work of $U_d$ from $F_i(X,0)$. The remainder has first and second $X$ derivatives $O(d)$. This follows exactly as in Appendix G by changing variables in the transported stable energy and pairing $U_d$ by $-dG$. The transported values at the springs are constant in $X$. Also the first $X$ derivatives of $\partial_t F_i(X,0)$ converge uniformly near zero to those of the free spring cross work $2\int g_\theta^0 Ch_\theta\,d\lambda_X$ at the limiting phase. Indeed in $Q(u_X,h_X)$ the terms involving $U_d$ or $h_\theta$ pair by $-dG$, with transported factors of size $O(d)$ in the variable terms. The remaining terms pair the transported stable field with $v(U_d-u_\theta^0)$ or $v(f_d\circ A_X)$. After change of variables their derivatives are $O(d^{3/2})$ before division. This argument avoids differentiating the point loads twice.

**Control of all coordinates except relative rotation.** Suppose distinct feasible competitors at $K_c$ exist along a sequence with $d\downarrow0$. Average $F_i(X,0)$ over the full group. Its first derivative in $x$ vanishes at zero by transitivity on the sites and reflection through a vertex. At $Y=0$ the free spring part of this average is independent of $x$ exactly. Three rotations integrate the squared free wave at each site, and interchange equalizes the two row means. Inward derivatives of the average are strictly negative near zero by the strict slopes of $\Delta_0^2+F^2/2$. Hence for constants independent of the sequence,

$$
 0\le \operatorname{avg}_i F_i(X,0)\le -c|Y|+C d |x|^2 .
 \tag{M1}
$$

Each term is nonnegative. It follows that $|Y|\le C d|x|^2$, $F_i(X,0)\le C d|x|^2$ and $|\partial_t F_i(X,0)|\le C\sqrt d\,|x|$ by testing the two signs at $|t|=\sqrt d\,|x|$. Thus $x\ne0$. Take a subsequential unit limit of $x/|x|$. The first variations in this direction of both the free square and the free cross work must vanish at all six limiting phases. Both are polynomials of degree at most two in phase, hence vanish identically.

For the two rows let the signed first variations of their measures act on the harmonics of orders zero, one and two. The free square kills the first moment of their difference and the second of their sum. The parallel cross work kills the mass difference, the first moment of the sum and the second of the difference, with nonzero factors $r+ps/2,s+rp,ps/2$. The total mass variation is zero. Thus each row has zero variations of all these moments. At an equal triangle these equations leave only rotation. Indeed if $a_j$ are mass changes and $b_j$ are phase changes times the reference mass, the complex moments give $\sum(a_j+i b_j)\omega^j=\sum(a_j+2i b_j)\omega^{2j}=0$ with $\omega=e^{2\pi i/3}$. Conjugating the second and subtracting gives constant $b_j$ and then constant $a_j=0$. The only possible unit direction is therefore a nonzero relative rotation.

**Resolving the last direction.** Subtract the three-rotation average of $F_i(X,0)$ for the longitudinally reflected field from that for the original field. Call this difference $T_d(X)$. The two free contributions cancel identically, even for changed row masses, since the longitudinal reflection preserves each row mean. Hence $T_d(0)=0$ and its first and second derivatives are $O(d)$. By (M1), $T_d(X)=O(d |x|^2)$. Taylor expansion divided by $d|x|$ requires the directional derivative of $T_d/d$ in the limiting relative rotation direction to tend to zero.

In this derivative the transport of the field contributes zero. With the design frozen at the reference sites, the transported work is differentiable by the change of variables and the $C^1$ gap. It is nonnegative on both sides of zero and vanishes there. Subtraction therefore leaves precisely the derivative of the spring evaluation on the original fixed field. Along a relative rotation with unit change of $\alpha$, its free square has derivative zero since each triangle integrates that square exactly. The stable square contributes $O(d^2)$ after normalization by $K_c$. The cross term divided by $d$ converges by the $C^1$ limit to

$$
 -2k_0\,\partial_\alpha
  \left.\int g_\theta^0 C(H_s^{-1}Z_{\lambda_0,\theta})\,d\lambda(\alpha)
  \right|_{\alpha=0}
 =-k_0\,\partial_\alpha W_{\lambda(\alpha)}(\theta)\big|_{\alpha=0}.
 \tag{M2}
$$

Here the Riesz field on the left is held fixed. For the identity, the endpoint weights in (I2) are constant along triangle rotations and the squared dual norm of the change in $Z$ is $o(|\alpha|)$ by any trace Hölder exponent above $1/2$. A common rotation makes no contribution at an active phase by phase stationarity. Translation by $2\pi/3$ leaves (M2) invariant. Reflection reverses its sign and (L3) bounds its magnitude away from zero. The derivative of the difference thus cannot vanish in the limiting direction. This contradiction proves local exclusion and, by localization, global uniqueness. Feasibility at any smaller budget would also imply feasibility at $K_c$, completing the argument.

## Appendix N. Five identical sites require at least three levels

**Theorem S10.** In both reference examples, prescribe exactly five equal positive strengths. At onset every maximizing design has at least two sites strictly on each side of the middle line. Reflect so that the signed median is nonnegative. The three nonnegative heights in $v=2y/o-1$ have range greater than $.00002$. In particular no arrangement on one or two transverse levels is optimal, even with arbitrary longitudinal phases. The exclusion of two levels persists through $d=2\,10^{-9}$ and $5.9\,10^{-9}$ MPa for the 20 and 40 mm overlaps respectively. These small intervals certify a ranking over part of its possible range.

Use Appendix H with the sharper reference bounds $.995\le P(v)/v\le1$ and $.997\le S(v)\le1$. Write $P_0=.995$, $S_0=.997$. In each trial below the parallel parameter is $-t$. The numerator at a site with projection $c$ onto the chosen phase direction is

$$
 [1-tv+(P(v)-t S(v))c]^2. \tag{N1}
$$

We discard the normalization $1+\chi t^2\ge1$ for upper bounds. All $|t|\le.502$ so the tests are feasible on the entire overlap. It suffices to bound a convex average of tests. Section 24 of the placement supplement gives a competing design with normalized minimum above $1.022$. We show a uniform upper bound $1.02185$ for all the excluded one- and two-level cases.

**At most one site in a strict half.** If all sites are nonnegative, average directions with $t=.2$. The result is bounded by $(1-.2v)^2+(v^2+.04)/2\le1.02$ by convexity on $[0,.5]$. Otherwise take the negative site's direction as axis. With probability $w=.1387$ use this axis and $a=.073$ for $t$. With the remaining probability use either perpendicular direction equally and $b=.140$ for $t$. With $c$ the site projection onto the axis, the mean is

$$
 w[1-av+(P-aS)c]^2+(1-w)[(1-bv)^2+(P-bS)^2(1-c^2)] .
$$

Substitute $P=\kappa v$. Separate convexity gives a bound using endpoints of the height half-interval and of $[P_0,1]$, $[S_0,1]$ for $\kappa,S$. Take $c=1$ on the negative site. For each other site maximize the quadratic on $[-1,1]$ by checking the endpoints and any concave vertex. The weighted total is below $1.021839$ by the rational calculation in five_equal.py. Reflection treats the other half. This includes repeated sites and sites at zero.

**Two negative sites and a common nonnegative height.** The negative heights may be different. Choose a unit bisector giving both negative sites the same projection $k\in[0,1]$, allowing a normal for opposite directions. Suppose the other three heights all equal $u\in[0,.5]$. Set $k_c=.028$.

When $k\ge k_c$, use the bisector and $t=P(u)/S(u)$. The positive oscillations vanish. On a negative site of height $-a$ the gap is at most $1+at-k_c(P_0a+S_0t)$. At the endpoints $a=0,.5$ this gives the uniform upper bound on the total

$$
 \frac25\max\{1,1+u/(2S_0)-k_c(P_0/2+S_0P_0u)\}^2+
 \frac35(1-P_0 u^2)^2 . \tag{N2}
$$

When $k<k_c$, test both signs of the axis with a common $0\le t\le1/2$. On the negative sites let $X_i=1+a_i t$, $Y_i=P(a_i)+S(a_i)t$. Put $X=1+t/2$, $Y=.5+t$, $U=1-ut$, $V=P(u)-S(u)t$. For projections $c_j$ of the three other directions let $\mu$ and $q_2$ be their mean and mean square. They satisfy $q_2\le 2/3+|\mu|$. Indeed for $|3\mu|\le1$, maximize the sum of squares on the section of the cube at fixed sum. At a vertex two coordinates are endpoints, giving at most $2+9\mu^2$. For larger mean use $q_2\le1$.

The better sign costs at most the sign average minus $2|D|$, where
$D=-(k/5)\sum_i X_iY_i+(3/5)\mu UV$.
The part $(3/5)|\mu|V^2$ from the moment bound is at most $|V|[|D|+(2/5)kXY]/U$. Since $|V|\le.5$, $U\ge.75$, the term in $|D|$ is absorbed. Thus an upper bound is

$$
 \frac25(X^2+k_c^2Y^2)+\frac35U^2+\frac25V^2+
 \frac25 k_cXY|V|/U . \tag{N3}
$$

The finite arithmetic is specified here for independent verification. On each interval $[l,h]=[i,i+1]/10000$, $0\le i<5000$, use $h$ in the positive linear term of (N2) and $l$ in its negative terms. For (N3) choose $t=\max(0,(z-.2)/(.6z^2+.5))$ at $z=(l+h)/2$. This same trial covers the whole interval. Use $1-lt$ in the numerator, $1-ht$ in the denominator, and bound $|V|$ by $\max(|P_0l-t|,|h-S_0t|)$. The respective upper bounds over all intervals are $1.021115$ and $1.021679$.

**Separation and positive load.** Move the three nonnegative sites to their smallest height and use the preceding trial there. On the physical strip the derivative of (N1) with respect to $v$ has magnitude below nine by (H2), $P'\le1+.19^2/2$, $|S'|\le.19^2$ and $|t|\le.502$. Undoing a height spread of at most $.00002$ adds at most $(3/5)9(.00002)$ to $1.02185$, still below $1.022$. This proves the asserted strict separation. For a design restricted to two levels, the gap in free work is at least $.00015\Delta_0^2$. Appendix H and the trace constant of (F26) give the stated positive-load comparisons. The proof does not require balance or fixed pair spacing.

**Scope.** The conclusion is a restriction on the full optimizing set. The particular three-level design of (F43) is a witness. Its global optimality has not been established.

## Appendix O. Eight and ten identical springs

**Theorem S11.** For the two reference geometries and exactly eight identical springs the unique optimum for sufficiently small positive $d$ consists of two squares on the extreme levels, staggered by $L/8$. For ten identical springs the unique optimum in that regime consists of two aligned pentagons. The cost excess is $B_N^{=}d^2+o(d^2)$ with coefficients given below. These statements allow common translation, reflection and relabelling. At strict first order the relative origin is arbitrary.

Write $l=N/2=4,5$. Equality in the first-order test requires $l$ phases of equal weights in each row, with vanishing first two moments. The first two elementary symmetric polynomials therefore vanish. The polynomial of degree $l$ with those unit roots has coefficients paired by conjugation times the root product, so its last two nonconstant coefficients also vanish. This leaves precisely a regular polygon. The necessary test in Appendix I applies to equal strengths, and averaging over the $l$ rotations kills $h$. Its fixed-design sufficiency test with $h=0$ gives the converse. Thus we only need the minimum over relative rotations of the maximum of $W_\lambda$.

Use (L1) with $m=l n+j$, $x=l(\theta-\alpha/2)$ and $y=l\alpha/2$. In (L2) the even case now means $l n$ even and the odd case $l n$ odd. This follows from the sign of the far contact. Unoccupied frequencies contribute zero after subtracting the continuous square. Write $Q_*^{\rm ang}$ as in (L3) for each new sequence.

**Squares.** At $y=\pi/2$ the odd terms of the contact sum vanish. Positivity of $Q_*^{\rm ang}$ gives exactly $x=0,\pi$ modulo $2\pi$ as maxima, by the same cosine inequality as in Appendix L. Test $x=\pi$ for $y<\pi/2$. Since $V_1>0$, the increase from the staggered maximum is bounded below by

$$
 2\cos y\left[D_1-\sum_{n\ge2}n(|D_n|+|V_n|)\right].
 \tag{O1}
$$

Use $|\sin(nu)|\le n\sin u$ with $u=\pi/2-y$ and $1-\cos(nu)\le n\sin u$ for even $n$. The bracket is strictly positive.

**Pentagons.** At $y=0$ the maxima are exactly $x=\pm\pi/2$ modulo $2\pi$ by the angular bound. At $x=-\pi/2$ put $t=\sin y$. The increase from the aligned maximum divided by $2t$ for $t>0$ is bounded below by

$$
 \sum_{n=1}^5
 \frac{V_n[(-1)^n T_{2n}(t)-1]/2+
 D_n[T_n(0)-T_n(t)]}{t}
 -\sum_{n>5}n(|V_n|+|D_n|),
 \tag{O2}
$$

where $T_n$ here denotes the Chebyshev polynomial $\cos(n\arccos t)$. This follows by writing $T_n(\sin y)=\cos(n\pi/2-ny)$. Each numerator has zero constant term. The polynomial after division has degree at most nine. On each of 16 equal subintervals of $[0,1]$ substitute $t=(j+z)/16$ and take the smallest Bernstein coefficient in $z$. For power coefficients $a_k$ these coefficients are $\sum_{k=0}^h a_k\binom hk/\binom9k$ at indices $h=0,\ldots,9$, by binomial expansion. The Bernstein basis is nonnegative and sums to one. This certifies strict positivity throughout.

**Enclosures and exact coefficients.** In the order 20 and 40 mm the lower bounds for the bracket in (O1), multiplied by $10^9$, are $1519491,1435080$. Those for (O2) are $32101,31981$. The corresponding lower bounds on $10^9 Q_*^{\rm ang}$ are $95270,96173$ for squares and $52826,42673$ for pentagons. The verifier of Appendix L uses respectively 375 and 300 groups with tail majorant $10^5 e^{-.03 l n}/n$ with $l$ sites per row. Thus the first omitted spatial index is at least 1502 in each case. Put $\varepsilon_4=-1$ and $\varepsilon_5=1$. Then

$$
 B_{2l}^{=}=\frac{k_0^2\Delta_0^2}{j_0}
 \left[\sum_{n\ge1}(U_n+\varepsilon_l^n V_n)
       -2\sum_{k\ge1}(-1)^kD_{2k}\right].
 \tag{O3}
$$

In Appendix L units, the intervals for $B_8^{=}$ are $(2089554.093,2089554.269)$ and $(208311.732,208311.755)$. Those for $B_{10}^{=}$ are $(2574281.571,2574281.712)$ and $(237678.064,237678.083)$. Thus, at sufficiently small positive increments, the optimal eight identical springs require strictly less total stiffness than the optimal ten identical springs in both examples.

**Positive-load uniqueness.** We detail the changes to Appendix M. Use the rotations by $2\pi/l$, reflection through the near vertex at zero, and interchange of the sheets with translation by the optimal offset. These act transitively on the sites, since twice the offset is a polygon period or zero. They generate all $2l$ active phases $\theta=(\pi/2+j\pi)/l$. The derivative in relative rotation has opposite nonzero signs on reflected tests by (O1) or (O2) and phase stationarity. The compactness, transport, slope and averaging arguments through (M1) use only strict band slack, rotation exactness through degree two and transitivity. These conditions still hold. The two moment tests now have $2l$ zeros, and there are no mass changes. On each row the real phase displacements have zero discrete Fourier coefficients at one and two, hence also at their negatives. For $l=4,5$ these exhaust the nonconstant frequencies. Only rotation survives, so the reflected difference argument (M2) again gives a contradiction. This proves the asserted persistence.

## Appendix P. Positive-load persistence at three and four sites

**Theorem S12.** In both reference examples, for sufficiently small positive $d$, the unique optimum for three identical springs is a regular middle triangle. The unique optimum for at most four independently weighted springs is the four equal springs on the two outermost levels, with antipodal pairs in quadrature. As usual common translations, reflections and permutations are immaterial. No numerical endpoint of either persistence interval is asserted.

**A smooth family of admissible variations.** We give details since a direct Hessian of the point-load displacement would require regularity not available here. Use Appendix G to localize competitors at the exact critical budget of the proposed probability. The free optimizers are unique in the respective classes by Appendix H and the unrestricted four-site proof (F37). A zero field $u_d=U_d+f_d$ has stable part $O(d)$ in energy and gap $Cf_d=O(d)$ in $C^1$ by the measure estimate of Appendix M. Its free limit at three sites has normalized gap $1+P(v)\cos(qx-\theta)$ in units of $\Delta_0$, by the strict middle triangle bound. At four sites the limits, after rescaling the carrier, have gaps

$$
 1+t v+(P(v)+t S(v))\cos(qx-\theta),
 \qquad
 (\theta,t)=(0,-x_4),(\pi,-x_4),(\pi/2,x_4),(3\pi/2,x_4).
 \tag{P1}
$$

Here the positive row has phases $0,\pi$ and the negative row $\pi/2,3\pi/2$. Indeed equality in (H5) requires $b'=x_4(-a_1,a_2)$ and $D^2=|b'|^2$ for the least endpoint interpolant. The latter forces parallel amplitudes by $HD=a\cdot b'$, hence one of the two axes. Use unit $|a|$ in both cases. All these free gaps have strict slack in bands around the sites and strict inward slopes near their two zeros by Appendix H. The symmetry group generates the full set in (P1).

Transport the stable field as in Appendix G with a small translation of phase $\beta$ outside the site patches, freezing the transported stable values at the proposed sites. Translate the free field by the same $\beta$ everywhere. Denote the resulting field by $u_{X,\beta}$, where $X$ lists the site and mass changes. In (P1) or the three-site test, write $t_0$ for the limiting value of $t$. To vary $t$, prescribe the endpoint gaps of a free field $h_d^{\rm free}$ to be the actual free gaps of $U_d$ at $v=\pm1$ multiplied respectively by $b_\pm=\pm1/(1\pm t_0)$. This defines a bounded free field modulo common gauges, since the two endpoint harmonic amplitudes determine the two carrier vectors and the endpoint means determine the affine part. Its limit differentiates the displayed gap with respect to $t$. Add to the translated $h_d^{\rm free}$ the transported stable field multiplied by the affine interpolant $b(v)$ of $b_\pm$. Denote the result by $h_{X,\beta}$. Its gap minus $b(v)Cu_{X,\beta}$ vanishes at both endpoints and has uniformly bounded transverse derivative there. As in Appendix M, $u_{X,\beta}+\tau h_{X,\beta}$ is feasible for both signs of small $\tau$, uniformly in the other small parameters.

Normalize target work by the reference budget times $\Delta_0^2$. In the parameters $(X,\beta,\tau)$ this trial work converges in $C^2$ to the corresponding normalized free work minus $R(1+\chi(t_0+\tau)^2)$, where $R=1$ or $R_4$. Indeed every stable factor is the transported $O(d)$ field times a smooth bounded multiplier. The change of variables in Appendix G puts derivatives on smooth coefficients. The free-stable cross term pairs by $-dG$ and stable-stable terms are $O(d^2)$ before normalization. At the origin each exact test gives zero with zero first derivatives in $\beta,\tau$. Thus no rate of convergence of the free amplitudes is required.

**Three identical sites.** Suppose distinct feasible competitors approach the reference along $d\downarrow0$. Write their coordinates as phase changes $z_j$ of zero sum and heights $v_j$, and normalize by the Euclidean length of this joint change. Denote the resulting subsequential unit direction by $(z,v)$. For unmodified critical tests the limiting linear forms are proportional to $\sum v_j\cos(2\pi j/3-\theta)$. Their average over rotations is zero. Feasibility makes each nonnegative, so $v_j=m$ is constant. Use all symmetry images and allow $\tau$ to be a separate linear function of the displacement for each image. The exact average has no first variation by symmetry, including transverse interchange. Its limiting quadratic term along the unit direction is the average of

$$
 \frac{P'(0)^2 m^2}{2}
 +2\tau\left[\left(1+\frac{P'(0)S_c}{2}\right)m
      -\frac{S_c}{3}\sum_j z_j\sin(2\pi j/3-\theta)\right]
 +(S_c^2/2-\chi)\tau^2 .
 \tag{P2}
$$

Here $\tau$ in the quadratic term denotes the variation per unit length. The mixed term independent of $\tau$ between $m$ and phase changes cancels on averaging the three rotations. Minimize each square separately. The phase sums have average zero and cannot all vanish unless $z=0$. Also $(1+P'(0)S_c/2)^2>(S_c^2/2-\chi)P'(0)^2/2$ by (H2). The average is strictly negative, contradicting feasibility by uniform Taylor expansion.

**Four sites.** Work first with proposed sites on the extreme levels. For an inward displacement, the average of the unmodified tests has strictly negative derivative in each inward direction at the limiting layout. Indeed the mean square at a positive vertex, averaged over (P1), is
$1+v^2x_4^2+(P(v)-x_4 S(v))^2/2$.
Its derivative at $r=1/2$ is positive by the bounds below. The other side follows by reflection. Symmetry cancels all tangential and mass derivatives of the exact average at the reference. Thus the sum of the inward distances is $O(|X_{\parallel}|^2)$ for any feasible competitor, where $X_{\parallel}$ consists of phase and mass changes. A pure inward change is already excluded. When taking quadratic upper estimates with trial parameters of order $|X_{\parallel}|$ we may drop the nonpositive inward contribution to the average.

Pass to a unit direction of $X_{\parallel}$ as above. Write the changes of total row masses as $m,-m$, their within-row changes as $\pm w_+,\pm w_-$ in addition to half those totals, and the phase changes as $c_+\pm z_+,c_-\pm z_-$, with $c_++c_-=0$. Use the vertex order of (P1). For a test pointing along the positive pair, define

$$
 \begin{aligned}
 A(t)&=(1+rt)(p+st),\qquad B(t)=(1-rt)(p-st),\\
 u&=p-sx_4,\qquad v_*=p+sx_4,\qquad
 H=(v_*^2-u^2)/2 .
 \end{aligned}
$$

Evaluate $A,B$ and their derivatives at $t=-x_4$. The limiting first variation on the two opposite tests, with the first vertex in each pair at the smaller phase, is

$$
 m[(1-rx_4)^2+u^2-(1+rx_4)^2]\ \pm\ (4A w_+ + B z_-).
$$

The first bracket is negative. Every limiting first variation vanishes by feasibility and zero group mean. Hence $m=0$ and $4A w_+=-B z_-$. Exchanging rows gives the corresponding relation between $w_-$ and $z_+$, with the sign determined by vertex ordering.

Here are the quadratic terms averaged over the two signs pointing along the positive pair. The unvaried test contributes
$[-u^2(c_+^2+z_+^2)+v_*^2(c_-^2+z_-^2)]/2$.
This follows by sign averaging the squared cosine, whose first angular derivative is zero at all four sites. Choose a common angle variation $\beta$ increasing the carrier phase, and opposite $t$ variations for the two signs. Their additional contribution is

$$
 \begin{aligned}
 &H\beta^2+(u^2 c_+-v_*^2 c_-)\beta\\
 &\quad +(r^2+s^2/2-\chi R_4)\tau^2+
       (B'-A'B/A)z_-\tau .
 \end{aligned}\tag{P3}
$$

Indeed the last coefficient differentiates the signed first variation before substituting $4Aw_+=-Bz_-$. The unsigned cross derivative of carrier angle and $t$ vanishes at the axes, since the two unperturbed pairs are antipodal. The other two tests give the exchanged formula with the same minimized squares.

Put $c=c_+=-c_-$. Minimizing the two quadratics and then averaging all tests yields

$$
 \begin{aligned}
 &\left[H-\frac{(u^2+v_*^2)^2}{4H}\right]c^2\\
 &+\left[\frac H2-\frac{(B'-A'B/A)^2}
  {8(r^2+s^2/2-\chi R_4)}\right]\,(z_+^2+z_-^2).
 \end{aligned}\tag{P4}
$$

The first bracket equals $-u^2v_*^2/H$. The second is strictly negative by $.4983<p<.4996$, $.9983<s<.9996$, $.332<x_4<.335$ and $0<\chi<.00014$ in both references. For example $0<H<.36$, $A<.15$, $A'>.8$, $B>.95$, $B'<0$, and the positive quadratic coefficient of $\tau$ is below $.76$. These bounds follow from (H5) and the reference enclosures. The chosen test variations can be taken linear in the actual phase changes with the limiting minimizing coefficients. The exact first variations of the full group average still cancel since the derivatives in the two test parameters vanish at the origin. Thus (P4) contradicts feasibility unless $c=z_+=z_-=0$, which also forces all mass variations to vanish. This contradicts the unit direction and proves the result.

## Appendix Q. An inverse formula at prescribed stress

[Source results, scope and evaluation guide](../../docs/TARGET_BUDGET.md)

**Theorem S13.** Fix a strict target $\sigma_0<\sigma<I(\epsilon)$ below the next free level, with the simple fundamental of Section 3 and the odd-sector screen (A1) of the all-load supplement. Here $I$ is the first stress invisible to both extreme rows, equal to the rigid-strip ceiling. The screen holds throughout the attainable interval of the two references. Let $Y=P=[\epsilon,o-\epsilon]$ or $Y=R=\{\epsilon,o-\epsilon\}$. Denote the corresponding minimum continuous budgets by $K_P=K_\infty^\star$ and $K_R$. There is a two-sided finite expression for each reciprocal budget with a prescribed absolute error. No smallness condition on $d=\sigma-\sigma_0$ beyond the stated hypotheses enters the construction.

**Force normalization.** Use the full energy $Q=B-\sigma G$ and angle $\theta=qx$ with probability measure $d\theta/(2\pi)$. Take two nonnegative measures $a,p$ of equal mass on the overlap, with $a$ supported on $Y$ in the transverse variable. Require

$$
 da=h_y(\theta)\frac{d\theta}{2\pi}\,d\pi(y),\qquad
 \int\|h_y\|_2\,d\pi(y)\le1 . \tag{Q1}
$$

Here $\pi$ may be any finite positive measure. There is no density requirement on $p$. Both measures are invariant under $\theta\mapsto-\theta$ and $(\theta,y)\mapsto(\theta+\pi,o-y)$. Set $s=a-p$ and $s_m(dy)=\int e^{-im\theta}s(d\theta,dy)$. In particular $s_0$ annihilates both affine coordinates. Use the two-sheet force kernels

$$
 R_0(y,z)=\frac{|y-z|^3}{6LD_s},\qquad
 R_m(y,z)=\frac{H_{1m}(y,z;\sigma)+H_{2m}(y,z;\sigma)}{L}
 \quad(m\ge1). \tag{Q2}
$$

Use actual sheet coordinates in (C3). The zero block follows by four differentiations and zero total force and moment on each sheet. Any affine ambiguity drops out. Use the **full** inverse at the target, retaining the negative fundamental. Then

$$
 \boxed{S_Y:=\frac1{K_Y}
  =\max_{a,p}\mathcal D(a,p),\qquad
 \mathcal D=-\sum_{m\in\mathbb Z}
 \iint R_{|m|}(y,z)\,ds_m(y)\,d\overline{s_m}(z).} \tag{Q3}
$$

**Proof.** Average designs over translations and transverse interchange. For a symmetric design the half-period interchange splits the carrier into two sectors. The all-load screen makes the odd sector nonnegative at any possible optimal budget. Fixing the even carrier to that of $u_0$ leaves a strictly convex constrained problem in the stable displacement and relative constant. Longitudinal reflection gives a reflection-even minimizer. Equivalently one may keep the full even sector until the carrier phase has been fixed. In the doubly invariant space the free target form modulo constants has one negative square. Write it as $-z^2+\|w\|^2$ and the action of $s$ on gaps as $bz+\ell(w)$. Then $\mathcal D=b^2-\|\ell\|_*^2$ by inversion. The full inverse gives the same pairing by symmetry. Translation of the forces by half a period can make $b$ positive without changing the score.

If $\mathcal D>0$, on the sheet of the negative cone with $z>0$,

$$
 \sqrt{\mathcal D}\sqrt{-Q[u]}\le bz+\ell(w)
 \le\int Cu\,da\le\max_{y\in Y}\|Cu(\cdot,y)\|_2
$$

for admissible fields. The first inequality follows by squaring after Cauchy-Schwarz, the second by $Cu\ge0$. Test the normalized critical field for the optimal design. Its maximum squared row trace $M$ equals its mean against the optimal probability $\pi_*$, by the supporting-exposure condition. For clarity, varying the optimal probability toward any symmetric pair gives the derivative of the minimized work by testing the old and new minimizers in the opposite problems. Coercivity and uniqueness imply convergence of those minimizers. The derivative is nonpositive by optimality, giving the claimed support condition. Thus $-Q[u_*]=K_Y M$ and $\mathcal D\le 1/K_Y$.

Conversely write $g=Cu_*$. The nonnegative reaction $\omega$ satisfies

$$
Q(u_*,v)+K_Y\int g Cv\,d\pi_*\,d\theta/(2\pi)=\int Cv\,d\omega
$$

by the constant-opening argument of Section 5. Its support is in the zero gap. Take $a$ with density $g/\sqrt M$ against the optimal row probability and $p=\omega/(K_Y\sqrt M)$. Condition (Q1) is tight. Testing with the constant opening gives mass balance. Then $C^*s=-Q u_* /(K_Y\sqrt M)$, proving equality. The factor $1/L$ in (Q2) is necessary for total forces. This proves (Q3).

**A finite evaluation without a contact solve.** The following construction is intended as an error certificate. Its enumeration can be expensive. Choose $n\ge2$, $M_n=2(n-1)$, $H=n^2+1$, $D=n^5$ and $\rho=H(4M_n+4)/D$. On the full overlap and on $P$ use $H$ equally spaced transverse nodes including the endpoints. For $R$ repeat the two endpoints in an $H$-entry list. In each list enumerate real polynomials on its entries of the form

$$
 h(\theta)=b_0+2\sum_{m=1}^{M_n} b_m\cos(m\theta).
$$

Coefficients are multiples of $1/D$ with $|b_m|\le1$ for $m>0$ and $0\le b_0\le1+(2M_n+4)/D$. Require, before symmetry averaging,

1. equal sums of constants on the two lists,
2. the sum of $\sqrt{b_0^2+2\sum b_m^2}$ on the design list at most $1+\rho$,
3. every polynomial at each of $J=\lceil 4D M_n(M_n+1)\rceil$ equispaced angles at least $1/D$.

These samples certify positivity everywhere because $|h'|\le M_n(M_n+1)$ and the nearest angle is within $\pi/J$. Average each list under the two symmetries and divide both by $1+\rho$. Merging entries can only decrease the norm sum. Compute (Q3) through $M_n$ and take the largest score and zero, called $s_n$. This uses a finite list of matrix exponentials, arithmetic, square roots and comparisons. A maximum of two real values can also be written $(a+b+|a-b|)/2$.

**Explicit error.** Let $A_m,B_m$ bound $|R_m|,|\partial_y R_m|$ on the overlap. The following recipe suffices. For zero use $o^3/(6LD_s),o^2/(2LD_s)$. For a finite nonzero block take the matrix $A$, $U$, $D_k$, $j$ of (C3) and $T=\exp(b\|A\|)$ in any fixed consistent Euclidean matrix norm, using fixed physical units. Set

$$
 A_m=\frac{2\|j\|}{L}\left[T+T^2\|U\|\,\|(D_k E_k(b)U)^{-1}\|\,\|D_k\|\right],
 \qquad B_m=\|A\| A_m .
$$

The jump has zero displacement, so the same derivative estimate holds across the source. For $m\ge m_0$ choose $m_0$ with $m_0qb\ge1$ and
$c=\min\{(1-\nu)/2,2(1-\nu)\}>0$,
$\sigma t/(D_s m_0^2q^2)\le(1-\nu)/2$.
Use $A_m=C/m^3$, $B_m=Cq/m^2$ with $C=4/(LD_s c q^3)$. In scaled variables the form controls the squared norms of the function and its first two derivatives times $cD_s(mq)^3$ by bounding the mixed bending term by the two pure squares. Unit-interval point and slope trace bounds each cost at most a factor two in the squared norm. Duality and the two sheets give the stated constants.

Write $A_\Sigma,B_\Sigma$ for upper bounds on the sums over both signs including zero. For tails use $\sum_{m\ge j}m^{-p}\le j^{-p}+j^{1-p}/(p-1)$. For $M_n\ge m_0$ one has

$$
 \begin{aligned}
 s_n&\le S_Y\le s_n+E_n,\\
 E_n&=\frac{24}{n^2}\sum_{m=1}^{M_n}m^2 A_m+
 \frac{4C}{M_n^2}+\frac{8o}{n^2}B_\Sigma+16\rho A_\Sigma .
 \end{aligned}\tag{Q4}
$$

To prove this, convolve both maximizing measures in angle with the square of the order-$n$ Fejér kernel normalized to unit mean. Its multipliers $\lambda_m$ are the normalized autocorrelations of $v_j=(1-|j|/n)_+$. They are nonnegative and at most one. The squared norm of the first difference is $2/n$ and $\sum v_j^2=(2n^2+1)/(3n)$. Telescoping the translated differences gives $1-\lambda_m^2\le3m^2/n^2$. Each signed moment has total variation at most two. This proves the first two errors, including both frequency signs. Convolution preserves positivity and contracts (Q1). Assign each measure to nearest respective nodes, preserving its angle dependence. Each displacement is at most $o/n^2$. Reciprocity and the two kernel arguments give the third error.

For each list round the constant coefficients down, then raise selected entries by one unit of $1/D$ to reach the same total $\lfloor D a(\mathrm{overlap})\rfloor/D$. Every constant error is at most $1/D$. Round other coefficients toward zero. Add $(2M_n+3)/D$ to every constant on both lists. The pointwise rounding cost before addition is at most $(2M_n+1)/D$, so the positivity and norm tests hold. Before rescaling each list changes by at most $\rho$ in total variation. Averaging preserves this bound relative to the symmetric pre-rounding measures, using symmetric assignment at grid ties. Rescaling adds at most another $\rho$ per list since their masses are at most $1+\rho$. The signed difference changes by at most $4\rho$ and its old and new variations are at most two. Polarizing gives the last error. This proves (Q4).

The absolute-sum bound gives $E_n=O((1+\log n)/n^2)$. Appendix T uses the stable signs to remove the logarithm from the one-sided score bound for this same list. Once $s_n>0$,

$$
 \boxed{\frac1{s_n+E_n}\le K_Y\le\frac1{s_n},\qquad
 \frac{\text{upper}}{\text{lower}}-1=\frac{E_n}{s_n}.} \tag{Q5}
$$

For every fixed strict target and positive relative tolerance the stopping rule terminates because $S_Y>0$. Intersecting successive intervals preserves validity. For a certified implementation enclose the finite expressions outwards. The list membership tests involve only real algebraic numbers, since all sample angles are rational multiples of a turn. Interval evaluation of the scores can add an arbitrarily small specified enclosure width to (Q4). This is a finite expression at prescribed accuracy, not an elementary finite evaluation of the exact obstacle solution.

**Why finite angular truncation is generally strict.** Suppose every transverse slice of the critical gap is positive on some open angular arc. This holds throughout a sufficiently small onset interval by uniform convergence to the base gap, whose mean is $\Delta_0>0$ at every height. Equality in (Q3) requires $\int g\,dp=0$ by equality in the cone test, after the possible half-turn used above. A nonnegative pressure with finite angular spectrum disintegrates over its transverse marginal into trigonometric polynomials. Indeed all higher conditional coefficients vanish almost everywhere by Fourier uniqueness of the moment measures, simultaneously for the countable set of indices. Such a polynomial vanishing on an open arc is identically zero. This forces $p=0$, hence $a=0$ by mass balance, contradicting positive score. Thus no finite harmonic pressure of this type can give the exact price even in this near-onset case. This excludes one class of shortcuts, without excluding other possible finite formulas.

## Appendix R. What survives at higher stress

**Theorem S14.** Under the hypotheses of Appendix Q let $s_{P,n},s_{R,n}$ be the two finite scores. Use the same error bound $E_n$ for both. Then

$$
 \begin{aligned}
 K_R=K_P
 &\ \Longleftrightarrow\
 s_{P,n}\le s_{R,n}+E_n\quad\text{for every eligible }n,\\
 \max(0,s_{P,n}-s_{R,n}-E_n)
 &\le K_P^{-1}-K_R^{-1}\le s_{P,n}-s_{R,n}+E_n .
 \end{aligned}\tag{R1}
$$

This follows by (Q4) and nesting of the admissible design classes. Every strict loss has a finite witness. A single inconclusive comparison is insufficient to prove equality. The following complementary test can certify equality with a finite strict margin.

**One-field certificate.** Use any admissible doubly symmetric trial $u=u_0+f+a r$ in the carrier normalization of Section 3. Write $g=Cu$, $\psi=\|g(\cdot,y)\|_2^2$ in the angular probability norm. Take $0<K_-\le K_R\le K_+$, for example from (Q5). Set

$$
 \begin{aligned}
 \eta^2&=Q[u]+K_+\psi(\epsilon),\qquad
 \xi=1-\sigma/\sigma_2,\\
 C_1&=\frac{\sqrt{2b}+1/(q\sqrt b)}
 {\sqrt{(1-\nu)D_s L\xi}},\qquad
 C_0=K_-^{-1/2}+o C_1 .
 \end{aligned}
$$

Here $\sigma_2$ is any certified lower bound above the target for the first stable free level after removing the carriers and affine kernel. The symbol $o$ in $C_0$ is overlap width. Put $M_i=\sup_{y\in P}\|\partial_y^i g(\cdot,y)\|_2$ for $i=0,1$ or use upper bounds. Define

$$
 \begin{aligned}
 T&=2\eta(C_0M_1+C_1M_0+\eta C_0 C_1),\\
 F(y)&=\frac{\psi(y)-\psi(\epsilon)}{y-\epsilon}
 \quad(\epsilon<y\le o/2),\qquad F(\epsilon)=\psi'(\epsilon).
 \end{aligned}\tag{R2}
$$

If $\max F+T\le0$, the unrestricted optimum consists of the extreme pair. If $\max F-T>0$, that pair is strictly suboptimal. With a certified strict negative first test, (7) holds at this fixed target, using the all-target count theorem cited below even if there is contact at a row.

**Proof.** Let $u_R$ be the normalized critical field of the extreme pair and $w=u-u_R$. Its carrier vanishes. The variational inequality and the exact quadratic expansion give

$$
 0\le Q[w]+K_R\|Cw(\cdot,\epsilon)\|_2^2
 \le Q[u]+K_R\psi(\epsilon)\le\eta^2 .
$$

On the complement $Q[w]\ge\xi B[w]$. For each sheet subtract the affine part of the zero harmonic using zero mean and first moment in the centered sheet interval. Its transverse derivative vanishes somewhere by integration by parts against the positive parabolic weight vanishing at the ends. Thus its supremum is bounded by $\sqrt b$ times the transverse curvature norm. On the nonzero harmonics apply the one-dimensional trace bound to the transverse slope, using its mean in $y$ and integrating its derivative. The bound is the same curvature term plus $1/(q\sqrt b)$ times the mixed derivative norm by longitudinal Poincaré. Combine the harmonics by orthogonality and the sheets by Cauchy-Schwarz, using $B\ge(1-\nu)D_s\sum\int(w_{yy}^2+2w_{xy}^2)$. The remaining relative affine term is constant by symmetry. Consequently

$$
 \sup_P\|(Cw)_y\|_2\le C_1\eta,\qquad
 \sup_P\|Cw\|_2\le C_0\eta .
$$

The second estimate follows by integration from the row. Differentiating the squared angular norm bounds the exposure derivative error by $T$. Each secant in (R2) is an average of that derivative, so this is a uniform bound even at the permitted endpoint. For the exact field, nonpositive maximum secant is necessary by the first variation in Appendix Q and sufficient by testing all translated critical fields against an arbitrary design. This proves the tests.

In particular the test converges without reconstructing the pressure. Approximate $u_R$ in energy by the dense polynomial fields of Supplementary Note 1, symmetrize and match the carrier by projection, and repair contact by a vanishing constant. As the budget bracket shrinks the residual tends to zero, and $M_i$ stay bounded by the same trace estimates. Strict signs can thus be certified by refinement. For a polynomial trial plus a fixed carrier, bounded derivatives of the explicit functions give interval bounds on the secants using their integral form. A zero margin may require a different argument. Every strict certificate also holds on a neighborhood of its target by continuity of the score expressions and trial work, keeping the same carrier, trial and spectral bounds.

**Relation to the count law.** For the general fixed-target result we use (U1) and (U2) of the all-target discreteness supplement. With only the extreme pair permitted, the reference cost is $K_R$ and the inverse cube with coefficient $\zeta(3)L^2K_R^2/(4\pi^3D_r)$ holds at every fixed strict target. For the full strip the same coefficient with $K_P$ follows whenever (R1) gives equality. More generally, if the optimal transverse masses are purely atomic with sizes $b_i$, the coefficient is $H_I L^2(\sum_i\sqrt{b_i})^4/D_r$. A positive diffuse mass gives order $N^{-2}$. A loss of optimality of the extreme pair alone does not identify the new support or the exponent.

**Limits of an all-load claim.** The positive-clearance counterexample in the edge-clearance supplement satisfies the onset tests and the all-design screen. At $o=20$ mm, $\epsilon=10^{-67}$ mm and $\sigma=1.514995$ MPa it gives a strict attainable loss for the extreme pair. The clearance is a mathematical parameter, not a proposed installation distance. Thus the general onset hypotheses cannot imply extreme-pair optimality on the entire stress interval. For the two reference clearances, Theorem 2 of the article extends F36 through $d=0.020858$ and $0.015760$ MPa, respectively. Table 3 gives the remaining windows and the coverage convention. In the distinct ceiling limit, (FZ2) gives $K_R/K_P\to1$ at fixed clearance. Such a ratio limit allows strict inequality at finite stresses.

## Appendix S. A change of support at a prescribed stress

**Which power applies.** Keep positive clearance and a strict attainable stress fixed. In this appendix the strengths are independently selectable. Write $\mathcal E_N=K_N^\star-K_P$ for unrestricted placement. The full-field results U1–U3 and D1–D2 in the [row](../../docs/ALL_TARGET_DISCRETENESS.md) and [area](../../docs/SHARP_AREA_DISCRETENESS.md) supplements give the unique optimum and the following alternatives.
$$
 d\mu_*=\frac{dx}{L}\left(\sum_i b_i\delta_{y_i}+f(y)\,dy\right),\qquad
 K_P=\sum_i b_i+\int_P f .
$$
There is no singular continuous part. If $f=0$ almost everywhere, then
$$
 \lim_{N\to\infty}N^3\mathcal E_N=C_3
 =\frac{\zeta(3)L^2}{16\pi^3D_r}\left(\sum_i\sqrt{b_i}\right)^4,
 \qquad \alpha_i=\frac{\sqrt{b_i}}{\sum_j\sqrt{b_j}} . \tag{S1}
$$
The $\alpha_i$ are the masses of the weak limit of the transverse counting probabilities. Indeed the mechanical bounds in U2 give the allocation problem with terms $b_i^2/\alpha_i^3$. Apply Hölder to $\sqrt{b_i}=(b_i^2/\alpha_i^3)^{1/4}\alpha_i^{3/4}$ with $\sum_i\alpha_i\le1$. Equality gives (S1), also for countably many rows by finite partial sums and the summability in U1. Two equal rows give $4K_P^2$ for the fourth power, wherever they lie. A stiffness ratio of four gives a limiting count ratio of two. This is not an exact integer rounding prescription.

If $\int_P f>0$, including the mixed case, put $\rho=f/L$ and $J=\int_{\mathcal P}\rho^{2/3}\,dx\,dy$. Then
$$
 \lim_{N\to\infty}N^2\mathcal E_N=C_2
 =\frac{\mathcal Q_2 L}{D_r}\left(\int_P f^{2/3}\,dy\right)^3,\qquad
 p_{\rm count}(x,y)=\frac{\rho(y)^{2/3}}{J}. \tag{S2}
$$
Here $\mathcal Q_2$ is the [planar cubature constant](../../docs/PLANAR_CUBATURE_CONSTANT.md). A row can retain positive stiffness while receiving zero limiting count fraction. The odd equal-strength penalty of Appendix K has a different origin and does not diagnose area mass. These support laws do not require the symmetry screen used below.

For an unrestricted supporting critical mixture let $\psi_*$ be the mean squared opening, $M_*=\max_P\psi_*$ and $\mathcal R$ the continuous residual of [A15–A18](../../docs/AREA_FORMATION.md), defined by $D_rL\psi_*^{(4)}/(2M_*)=\mathcal R\,dy-d\beta$ in the permitted interior, where $\beta$ is the transverse stiffness measure. If $\psi_*(a)=\psi_*(b)=M_*$ at distinct interior points and $\min_{[a,b]}\mathcal R\ge r_0>0$, then $f=\mathcal R$ between them. In fact an intervening open gap with $h=\psi_*-M_*<0$ would have clamped endpoint data and $\int(h'')^2=2M_*\int h\mathcal R/(D_r L)<0$. Conversely positive area mass gives two such points by the continuity of the residual and $f=\mathcal R\,1_{\{\psi_*=M_*\}}$ almost everywhere. In particular
$$
 C_2\ge\frac{\mathcal Q_2 L}{D_r}(b-a)^3r_0^2. \tag{S3}
$$
This test uses the unrestricted field. Failure of (R2) to certify the pair does not establish (S3).

**Theorem S15 (local loss of extreme-pair optimality).** Fix the geometry and assume the hypotheses of Q and the local field continuity and trace bounds used in [A29](../../docs/ALL_LOAD_PLACEMENT.md) and [A39](../../docs/SEPARATED_CROSSOVER.md) on a compact strict stress interval. Normalize both symmetric critical fields to the same free carrier as in R. Subscripts $R,P$ denote the extreme pair and the unrestricted optimum, respectively. Define
$$
 \begin{aligned}
 M_R&=\psi_R(\epsilon),\qquad M_P=\max_P\psi_P,\qquad
 H=\max_P\psi_R-M_R,\\
 \Delta K&=K_R-K_P,\qquad B_{\rm int}=\beta(\operatorname{int}P).
 \end{aligned}
$$
Suppose the pair is optimal at $\sigma_c$ and $\psi_R'(\epsilon)<0$ there. On the strict-loss side sufficiently close to $\sigma_c$, with constants independent of stress locally,
$$
 \Delta K\asymp H^2,\qquad B_{\rm int}\asymp H . \tag{S4}
$$
If all interior ties at $\sigma_c$ have strictly negative second derivative, only finitely many new rows are possible locally and no area component occurs. If there are no interior ties the pair remains optimal. With a single interior tie the new row, whenever loss occurs, is at the midpoint. With exactly one reflected pair of interior ties both new rows occur together. On the strict-loss side under the negative-curvature condition,
$$
 C_3-\frac{\zeta(3)L^2 K_P^2}{4\pi^3D_r}
 \asymp H^{1/2}\asymp(\Delta K)^{1/4}. \tag{S5}
$$
The symbol $\asymp$ means upper and lower bounds by positive multiples in fixed units. The count limit defining $C_3$ is taken first. The theorem does not assume that the stress crosses a transition monotonically.

**Proof and a bound at arbitrary strict targets.** First use only the hypotheses of Q. Put $A=\sqrt{M_R+H}$, $B=\sqrt{M_R}$, $P_0=\sqrt{M_P}$ and $c=K_R^{-1/2}$. With $C_0=c+oC_1$ from (R2) one has
$$
 \boxed{\left(\frac{A-B}{C_0 B+c A}\right)^2
 \le\Delta K\le K_R\left(1-\frac{B^2}{A^2}\right).} \tag{S6}
$$
For the upper bound test the unrestricted purchase on the pair field. It gives $K_P A^2\ge K_R B^2$. For the lower bound let $w=u_P-u_R$ and $b=\sqrt{\psi_P(\epsilon)}$ locally. The pair variational inequality and the support condition for $u_P$ give
$$
 Q[w]+K_R\|Cw(\cdot,\epsilon)\|_2^2+K_R(P_0^2-b^2)
 \le\Delta K P_0^2 .
$$
Indeed $Q[u_P]=-K_P M_P$. The carrier of $w$ vanishes, so $Q[w]\ge0$. By the reverse triangle inequality the two terms multiplied by $K_R$ together dominate $K_R[(B-b)^2+P_0^2-b^2]\ge K_R(B-P_0)^2$ since $b\le P_0$. The trace estimate of R also gives $\sup_P\|Cw\|_2\le C_0\sqrt{\Delta K}\,P_0$. Hence
$$
 A\le(1+C_0\sqrt{\Delta K})P_0,\qquad B\ge(1-c\sqrt{\Delta K})P_0.
$$
Eliminate $P_0$ to obtain (S6). The lower bound does not require charged endpoints in the unrestricted optimum.

For a computable lower estimate use the trial secant $F$ and radius $T$ in (R2). A lower bound on $H$ is the largest of zero and any certified values of $(y-\epsilon)(F(y)-T)$ in the left half. An upper bound on $B$ is $\sqrt{\psi(\epsilon)}+\eta C_0$ using the trial exposure. The fraction in (S6) increases with $A/B=\sqrt{1+H/B^2}$. Thus these two estimates and $c\le K_-^{-1/2}$ give a conservative lower bound on the price difference without solving for $u_P$.

**Local upper estimate.** At $\sigma_c$ the optimal measure is the equal endpoint pair by uniqueness. The normalized fields coincide. Continuity of the unrestricted exposure derivative and the strict inward slope exclude any other maximizer in fixed cut collars. Weak continuity of the measure gives positive mass in each collar, necessarily at its cut. All field norms are locally bounded and $M_R,M_P$ are bounded away from zero. Testing the unrestricted purchase on $u_R$ gives
$$
 0\le Q_{\mu_*}[u_R]=\int_P(\psi_R-M_R)\,d\beta-M_R\Delta K
 \le H B_{\rm int}-M_R\Delta K . \tag{S7}
$$

To control the interior mass in (S7), choose a fixed smooth transverse cutoff $\phi$ supported inside the permitted interval, equal to one outside the two cut collars and between zero and one throughout. Realize $Cv=\phi Cu_R$ by opposite half displacements on the two sheets, extended by zero. The gap of $u_R+t v$ is $(1+t\phi)Cu_R$, so both signs of $t$ with $|t|\le1$ are admissible even at contact. Since the variation vanishes at the cuts, stationarity gives $Q(u_R,v)=0$. Thus the unrestricted cross work equals
$$
 I=\int_{\operatorname{int}P}\psi_R\,d\beta\ge M_R B_{\rm int}
$$
by (S7). The test $u_R-t v$ implies $Q_{\mu_*}[u_R]\ge 2tI-t^2 Q_{\mu_*}[v]$ for $0\le t\le1$. Both $I$ and $Q_{\mu_*}[v]$ have a common finite positive upper bound $D_0$ locally by the bounded fields, fixed cutoff and bounded budgets. Take $t=I/D_0$. Then
$$
 M_R\Delta K+\frac{M_R^2}{D_0}B_{\rm int}^2\le H B_{\rm int}. \tag{S8}
$$
This gives $B_{\rm int}\le D_0 H/M_R^2$ and $\Delta K\le D_0H^2/(4M_R^3)$. Since $A-B=H/(A+B)$, (S6) gives the reverse order for $\Delta K$, and (S7) gives the reverse order for the mass. This proves (S4) without any interior curvature assumption.

Under the additional curvature condition the interior ties are isolated, and finite by compactness outside the collars. Uniform convergence of the exposures and their first two derivatives follows as in A39 from energy continuity and the uniform third-derivative bound of [the contact trace estimate T6](../../docs/CONTACT_TRACE_REGULARITY.md). The bound applies on a slightly larger band still inside the physical overlap. The critical fields and budgets remain bounded on the compact strict interval. Testing by a constant opening bounds the contact masses there, so the source estimates apply to both design classes. Equicontinuity of the second derivatives and uniform convergence then give the asserted convergence by compactness. This step uses continuity only, without assuming that the ties were charged. Strict concavity persists on disjoint small neighborhoods of the ties. The compact remainder has a strict exposure deficit. Thus each such neighborhood carries at most one maximizing level. Symmetry and $B_{\rm int}>0$ give the stated alternatives. Finally the sum of square roots of the new masses lies between $\sqrt{B_{\rm int}}$ and $\sqrt{jB_{\rm int}}$ for $j$ interior ties. The endpoint contribution is $\sqrt{2(K_P-B_{\rm int})}$, differing from $\sqrt{2K_P}$ by $O(B_{\rm int})$. Taking the fourth power in (S1) proves (S5).

For example if $H$ grows linearly with the distance in stress from the transition on one side, the price saving is quadratic in that distance while the change in the inverse-cube coefficient relative to the equal-pair formula at the same budget is of square-root order. Linearity is an additional hypothesis.

**Release of the cut with nonzero curvature.** There is a different local law when the slope vanishes. Keep the local hypotheses of Theorem S15 except for the strict slope. Suppose instead that at $\sigma_c$ only the two cuts maximize exposure and that $\psi_R'(\epsilon)=0$, $\psi_R''(\epsilon)<0$. Put $s=\psi_R'(\epsilon)$ at a nearby stress. For $s\le0$ the pair remains optimal. For $s>0$ the optimum consists of two equally weighted rows at $\epsilon+h$ and $o-\epsilon-h$, and
$$
 H\asymp s^2,\qquad \Delta K\asymp s^2,\qquad h\asymp s . \tag{S9}
$$
The coefficient is exactly the equal-pair expression with $K_P$ in (S1).

Indeed both exposures converge in $C^2$ on the permitted interval by the same interior trace argument applied also to the restricted pair. All maxima lie in two disjoint collars where $-C\le\psi''\le-c_2<0$ for both exposures. Strict concavity gives at most one maximum in each collar. For $s\le0$ the restricted maximum is at the cut and (R2) for the exact field gives equality. For $s>0$ integrating the two curvature bounds gives $s^2/(2C)\le H\le s^2/(2c_2)$ for small $s$. The restricted pair fails, so the unrestricted support consists of a reflected interior pair. The upper estimate in (S6) gives $\Delta K=O(s^2)$.

To see why the price cannot be smaller in order, retain the last term of the variational bound used in (S6). It gives
$$
 c_2h^2/2\le M_P-\psi_P(\epsilon)\le \Delta K M_P/K_R .
$$
Also $\|\psi_P'-\psi_R'\|_\infty\le C'\sqrt{\Delta K}$ by the two trace bounds of R applied to $w$ and the uniform field bounds. Since $\psi_P'(\epsilon+h)=0$, one has $s\le Ch+C'\sqrt{\Delta K}$. Thus $\Delta K$ is bounded below by a positive multiple of $s^2$. Finally the unrestricted design tested on $u_R$ gives $M_R\Delta K\le K_P[\psi_R(\epsilon+h)-M_R]\le K_P s h$. This supplies the lower bound on $h$ and proves (S9).

**Necessary degeneracy for a direct change of power.** If positive area occurs along stresses tending to a strict stress where the pair is optimal, then at that stress some maximizing level must satisfy $\psi_R'=\psi_R''=0$, including one-sided derivatives at the cuts. Indeed take an interior point of a positive plateau at each stress by A18. Compactness and $C^2$ convergence pass the value and the two zero derivatives to a limit point. At the pair optimum the limiting field is the pair field. This argument allows simultaneous interior ties and loss of cut slope. A flat tie alone is not sufficient. Neither a row transition nor a positive plateau is inferred for the two benchmark windows.

## Appendix T. One-sided error and conic evaluation of the inverse price

**Theorem S16.** Use the hypotheses, Fourier normalization, lists and constants of Appendix Q. Here $n$ is the approximation index, $M=2(n-1)$ and $A_1$ is the bound on the first kernel, distinct from the odd-sector test (A1). The very same list maximum $s_n$ satisfies
$$
 \begin{aligned}
 0\le S_Y-s_n&\le E_n^{\rm sign}
 =8A_1(1-\lambda_1^2)+\frac{8o}{n^2}B_\Sigma+16\rho A_\Sigma,\\
 \lambda_1&=1-\frac{3}{2n^2+1}.
 \end{aligned}\tag{T1}
$$
In particular the error is $O(n^{-2})$ for a fixed strict target. This is an upper bound on the loss of optimal score. It gives neither an error equivalent nor a uniform relative tolerance near the ceiling.

**Proof.** Write $d_m$ for the contribution of index $m$ to (Q3), including its minus sign. For $|m|\ge2$ the free block is positive by the next-level assumption. Its inverse is positive in quadratic form, so $d_m\le0$ even for complex force moments. The zero block is unchanged by normalized squared Fejér convolution. With $\lambda_m=0$ beyond the angular cutoff, the loss in the absolutely convergent sum is at most
$$
 \sum_m(1-\lambda_m^2)d_m
 \le(1-\lambda_1^2)(d_1+d_{-1})\le8A_1(1-\lambda_1^2).
$$
The last step uses total variation at most two per signed moment. For $w_j=(n-|j|)_+$, $\sum_j(w_j-w_{j-1})^2=2n$ and $\sum_jw_j^2=n(2n^2+1)/3$. Their lag-one autocorrelation divided by the squared norm gives $\lambda_1$. Apply the transverse assignment and rounding bounds in Q after smoothing. Since $\rho\le10/n^2$ and $1-\lambda_1^2\le3/n^2$, (T1) follows. The improvement over (Q4) comes from the sign of stable work. Arbitrary truncation of a pressure need not preserve positivity.

**Continuous coefficients.** Keep the same transverse nodes and cosine polynomials of Q with real coefficients. Impose both symmetries, equal total means and the design norm sum in (Q1). At every node of both lists impose
$$
 b_0\ge0,\quad |b_m|\le b_0,\quad h(2\pi j/J)\ge\delta b_0,\quad
 \delta=n^{-2},\quad J=4n^2 M(M+1),\quad 0\le j<J .
$$
Since $|h'|\le M(M+1)b_0$, the drop to any nearest angle is at most $\pi b_0/(4n^2)$. All densities are nonnegative. The maximum score $\widehat s_n$ over these compact constraints satisfies
$$
 0\le S_Y-\widehat s_n\le
 8A_1[1-(1-\delta)^2\lambda_1^2]+\frac{8o}{n^2}B_\Sigma . \tag{T2}
$$
Indeed, after smoothing a maximizing pair, mix each density with its own angular mean in proportion $\delta$. This preserves the zero mode and multiplies nonzero harmonics by $1-\delta$. Symmetric nearest-node assignment preserves the margin and contracts the norm sum. The loss estimate of T1 now applies without coefficient rounding.

**Fewer angular constraints.** A second finite cone achieves the same order with only $O(n^3)$ scalar sign constraints. Use $J_0=2M+2$ equally spaced angles $\theta_j=2\pi j/J_0$. At each transverse entry choose nonnegative values $u_j$ and use the actual density
$$
 h(\theta)=\frac1{J_0}\sum_{j=0}^{J_0-1}u_j\,W_n(\theta-\theta_j),
$$
where $W_n$ is the unit-mean squared Fejér kernel of Q. Impose the same two symmetries on the arrays, equal total means and $\sum_{\rm design\ entries}(\sum_j u_j^2/J_0)^{1/2}\le1$. The kernel translates divided by $J_0$ sum to one by discrete orthogonality. Jensen's inequality followed by integration gives (Q1). The means and positivity are preserved and the arrays are bounded. The maximum score $\widetilde s_n$ satisfies
$$
 0\le S_Y-\widetilde s_n\le
 8A_1(1-\lambda_1^4)+\frac{8o}{n^2}B_\Sigma . \tag{T3}
$$
For the recovery test, first convolve the exact measures with $W_n$, move them to transverse nodes and sample those polynomials at the $J_0$ angles. Their means and squared norms are integrated exactly since $J_0>2M$. Reconstruction convolves the polynomials once more with $W_n$ by the same exactness applied to the product with a translate. The second convolution commutes with transverse assignment. Thus relative to the original force measures the multiplier before assignment is $\lambda_m^2$, so the score multiplier is $\lambda_m^4$. This proves (T3). The sample values are auxiliary variables, not physical point springs. The third construction reduces model size at the expense of a larger angular error bound.

**Optimization and stopping.** In either continuous construction, restrict the real coefficient vector $x$ to the balanced symmetry space. By (Q3) its score has the form $b(x)^2-\|Fx\|^2$ with $b$ the linear negative-carrier component and $F^TF$ the positive semidefinite Gram matrix of the stable response. The affine kernel has been annihilated. A half-turn reverses $b$, preserves score and acts by a permutation of the even-sized angular grid. Thus the square root of each finite maximum equals
$$
 \max t,\qquad t\ge0,\qquad \|(Fx,t)\|_2\le b(x), \tag{T4}
$$
subject to the corresponding constraints. The zero case is feasible. Auxiliary radii represent the norm sum. Both models have $O(n^3)$ scalar variables before symmetry reduction. The sampled version in T2 has $O(n^6)$ scalar inequalities. The array version in T3 has $O(n^3)$, in addition to the norm cones. These counts exclude dense matrix storage and do not estimate execution time.

If $0<l\le s\le u$ is a certified enclosure of the chosen finite maximum score and $E$ is its corresponding error, then
$$
 \frac1{u+E}\le K_Y\le\frac1l,\qquad
 \frac{K_{\rm upper}}{K_{\rm lower}}-1=\frac{u-l+E}{l}. \tag{T5}
$$
A feasible force pair alone supplies only a lower score. Independently, every admissible displacement with $Q[v]<0$ bounds $S_Y$ above by $\max_{y\in Y}\|Cv(\cdot,y)\|_2^2/(-Q[v])$ by testing the optimal uniform-in-$x$ design. One may intersect both upper bounds. For $0<L_Y\le S_Y\le U_Y$, the relative price of restriction is bounded by
$$
 \max(0,L_P/U_R-1)\le\frac{K_R-K_P}{K_P}
 =\frac{S_P}{S_R}-1\le U_P/L_R-1 . \tag{T6}
$$
Overlapping intervals alone cannot prove equality. Under (R2) the maximum secant at most $-T$ certifies the pair, a value above $T$ certifies loss, and the intervening range is inconclusive. A zero exact margin can prevent finite termination. Neither finite cone was solved here to extend the certified stress intervals.

## Appendix U. An interval proof of continuous two-row optimality

**Endpoint costs and interpolation in stress.** Let $K_R(d)$ be the cost of the uniform equal pair and let $Q=B-\sigma G$ in full-period units. Write $g=Cu$ and use the angular probability norm throughout. In the symmetric sector the pair energy is $Q[u]+K\|g(\epsilon)\|^2$. The budget is convex in $d$ since it is a supremum of affine lower constraints on $K$ on the fixed cone. Zero row traces impose separate feasibility constraints. Feasibility of two endpoints implies feasibility along their chord by linearity of the full energy.

The odd-sector inequality (A1) of the all-load supplement holds throughout the ranges in Table 3. Its interval test uses an upper bound on the ceiling increment and gives positive margins exceeding 454 and 447, respectively, in the normalization of that supplement. The free form has a single negative direction after restricting to half-period interchange symmetry and even angular parity. Translation aligns the even-sector carrier, and angular reflection averaging leaves it unchanged and discards nonnegative complementary work. Half-period averaging preserves contact. The discarded interchange-odd work is nonnegative for $K\ge 2Ld/\mathfrak b$ by A1. This lower bound already follows by testing the symmetric free trial.

A positive signed score $S$ in (Q3) supplies a feasible endpoint upper cost $1/S$ even before strict attainability has been established. For balanced signed work $s=a-p$, the free inverse of its gap functional has energy $-S$ on the affine quotient. In coordinates with energy $-x_0^2+\|x'\|^2$, two negative-energy vectors have absolute polarized product at least the product of their negative-energy square roots by Cauchy–Schwarz. A half turn of the force changes the carrier sign and preserves its constraints. Choose the sign making the work positive on the test field. Thus for any symmetric admissible $u$ of negative free energy,
$$
 \sqrt{S(-Q[u])}\le \langle a-p,Cu\rangle\le \|g(\epsilon)\|. \tag{U.1}
$$
The last step uses nonnegative pressure, nonpenetration and (Q1) on the pair. This proves the upper bound on the symmetric sector and hence on the full cone by the preceding screen. The finite score is strictly positive and continuous in stress locally, so each endpoint lies strictly below the ceiling. No assumed value of the ceiling enters the comparison.

For an admissible symmetric polynomial trial $u$ put $h=\|g(\epsilon)\|>0$ and $k(d)=-Q[u]/h^2$. Use one fixed trial throughout a closed cell $[a,b]$, chosen from either endpoint. Let $U_a,U_b$ be the two force upper costs. Set
$$
 k_0=\min(k(a),k(b)),\qquad E=\max(U_a-k(a),U_b-k(b)). \tag{U.2}
$$
Then $0<k_0\le K_R$ and $0\le K_R-k(d)\le E$ throughout the cell whenever the checked lower bound is positive. This follows by convexity, with no assumption on monotonicity of the placement sign.

**Trace error between the permitted cuts.** Here $t$ is a dimensionless coordinate and $E$ is a budget error.

Scale the exact symmetric critical pair field $u_R$ to the same free carrier as the trial. The trial has nonzero carrier since $k_0>0$. Let $J$ be the angular half turn, $W=o-2\epsilon$, $t=(y-\epsilon)/W$ and $S_t=(1-t)I+tJ$. Define $v(t)=g(y)/h$, $w=(u_R-u)/h$, $z=Cw(\epsilon)$ and $s^2=Q[w]$. Stationarity in the cone at the critical field gives
$$
 s^2+k_0\|z\|^2\le E. \tag{U.3}
$$
Indeed, expanding the trial pair energy about the exact zero gives a nonnegative cross term along the segment to the trial. The carrier of $w$ vanishes, hence $Q[w]\ge\xi B[w]$ with $\xi=0.72$ by the stable level bounds checked in the verifier. Indeed the first stable level is bounded below by $4(1-\nu^2)D_s q^2/t_{\rm sheet}$, where $t_{\rm sheet}=1.5$ mm, since the complementary fundamental bound in Appendix A is larger. The affine component is retained.

Since $Cw(o-\epsilon)=Jz$, the normalized exact trace is $v(t)+S_t z+r(t)$ with
$$
 \|r(t)\|\le c s t(1-t),\qquad
 c^2=\frac{2W^3}{3D_sL(1-\nu^2)\xi}. \tag{U.4}
$$
Indeed the zero-endpoint inverse of the second derivative on the unit interval has squared kernel norm $t^2(1-t)^2/3$. Scaling back supplies $W^3$. Completing the square in the plate form controls the sheet transverse curvatures by $B/[D_s(1-\nu^2)]$. The two-sheet difference costs a factor two and angular probability a factor $1/L$. Unlike a bound on the entire trace, (U.4) vanishes at both cuts. This makes it possible to divide the exposure difference by distance without amplifying a constant error.

On $0<t\le1/2$ define
$$
 F=\frac{\|v(t)\|^2-1}{t},\qquad
 V=\|v(t)\|^2,\qquad
 A=\left\|\frac{S_t v(t)-v(0)}{t}\right\|^2 . \tag{U.5}
$$
Since $S_0=I$ and $\|v(0)\|=1$, the quotients extend polynomially to zero. The exact exposure difference from the left row, divided by $h^2t$, is at most
$$
 F+2\sqrt{E\left(A/k_0+c^2(1-t)^2V\right)}
   +E\left(c/\sqrt{k_0}+c^2 t(1-t)^2\right). \tag{U.6}
$$
To see this, expand the squares. Self-adjointness of $S_t$ gives the $A$ term and contraction lets us discard $\|S_t z\|^2-\|z\|^2$. Combine the two linear errors by weighted Cauchy–Schwarz. For the mixed error use $2s\|z\|\le E/\sqrt{k_0}$, and for the last square use $s^2\le E$. This proves (U.6). Strict negativity also controls the one-sided derivative. Reflection covers the other half. Translating the exact critical field and averaging its work against any competing purchase now proves the pair lower bound on its budget. Equality forces support on the maximizing levels.

**Enclosing the sign.**

The supplement specifies 58 endpoint trials by exact decimal coefficients and integer stress increments in units of $10^{-6}$ MPa. A Ritz calculation supplied the candidates. The verifier recomputes the inequalities with Arb ball arithmetic, independently of the optimizer residuals.

On sheet one each row of coefficients uses $1,x$ and the twice integrated Chebyshev polynomials $T_0,\ldots,T_{30}$ with both integration constants zero at $x=0$, where $x=2y_{\rm local}/150-1$. Use the orthonormal angular basis $1,\sqrt2\cos(m\theta)$. Sheet two follows by negative reflection and half turn. The constant lift adds half to each opening contribution. Energy uses exact polynomial integration with ball coefficients. The free stress input has lower endpoint $1.493833022071262207528240241235$ MPa and width $10^{-30}$ MPa.

The gap is polynomial in $y/o$ and $(1+\cos\theta)/2$. Tensor Bernstein coefficients, with recursive bisection by de Casteljau, must all be strictly positive on each accepted rectangle. The lift costs no free energy. No contact grid error or solver tolerance is used.

The design force has angular density $g(\theta,\epsilon)/(2h)$ at the left cut and its half-turn translate at the right cut. The two norms sum to one before smoothing. Each pressure triple gives a transverse index in units $o/160$, phase in units $\pi/768$ and positive weight. Use equal reflected angular copies, rescale total mass to the design mean and average by half-period interchange. Apply the unit-mean squared Fejér kernel twice to both measures. This preserves positivity, balance and the (Q1) bound. Its multiplier is the normalized autocorrelation of the triangular sequence. The score therefore uses its fourth power and vanishes beyond mode $2(n-1)$ for these trials. The zero-mode kernel includes both sheets. For positive modes reflection and the two signs give the factor $4/L$ multiplying a single free-sheet kernel. Endpoint sources use the interior limit.

The verifier removes the zero constant of each numerator algebraically before division by $t$. For a polynomial $p(x)=\sum_{j=0}^n a_jx^j$ rescaled to a unit interval, the Bernstein coefficient at index $i$ is $\sum_{j=0}^i a_j\binom{i}{j}/\binom{n}{j}$. Their maximum bounds $p$ from above by the partition of unity. The verifier bounds $F,A,V$ separately by Bernstein coefficients on 16 closed subintervals. The logged upper value is for the chosen endpoint trial. Every cell must pass the strict comparison with $-0.005$ before rounding. The bound uses both endpoint prices even when only one of the two trial fields passes. Equation (U.6) is called P1 in the separate verification note.

To reproduce Table 4 at an endpoint $d$, use the field stored at that endpoint and round $k(d)$ down and $1/S$ up to whole N/mm. The 26 cells of the first geometry and 30 of the second required 1772 and 1382 accepted contact rectangles, respectively. The upper estimate in (U.6) on the final cell was approximately $-0.15936$ for the first geometry and $-0.01234$ for the second. Both runs, at 320 and 448 bits, gave identical printed bounds. The test applies to a closed interval even if the exact location of the worst secant varies with stress. Failure of this sufficient test beyond the reported range does not establish loss of optimality.

## Appendix V. Proof of the shear-transfer result

This appendix proves Theorem 3 for (2a). All costs refer to one period. Use the contact cone, free modes and Fourier normalization of the article. The scalar endpoint is Theorem 1. The proof separates the near-onset choice of the two rows from the high-frequency estimate at a fixed target.

### V.1. Selection of the critical field

For positive $\lambda$, quotient out common in-plane translations and common affine bending with the compensating relative translation that leaves $s$ unchanged. Use zero common affine bending as gauge. Keep the relative affine gap $\ell$ and the constant relative translation. Write $p$ for this translation multiplied by $(\lambda R)^{1/2}$. A periodic rigid membrane motion is a translation. Korn's inequality controls the remaining in-plane fields. At the two uniform rows the mean normal observations control the two coefficients of $\ell$ after subtracting the nonaffine contribution. Similarly the mean tangential observations control $p$. These bounds are uniform as $\lambda$ decreases to zero in these coordinates. At zero one may keep $p$ as an auxiliary variable with positive squared cost and minimizing value zero.

Write $n=(\cos qx,\sin qx)$, $n_\perp=(\sin qx,-\cos qx)$ and parameterize the free sheet waves by amplitudes $a+b,a-b$ in $\mathbb R^2$, so $G=L(|a|^2+|b|^2)$. At the two cuts indexed by $j=-1,+1$, the normal observation is $\ell_j+(j\Delta_\epsilon a+\Sigma_\epsilon b)\cdot n$. Before adding $p$ and applying the directional weights to the waves, the two incremental slip waves are
$(X a+jU b)\cdot n_\perp$ and $-(jY a+V b)\cdot n$. This follows by differentiating the sum of the two sheet waves. The free endpoint constraints give the same affine estimate as Section 3.2. Averaging over both rows therefore gives work per unit normal stiffness at least

$$
 A_\lambda |a|^2+(B_\lambda+\rho^2\Sigma_0^2)|b|^2+|p|^2 .
 \tag{V.1}
$$

Since $B_\lambda-A_\lambda$ is affine and positive at both endpoints, the minimum at $G=L$ has $b=0$, $|a|=1$, $\ell=\Delta_0$ and $p=0$. These fields are feasible since $|F|\le\Delta_0$. At level $y$ the work averaged over longitudinal translations is

$$
 \psi_0(y)=\Delta_0^2+\tfrac12 F(y)^2+
 \tfrac{\lambda e^2}{2}\left(r_x q^2\bar\Sigma(y)^2+r_y\bar\Sigma'(y)^2\right).
 \tag{V.2}
$$

About the overlap midpoint, $F$ is a positive combination of odd hyperbolic sines and $\bar\Sigma$ of even hyperbolic cosines. All averaging factors in (15a) are positive. Hence the profile increases strictly with distance from the midpoint and has a nonzero inward deficit slope at both cuts. Its maximum is $A_\lambda$.

Give the uniform pair total budget $k$ and minimize its quotient at $G=L$. Existence follows as in Section 3.2 with the kernel bounds above. Write $z$ for the stable bending and mean-free membrane fields. A free trial and the spectral gap give $\|z\|=O(\sqrt k)$ and bounded affine and scaled translation coordinates. Delete $z$, keep $p$, and increase the constant opening by the supremum norm of the deleted gap. This repairs contact at a cost $O(\|z\|)$ in work per unit budget. Normalization changes by $O(\|z\|^2)$. Comparing the energies gives $\|z\|^2\le C k(\|z\|+\|z\|^2)$, hence $\|z\|=O(k)$. The critical stress is $\sigma_0+k A_\lambda/L+O(k^2)$ and normalized minimizers converge up to translation to the free orbit. The estimates are uniform on the parameter interval. The quotient is continuous for positive $k$ by concavity, and strictly increasing locally by testing the larger-budget minimizer at the smaller budget, since its row work stays positive. Inversion gives $k=Ld/A_\lambda+O(d^2)$.

For exact equality of the two row means use the interchange of Section 3.3. On $w$ it is minus sheet exchange at $(x+L/2,o-y)$ and on $v$ it is sheet exchange at those coordinates followed by $\operatorname{diag}(1,-1)$ there. Thus the slip is mapped to its negative reflected vector. Both the centered rectangle and diagonal $R$ respect this symmetry. In the odd sector the carrier is $b$. Ignoring contact, its minimum free row work over the affine and translation coordinates is $B_\lambda |b|^2$, by orthogonality of constants and waves. Projecting off the kernel traces and absorbing the cross term $O(k)|b|\|z\|$ into the stable gap bounds the reduction in total energy by $O(k^2)|b|^2$. After subtracting the target increment, $k(B_\lambda-A_\lambda)+O(k^2)>0$ remains on this carrier. With no carrier, the stable gap and kernel controls give strict positivity. The symmetric projection preserves feasibility, so the odd part of a critical field vanishes. At fixed surviving carrier the complement is strictly convex, hence the normalized critical fields form one translation orbit. In particular both the normal and weighted slip mean squares agree across rows.

### V.2. Continuous optimum and its uniqueness

At the exact critical field write $\psi(y)$ for the translated mean of the full connector work. The pressure multiplier has mass $O(k)$ by testing a constant relative opening, which has zero slip. Existence follows by the positive extension in Section 7.1 applied to the gap variations. For interior opposite variations $(\delta w_1,\delta w_2)=(v/2,-v/2)$, the sum of slopes is unchanged. Thus locally the equation for the gap has principal part $D_r\Delta^2 g$, a second-order prestress term and measure sources of total variation $O(k)$ from pressure and normal row force. After subtracting the limiting free equation the second-order source tends to zero in $L^2$. On nested interior patches cut off the sources and convolve with $|x|^2\log|x|/(8\pi D_r)$ in two dimensions. The kernel and its first derivatives are locally continuous, so the particular solution tends to zero in $C^1$ there. Interior estimates for the remaining biharmonic function give the same conclusion from convergence in $L^2$.

The averaged slip converges in $C^1$ on the permitted strip. Indeed translate the rectangular kernel in $L^2$, placing one derivative on the $H^1$ field in the convolution. The constant translation is already controlled in weighted coordinates. The strict deficit slopes in (V.2) and convergence now give, with $\psi_*=P_\lambda+\lambda T_\lambda$,

$$
 \psi_*-\psi(y)\ge c_1\operatorname{dist}(y,\{y_1,y_2\}),
 \qquad c_1>0 .
 \tag{V.3}
$$

There is also a positive physical gap on closed bands containing the entire transverse footprints, since $c<\epsilon$ and $\Delta_0>|F|$ in the interior. Testing any feasible measure on the translated critical fields gives $\int\psi\,d\mu\ge k\psi_*$. This proves optimality and forces equality designs onto the cuts. Each translated field is critical for such a design by nonnegativity and equality of its phase average. Subtract the two equilibrium equations on opposite variations supported in the open bands. Their normal traces can be prescribed independently on the two cuts and the gap there is positive. The difference of the two measures must vanish. This proves uniqueness.

### V.3. Lower bound for arbitrary sites

Fix the target and write $K=K(\lambda)$, $b_*=K/2$, $\gamma=L^2/(32\pi^3D_r)$, $\delta=\mu(\mathcal P)-K$. It suffices to treat $\delta=O(N^{-3})$ by the construction below. Restrict the test space to opposite bending variations in two disjoint narrow clamped bands about the cuts, zero outside, with zero membrane variation. The slip variation vanishes at every site even when a footprint crosses a band boundary. The bare energy on the gap variation has rigidity $D_r$ and geometric coefficient $t/2$. Narrow bands give coercivity and an admissible ball uniform over critical translations. The compliance still has the leading symbol (9).

The excess work on each critical translate is nonnegative, uniformly Lipschitz in phase by the interior estimates, and has mean $\psi_*\delta-\int(\psi_*-\psi)\,d\mu$. Hence its supremum tends to zero. Testing both signs as in Section 6.1 puts the unconstrained band minimizer inside the admissible ball. With the total exposure on the left and in the deficit, (10) now contains only normal forces in its two squared errors. Indeed only normal work has varied. The first squared error and (V.3) give the transverse transport estimate of Section 6.2, of order $O(\delta^\alpha+\delta)=o(N^{-3/2})$ in root mean square dual norm for $1/2<\alpha<1$. The longitudinal moment inequality (11) therefore applies with the normal critical force $b_*g$ in the normalized angular density convention. In the last Parseval step of Section 6.4 the sum of squared gap amplitudes is $P_\lambda$, giving

$$
 \psi_*\liminf N^3\delta\ge
 2\zeta(3)\gamma b_*^2 P_\lambda
 (\alpha_1^{-3}+\alpha_2^{-3}).
 \tag{V.4}
$$

Here $\alpha_j$ are limiting fractions along a subsequence attaining the lower limit. The positive mean gap excludes a vanishing fraction by the zero phase harmonic. The unique minimizing split gives the factor 16, since the fractions sum to at most one.

### V.4. Attainment on the full cone

Minimize at fixed carrier as in Section 7.1, now including the membrane fields. The continuous complement form $H_c$ is coercive by the kernel controls of Appendix V.1 and the stable gap. At unit carrier the minimizing fields form a compact set by the constant-opening repair and strict convexity. In a compact neighborhood of the critical carriers the pressure still has bounded mass and is separated from the whole footprint bands. The constant-opening test and the transverse cutoffs in Lemma 2 lie in this complement. The projection reactions have only fundamental frequency.

For a large longitudinal harmonic set $k=|m|q$. In unit bare energy the bending norms across the width satisfy $\|w\|_2=O(k^{-2})$, $\|\nabla w\|_2=O(k^{-1})$, and Korn's inequality gives $\|v\|_2=O(k^{-1})$. The fixed transverse mean acts boundedly on $L^2$ and the longitudinal multiplier is $O(k^{-1})$. Thus the point-gap observation has norm $O(k^{-3/2})$ by the scaled trace estimate, and the averaged slip has norm $O(k^{-2})$. The compliance on both rows has normal block $\gamma |m|^{-3}I_2+o(|m|^{-3})$, cross blocks $O(k^{-7/2})$ and slip block $O(k^{-4})$. Adding the continuous springs replaces this bare matrix $R_m$ by $(I+b_*R_m)^{-1}R_m$ and leaves these orders unchanged.

The bare pressure response is exponentially small throughout the observed bands by Lemma 2. One derivative costs at most a power of $k$ by the scaled first derivative trace bound. Pressure does not act directly on the membrane fields. Applying $(I+b_*R_m)^{-1}$ to the observed response preserves the exponential estimate for the constrained row traces uniformly in the carrier neighborhood.

Take regular grids with $n_j=N/2+O(1)$ and $n_1+n_2=N$. Begin with total weight $b_*$ on each. For a complementary minimizer at carrier $a$, write $P_j(a)$ for its normal mean square on row $j$. Each observed harmonic $p$ produces residual frequencies $p+\ell n_j$ for nonzero integers $\ell$. The cross and slip blocks are summably smaller even at coincident frequencies. For bounded $|p|$ the distinct residues on each row and (9) give the leading diagonal contribution. The uniform exponential bound controls the tail exactly as in Lemma 3, first below half the row count and then above it. Thus the polarized grid residual satisfies

$$
 \|l_{a,N}\|_{H_c^{-1}}^2=
 2\zeta(3)\gamma b_*^2\sum_{j=1}^2 n_j^{-3}P_j(a)+o(N^{-3}).
 \tag{V.5}
$$

The work error on the unperturbed field is exponentially small. The grid forms converge in operator norm by uniform continuity of the observations on the energy unit ball, using the plate embedding and translation continuity of the averaging kernel. Hence the discrete complement inverse makes only a relative $o(1)$ error in the squared norms. Add $(2\zeta(3)\gamma b_*^2\chi_\lambda+\eta)n_j^{-3}$ on each row for any fixed $\eta>0$. On the critical orbit the added work strictly exceeds (V.5) to leading order because the total row work is the normal mean square divided by $\chi_\lambda$. The strict margin persists in a smaller neighborhood by continuity. The added residual has norm $O(N^{-3})$. The variational inequality of Section 7.3 gives stability there and compactness gives a positive continuous margin elsewhere. Zero carrier is covered by complement coercivity. Send $N$ to infinity and then $\eta$ to zero. Together with (V.4) this proves (15b).

### V.5. Sensitivity and the order of limits

For a fixed target on this branch let $P_\lambda,T_\lambda$ have the definitions of Section 8.7. For positive $\lambda$ the critical field varies continuously modulo translation. Indeed the kernel bounds, compactness and uniqueness above apply along each converging parameter sequence. The budgets are continuous by monotonicity and the feasible rescaling $K(s)\le(t/s)K(t)$ for $0<s<t$. Strong convergence follows by convergence of the elastic energies. Testing the design at parameter $t$ on the critical field at $s$ and reversing the test yields

$$
 K(t)(P_s+tT_s)\ge K(s)(P_s+sT_s),\qquad
 K(s)(P_t+sT_t)\ge K(t)(P_t+tT_t).
 \tag{V.6}
$$

The unchanged membrane work cancels in each comparison. Taking difference quotients proves $-\lambda K'(\lambda)/K(\lambda)=1-\chi_\lambda$ in the interior, with a left derivative at 1. Hence the normal fraction in (15b) can also be obtained from the sensitivity of the continuous cost. This differentiation uses no smoothness assumption on the contact set.

As $d$ decreases to zero the normalized critical fields converge to the orbit in V.1, so $P_\lambda\to A_0$ and $\lambda T_\lambda\to A_\lambda-A_0$. The scalar field has the same limiting waves, with optimal constant slip zero in the limit. Thus $D_0\to\xi$. Combining the ratios of budgets and normal fractions proves (15d). In the isotropic case $r_x=r_y=r$, the limiting relative overestimate of $C_3$ is at most $\tau$ precisely when

$$
 r\le \frac{2A_0}{X^2+Y^2}\left[(1+\tau)^{1/3}-1\right].
 \tag{V.7}
$$

This last equivalence assumes the branch conditions of Theorem 3. It compares coefficients obtained by taking $N\to\infty$ first. Neither a finite pitch error guarantee nor a tolerance on the member load follows.

## Appendix W. A fixed-target law for finitely many occupied rows

We prove (15e) to (15g). The only tangential law is (2a) with fixed averaging dimensions. The proof adapts the projected interpolation used in the scalar row analysis cited in Appendix S. We give its construction here. The new issue is that the normal part of the work can vary between rows and between critical fields. The necessary correction to the budget must stabilize all of them at once.

### W.1. Compactness and critical work

Let $Q_*$ be (2a) with the uniform optimal rows, and let $A(u)=B+M-\sigma_\star G$ denote the part independent of the design. Here $u$ denotes the complete field. Write $S_\mu$ in this appendix for the sum of both connector terms. Let $U$ be the set of critical fields $Q_*[u]=0$, $G[u]=L$, in the contact cone. Use the gauges of Appendix V, omitting membrane variables for $R=0$. A strict competitor at stress $\sigma_\star+\Delta$, $\Delta>0$, can be averaged over translations. Write its transverse measure as $\omega$. Then

$$
 \int_Y W_u\,d\omega\ge \sum_i b_i W_u(y_i)+\Delta L
 \quad (u\in U). \tag{W.1}
$$

For clarity, strict feasibility and compactness of the design domain give a minimizer by the argument of Section 2.2. The work of a fixed field is continuous in the site, and translation averaging preserves every stability constraint. Thus one can always choose a uniform-in-length optimum. Its mass is positive since a free mode can be made admissible by a constant opening. Only the finiteness of its transverse support is additional.

On the cone, bounded bending, membrane and row work bound the fields in their energy spaces even with one occupied row. In fact the nonaffine components are controlled by bending and Korn's inequality. The remaining affine gap is bounded below on the overlap by nonpenetration and bounded above at an interior level by its row mean plus the bounded nonaffine trace. These bounds control both coefficients. Mean slip controls the remaining translation. The unit ball of the controlled space has compact normal and averaged tangential observations in the uniform norm by the plate embedding and translation continuity of the rectangular kernel in $L^2$.

Consequently $G=L$ and $Q_*\to0$ on admissible fields imply precompactness in energy. Weak convergence preserves the constraint and normalization, observations converge uniformly, and equality of the limiting elastic norms implies strong convergence. The same argument applies if the row masses vary by small relative amounts and nonnegative work is added elsewhere. If $U$ were empty, a sequence of unsuccessful proportional reductions of the row masses tending to zero reduction would give a normalized minimizing sequence and hence a critical field. Thus $U$ is nonempty and compact.

For a signed transverse correction $\eta$ with negative part supported only on the occupied rows write $T\eta(u)=\int_Y W_u\,d\eta$. We may use only finite sums of atoms for corrections. The following elementary duality will also be used at positive error levels. For continuous $h$ on $U$ put

$$
 J(h)=\inf\{\eta(Y): T\eta>h\text{ on }U\}.
 \tag{W.2}
$$

The inequality is strict. Finite positive atoms can approximate the work of $\omega$ uniformly on $U$ by joint continuity, so $J(h)<+\infty$. If $T\eta>0$ and the mass were negative, adding a small positive multiple of $\eta$ to the optimum would reduce the cost while retaining stability. Otherwise a sequence of violating fields normalized by $G=L$ would converge along a subsequence to $U$ with nonpositive correction. Thus $J(0)=0$.

For any finite $a<J(h)$, the cone of pairs $(\eta(Y),T\eta)$ is disjoint from the open convex set $\{(x,f):x<a,\ f>h\}$. Separation in $\mathbb R\times C(U)$ gives a nonzero functional $\ell(x,f)=c x-\int f\,d\nu$ nonnegative on the cone and nonpositive on the open set. The unbounded directions give $c\ge0$ and $\nu\ge0$. Strict positive work from (W.1) excludes $c=0$. Normalize $c=1$. Testing both signs on the occupied levels and positive atoms elsewhere gives precisely the constraints on $\nu$ in Section 8.8, denoted by $\nu\in\mathcal D$. In particular $\mathcal D$ is nonempty by using $h=0$. Equation (W.1) bounds $\Delta L\,\nu(U)\le\omega(Y)-K$, so $\mathcal D$ is weakly compact. Weak duality now also rules out $J(h)=-\infty$. Taking $a$ up to the infimum gives

$$
 J(h)=\max_{\nu\in\mathcal D}\int_U h\,d\nu . \tag{W.3}
$$

The same work inequalities certify optimality of any feasible uniform candidate possessing such a measure, by testing all its critical translates. For $m$ permitted levels and $J$ occupied levels, the vectors of $m$ total and $J$ normal means are finite dimensional. Any feasible moment vector is a conic combination of at most $m+J$ such vectors. Indeed divide by total mass, use compactness and the convex hull theorem, then eliminate a linear dependence if necessary. This bounds the number of fields needed, without assuming that the critical set itself is finite.

### W.2. What a supporting measure detects

Fix $\nu\in\mathcal D$ and include independent uniform longitudinal translations of its fields in averages, denoted by square brackets. Put $P(y)=[g^2]$ and $W(y)=[g^2+|\mathcal A s|_R^2]$, so $P(y_i)=p_i$ and $W(y_i)=1$. For any feasible design $\mu$ with excess $\delta$,

$$
 0\le[Q_\mu[u]]=\delta-\int(1-W)\,d\mu\le\delta . \tag{W.4}
$$

For a smooth $q$ supported in the open overlap, let $V_u(q)$ change the two transverse fields by $\pm gq/2$ and leave the membrane fields fixed. These changes leave the slip unchanged identically. Both sufficiently small signs preserve the gap constraint, even at contact. Thus $Q_*(u,V_u(q))=0$ in polarized notation. Testing both signs at size $\sqrt\delta$ for fixed $q$ in (W.4), with bounded quadratic term by compactness, gives

$$
 \left|\int q P\,d(\mu-\mu_*)\right|\le C_q\sqrt\delta .\tag{W.5}
$$

At zero excess take the limit with the step tending to zero. Therefore along near-optimal sequences $P\mu$ converges weakly to $P\mu_*$. No uniqueness of the full optimum or nonzero normal observation on every row is required. Only rows with $p_i>0$ need to be detected by this test.

### W.3. Interpolation at sites of arbitrary transverse position

For any $n\ge1$ sites on the periodic cylinder there is a real $q$ of longitudinal mean zero at every height, equal to one at each site, satisfying

$$
 \|q\|_\infty\le8,\qquad \|\nabla q\|_\infty\le C n/L,\qquad
 \int|D^2q|^2\le \frac{16\pi^3 n^3}{L^2\zeta(3)} .\tag{W.6}
$$

Here the integral covers the whole cylinder. For a proof scale coordinates to $\theta=2\pi x/L,\ z=2\pi y/L$. For each real $t$ project the sites to $\xi_j=\exp(i(\theta_j+t z_j))$. For $u>0$ put $r=\exp(-u/(2n))$ and

$$
 B_u(w)=\prod_{j=1}^n\frac{w-r\xi_j}{1-r\bar\xi_j w},\quad
 F_u(w)=1-\frac{B_u(rw)}{B_u(0)},\quad
 F(w)=\frac1{2\zeta(3)}\int_0^\infty\frac{u^2F_u(w)}{e^u-1}\,du .
$$

Multiplicity is retained. The weight integrates to one by geometric expansion. The real part $p_t(\theta)$ of $F(e^{i\theta})$ has zero mean and equals one at the projected sites. On the disk $|w|\le1/r$ we have $|F_u-1|\le e^{u/2}$. Integration gives $\|p_t\|_\infty\le8$ by the sum over positive half-integers. Cauchy's estimate at the unit circle with distance $1/r-1\ge u/(2n)$ gives an angular derivative bounded by $C n$. Write $f_k(u), f_k$ for the Taylor coefficients. By unimodularity on the unit circle and Parseval, $\sum_{k\ge1} e^{ku/n}|f_k(u)|^2=e^u-1$. Apply Cauchy–Schwarz under the defining integral, putting $e^{-ku/(2n)}u$ in the first factor. Its squared integral is $2n^3/k^3$. Summing proves $\sum k^3|f_k|^2\le n^3/\zeta(3)$, hence $\sum_{k\ne0}|k|^3|\widehat p_t(k)|^2\le n^3/(2\zeta(3))$.

Take $h(t)=2/[\pi(1+t^2)^2]$ and $q=\int h(t)p_t(\theta+tz)\,dt$. This weight has mass one and finite absolute first moment. All projections interpolate the prescribed sites. Plancherel in $z$ gives the Hessian integral as

$$
 \frac{16\pi^4}{L^2}\int_{\mathbb R}(1+t^2)^2 h(t)^2
 \sum_{k\ne0}|k|^3|\widehat p_t(k)|^2\,dt .
$$

The change of variable in transverse frequency contributes $1/|k|$. The integral of $(1+t^2)^2h(t)^2$ is $2/\pi$. This proves (W.6), including its constant. The formulas are measurable in $t$ even for coincident projected sites.

### W.4. Necessary cost for each allocation

Use $c_*=\zeta(3)L^2/(16\pi^3D_r)$. By the upper construction below we need consider only $\delta=O(N^{-3})$. Pass to a weak limit of transverse counting measures divided by $N$ and denote its atom at $y_i$ by $\alpha_i$. Choose disjoint narrow bands about the finitely many rows with $p_i>0$. Count sites in the inner half of each band, choosing its boundaries null for the limiting count measure. Interpolate those $n_i$ sites by (W.6), then multiply by a smooth cutoff equal to one on the inner half and zero outside the band. The resulting $q_i$ has zero mean at every height. For fixed bands the increase in the Hessian bound is $O(N^{5/2}+1)$ by the derivative bound and product rule. With no sites use zero. By (W.5) the inner mass weighted by $P$ tends to $b_i p_i$ and the transition region has vanishing weighted mass.

Test every translated critical field with the admissible change $-N^{-3}\sum_i t_i V_u(q_i)$ for fixed $t_i\ge0$. The continuous linear pairing with the row force averages to zero by longitudinal mean zero. The competitor pairing tends to $\sum_i t_i b_i p_i$. The mean leading quadratic work on each band is $D_r\int P(y)|D^2q_i|^2$. Indeed the integrated Hessian determinant of the compact relative perturbation vanishes by integration by parts. In expanding $D^2(gq_i)$ the lower derivative terms have $L^2$ norm $O(N+1)$ by compactness and (W.6), so cross terms cost at most $O(N^{5/2}+1)$. Geometric work is nonpositive, connector work is bounded, and the slip change is zero. Distinct bands do not interact. Use the maximum of $P$ on each band, take the count limit and then shrink the bands. Continuity of the averaged gap square holds also outside the permitted set within the overlap. Equation (W.4) yields

$$
 \liminf N^3\delta\ge\sum_i p_i(2t_i b_i-c_*^{-1}t_i^2\alpha_i^3).
$$

Optimizing the $t_i$ gives, for every supporting measure,

$$
 \liminf N^3\delta\ge c_*\sum_i b_i^2 p_i/\alpha_i^3 .\tag{W.7}
$$

A missing positive term has infinite cost and zero numerators contribute zero. The argument moved no physical spring and used no assumed rate of decay of the work away from a row.

### W.5. Grid estimates allowing contact on a row

Project onto **all** affine-free bending modes at or below the target, including equality. The space is finite dimensional by compactness of the geometric form, and has only finitely many longitudinal frequencies. At a fixed unit projection $a$ minimize $Q_*$ on the feasible slice. The complement contains the membrane fields and relative affine gap. Its form $H$ is coercive modulo a possible kernel $Z$ of affine gaps zero on the occupied levels, represented by opposite affine motions. For one row this leaves a tilt. Indeed the spectral gap controls the stable part and the observations control the remaining finite coordinates modulo $Z$.

A constant gap repairs any bounded carrier. The cone bounds the tilt as in W.1, so the minimum $\Phi(a)$ exists and minimizers $u_a$ are unique modulo $Z$. The whole family is compact in energy. Changing $a$ by a small amount and adding a constant opening transfers feasibility at a cost tending to zero, giving continuity of values. Coercivity on the quotient then gives strong subsequential convergence and the remaining bounded tilt is finite dimensional. All occupied row observations are independent of this ambiguity. At a zero of $\Phi$ the minimizer is critical, with positive $G$, and can be rescaled into $U$.

Let $G_N$ denote the connector form of regular grids with $n_i/N\to\alpha_i>0$ and row totals $b_i$, minus continuous row work. This notation is local to Appendix W. Uniformly on the minimizing family,

$$
 \begin{aligned}
 G_N[u_a]&=o(N^{-3}),\\
 \|G_N(u_a,\cdot)\|_{H^{-1}}^2
 &= c_*\sum_i b_i^2 n_i^{-3}P_{u_a}(y_i)+o(N^{-3}).
 \end{aligned}\tag{W.8}
$$

The norm is on the complement modulo $Z$. We give details of the first estimate because contact can remove exponential decay.

**Pressure and observed harmonics.** At fixed projection the polarized first variation is represented on the complement by nonnegative pressure supported on $g=0$. For this purpose define a functional on complement gap traces plus the span of $g$ by assigning zero to $g$ and the first variation to the traces. If a trace plus $t g$ is nonnegative, adding a small positive multiple of the corresponding variation to $u_a$ is feasible. This proves positivity and well-definedness. The relative constant bounds the norm, so extend positively as in Lemma 2. The mass is uniformly bounded by the constant test. The remaining projection reactions have only finitely many frequencies.

Use the single-sheet bare inverse at large harmonic $m$ as in Section 7.1. A unit measure of normal pressure has dual energy norm $O(|m|^{-3/2})$ by the scaled trace inequality uniformly up to the physical edges. Each normal row observation has the same order, and the fixed area slip observation has order $O(|m|^{-2})$ by Appendix V.4. The bare response of the row vector to pressure has normal part $O(|m|^{-3})$ and slip part $O(|m|^{-7/2})$. If $R_m$ is the bare compliance and $D_b$ is diagonal with repeated row budgets, the feedback inverse is $(I+R_m D_b)^{-1}=I+O(|m|^{-3})$. Thus these orders hold for the constrained observations as well. Products of slip traces have coefficients $O((1+|m|)^{-7/2})$ by convolution.

**Cancellation in the squared gap.** On an interior row $y_i$ the leading pressure response in the normal Fourier coefficient $g_m$ is
$\int e^{-imqx'}K_m(y_i-y')\,dp(x',y')$ with $q=2\pi/L$. The relative whole-line kernel has transform
$[L D_r((\xi^2+k^2)^2-\tau k^2)]^{-1}$, $k=|m|q$, $\tau=\sigma_\star t/(2D_r)$. Replacing the finite-strip response by this kernel costs exponentially little uniformly in $y'$. Cut off the row source solution in an interior neighborhood and use the weighted estimate of Lemma 2 on the error, then reciprocity. The row feedback in $g_m$ costs $O(|m|^{-6})$. The kernel is bounded by $C k^{-3}e^{-c k|y_i-y'|}$, with derivative in $k$ bounded by $C k^{-4}$ uniformly in the separation. For example, factor the denominator at $k^2\pm\sqrt{\tau}k$ and write the divided difference as the average of $(1+\sqrt z|y|)e^{-\sqrt z|y|}/(4z^{3/2})$ between these two values, times $1/(LD_r)$. Differentiating after setting $z=k^2+t\sqrt\tau k$ gives the derivative bound.

In $\widehat{g^2}_m$ at the row, sum twice over $|j|<m/3$ in $g_j g_{m-j}$ for large positive $m$. The remaining sum is $O(m^{-5})$. Replace $K_{m-j}$ by $K_m$ at cost $O(m^{-4})$ since $\sum |j g_j|$ is uniformly bounded. Completing the low sum to all $j$ costs $O(m^{-5})$. The resulting integral contains $g(x',y_i)$ multiplying the pressure kernel. On the pressure support $g(x',y')=0$. Uniform transverse Hölder continuity of $H^2$ fields and the exponential kernel bound now give $O(m^{-3-\rho})$ for any fixed $0<\rho<1$. Conjugacy handles negative $m$. Summing multiples of the row count proves the first line of (W.8) without a separation assumption.

**Residual.** For any fixed distinct rows the high-frequency normal block is $\gamma |m|^{-3} I+o(|m|^{-3})$ by (9) and localization. Cross blocks and slip blocks have orders $O(|m|^{-7/2})$ and $O(|m|^{-4})$. Feedback preserves the leading term. Low frequency inverse blocks are bounded on the quotient. Each row trace coefficient at index $j$ contributes at $m=j+\ell n_i$, $\ell\ne0$, with a phase and factor $b_i$. Keep finitely many $j$ first. Distinct retained indices in one row have distinct residues. Coincident aliases across rows have a lower order cross block. Summing the two signs gives $2\gamma\zeta(3)=c_*$. Up to $|j|<n_i/2$ the omitted tail contributes at most $C n_i^{-3}$ times its squared coefficient tail. Beyond that cutoff, the sum of absolute coefficients in any residue is $O(n_i^{-3})$, so its total squared cost is $O(n_i^{-6})$ by summability of the inverse blocks. Cauchy–Schwarz controls the cross terms. Parseval proves the second line of (W.8).

### W.6. Simultaneous recovery and optimal fractions

For fixed positive fractions summing to one define
$h_\alpha(u)=c_*\sum_i b_i^2 P_u(y_i)/\alpha_i^3$.
Choose a finite signed $\eta$ in (W.2) with $T\eta>h_\alpha$ and mass arbitrarily near $J(h_\alpha)$. Add $N^{-3}\eta$ to the row budgets. At a new level use $\lfloor\sqrt N\rfloor$ uniform sites, reserving those sites first and rounding the remaining counts to retain their limiting fractions. Negative corrections occur only on occupied levels and simply reduce positive row budgets. Call the gridded correction before the factor $N^{-3}$ the form $T_N$. Its norm is bounded and it tends in form norm to the continuous correction by compactness of the observations. The same compactness gives $\|G_N\|\to0$.

If the constructed design were unstable along a subsequence, normalize a violating field $u$ by unit projection. A zero projection is stable since $H$ is coercive modulo $Z$, $G_N$ and all occupied-level changes annihilate $Z$, and new levels add nonnegative work. For unit projection the violating fields are bounded. Indeed the bare form is bounded below by a positive multiple of the stable norm squared minus a constant, the occupied grids retain positive budgets, and their observations control the affine and translation coordinates on the cone as in W.1. Write $v=u-u_a$. The variational inequality and completion of squares on the quotient give

$$
 Q_*[u]+G_N[u]+N^{-3}T_N[u]\ge
 \Phi(a)+G_N[u_a]-(1+o(1))\|G_N(u_a,\cdot)\|_{H^{-1}}^2+N^{-3}T_N[u].
 \tag{W.9}
$$

The correction is evaluated on the actual field, so no coercivity of $H$ on the tilt kernel is needed. Retaining half the coercive term in the square completion first shows $\Phi(a)\to0$ and $\|v\|_{H}\to0$ under a violation. By compactness and boundedness of the kernel coordinates a subsequence of actual fields converges in energy to a critical $u_0$ with positive $G$. Its occupied traces equal those of the limiting minimizer. Multiply (W.9) by $N^3$ and apply (W.8). The lower limit is at least $T\eta(u_0)-h_\alpha(u_0)>0$ by homogeneity, a contradiction. This proves the upper bound (W.3) for this allocation. It also justifies the order restriction in W.4.

Let $\mathcal P_0$ be the compact convex set of vectors $p$ in the theorem and maximize $S(p)=\sum_i\sqrt{b_i}p_i^{1/4}$. Strict concavity gives a unique maximizing vector $p^*$. If $S(p^*)>0$, every coordinate that can be positive is positive there. Otherwise mixing in a small fraction of a vector positive in a missing coordinate would gain order $\delta^{1/4}$ against at most order $\delta$ loss. Drop the identically zero coordinates temporarily. By Hölder and then the first variation of $S$ at $p^*$,

$$
 \begin{aligned}
 \sum_i b_i^2 p_i^*/\alpha_i^3 &\ge S(p^*)^4,\\
 \sum_i b_i^2 p_i/(\alpha_i^*)^3
 &=S(p^*)^3\sum_i\sqrt{b_i}(p_i^*)^{-3/4}p_i
 \le S(p^*)^4 ,
 \end{aligned}\tag{W.10}
$$

where $\alpha^*$ is (15g). The first inequality holds for total fraction at most one and equality requires the stated fractions and total one. Give omitted levels arbitrarily small fixed positive fractions in the upper construction and pass to the limit in the bound. If all coordinates vanish, any positive fractions give infimum correction zero by (W.3). This completes the proof of (15f) and (15g).

### W.7. Two reflected rows at arbitrary strict targets

Averaging over translations and the interchange in Appendix V.1 proves that the equal pair is optimal for two permitted reflected rows, at every feasible stress. A strict competitor can be symmetrized the same way. Hence $W_1+W_2$ is bounded below by a positive number on $U$ by (W.1). Reflection preserves the critical set. The sum $p_1+p_2$ is at most $2\chi_{\max}$ since $\int(W_1+W_2)\,d\nu=2$. Equality with $p_1=p_2=\chi_{\max}$ follows by averaging a maximizing field with its reflection and normalizing the two total means to one. Concavity in (W.10) then proves (15e). If $P_1+P_2=0$, the gap vanishes on both rows. Below the scalar two-row ceiling a higher-stress scalar design would then require $B>\sigma_\star G$, contradicting coupled criticality. This proves positivity there.

For the derivative, use row averages $P=(P_1+P_2)/2$ and $T$ for unweighted slip mean square averaged over the two rows. The continuous price is nonincreasing and $K(r+h)\ge r K(r)/(r+h)$ for $h>0$ by feasible rescaling. Critical fields at $r+h$ are precompact as $h\downarrow0$ by W.1 and converge along subsequences to critical fields at $r$. Testing at $r+h$ on each field critical at $r$ gives

$$
 \frac{K(r+h)-K(r)}{h}\ge-\frac{K(r)T}{P+(r+h)T}.
$$

Testing in the reverse order gives an upper bound $-K(r+h)T_h/(P_h+rT_h)$ using any field critical at $r+h$. Passing to subsequences gives the maximum of $-K(r)T/(P+rT)$ as the right derivative. This proves the second identity in (15e) without a differentiable critical branch. The two inequalities of (15c) follow by the same tests on scalar and coupled fields, now using averages of the two rows and any scalar critical field for the sufficient bound. No unrestricted two-row conclusion follows from symmetrization on a larger allowed set.

### W.8. Algebraic checks on the allocation and sensitivity

These small examples test the optimization algebra. They make no claim that the chosen work vectors occur for the reference plates. Divide costs by $c_*$. Suppose two occupied rows have budgets 1 and 8. Two critical states have total mean work $(1,1)$ each and normal work $(1,0)$ and $(0,1)$ respectively. A common supporting measure assigns weights $t,1-t$. Formula (15f) maximizes $t^{1/4}+\sqrt8(1-t)^{1/4}$ at $t=1/5$, giving coefficient 125 and fractions $1/5,4/5$. Equivalently equalize the two costs $1/\alpha^3$ and $64/(1-\alpha)^3$. Taking both normal maxima independently would give $(1+\sqrt8)^4$ and uses incompatible weights.

Now allow a third, unoccupied level with total mean work 0 and 5 in the respective states. Feasibility of the dual requires $5(1-t)\le1$, so the maximum moves to $t=4/5$. The two limiting count fractions become $1/3,2/3$. Their required work increments are 27 and 216. Buying 27 on the occupied levels and $189/5$ on the third supplies both at cost $324/5$, exactly the dual value. Add arbitrarily small slack for (W.2). A level can thus enter the leading budget correction while receiving zero limiting count fraction.

For the derivative test consider the two constraints with prices $1/(1+3r)$ and $2/(7+r)$. The larger price switches at $r=1$. The right derivative there is $-1/32$ and the left is $-3/16$. With $K=1/4$ the right derivative selects the larger normal fraction $7/8$, while the left selects $1/4$. The sign and direction in (15e) both matter.

## Appendix X. The area law with linear shear transfer

We prove (15h)–(15j) for the same plates, target and admissible sites as in Section 8.9. The argument also works with the strip restricted to any compact set of permitted transverse levels $Y$ within it. Extend densities by zero across excluded levels. No support regularity theorem for the coupled optimum is used.

### X.1. Continuous problem and planar constant

Put $\beta=L\rho\,dy+\beta_s$, $K=\beta(Y)$, $d\mu_*=dx\,d\beta/L$. Use $U$, $P_u$, $W_u$, $Q_*$ and $T$ from Appendix W, replacing sums over rows by integrals against $\beta$. A translated average of an optimum is feasible at the same cost. The bounds of W.1 and the projection argument of W.5 apply verbatim with a mean against $\beta/K$ in place of a row mean. A bounded nonnegative gap in this mean, after subtraction of the bounded nonaffine part, controls the affine gap since the barycenter has positive clearance. If the support contains two distinct levels, the affine controls on the complement also follow without the cone by the positive definite moment matrix of $1,y$. The one-level case follows from Theorem 4. We henceforth use the coercive complement with norm $\sqrt{H[v]}$ on a test $v$, and the compact minimizing family $u_a$ of W.5.

In (W.2) use corrections $\eta=\eta_+-b\beta$ with $\eta_+$ a finite sum of positive atoms and $b\ge0$ continuous. They are affordable at sufficiently small scale. Testing positive atoms and all such subtractions in the separation proof gives

$$
 \begin{aligned}
 \mathcal D&=\{\nu\ge0\text{ on }U:
        \int_U W_u(y)\,d\nu\le1\text{ on }Y,
        \text{ with equality on }\operatorname{supp}\beta\},\\
 J(h)&=\inf_{T\eta>h}\eta(Y)=\max_{\nu\in\mathcal D}\int_U h\,d\nu .
 \end{aligned}\tag{X.1}
$$

Indeed equality first holds $\beta$-almost everywhere, then on its support by continuity. Strict feasibility gives the uniform mass bound of W.1. Thus $\mathcal D$ is nonempty and compact, and $p_\nu$ varies continuously in the uniform norm. In particular the maximum in (15i) exists. Equation (W.4) and the two-sided gap perturbations still apply. None of these steps requires uniqueness of the optimum.

For the sharp constant we use P1 and P2 of the [planar quadrature proof](../../docs/PLANAR_CUBATURE_CONSTANT.md), including its boundary screening argument. On the unit square torus, for a positive probability rule $\omega$ with $j$ points, set

$$
 E(\omega)=\sum_{k\in\mathbb Z^2\setminus\{0\}}
 \frac{|\widehat\omega(k)|^2}{(2\pi|k|)^4},\qquad
 \mathcal Q_2=\inf_{j,\omega}j^2 E(\omega)=\lim_{j\to\infty} j^2 A_j .
 \tag{X.2}
$$

Here $A_j$ is the best squared error for unit area measure on the open unit square, on clamped tests of unit Hessian norm, with at most $j$ nonnegative masses of arbitrary total. In particular $\mathcal Q_2>0$. The elementary bounds P3 give $0.003517<\mathcal Q_2<0.003712$, and P7 supplies a convergent evaluation. The proof does not require identifying an optimal lattice. For $0<\xi<\mathcal Q_2$ there exists $c_\xi$ with $A_j\ge(\mathcal Q_2-\xi)/(j+c_\xi)^2$ for every $j\ge0$. Each finite-count error is positive by testing an empty subsquare among more than $j$ disjoint subsquares.

### X.2. A local lower bound for arbitrary measures

Fix $\nu\in\mathcal D$ and write $p=p_\nu$. Let $\delta$ be the excess of a feasible design $\mu$. On finitely many disjoint open squares $B$ of side at most $l$ inside the permitted strip use clamped tests $q_B$. Put $e_B=\|p(\mu-\mu_*)\|_{-2,0;B}$ with the Hessian normalization in (X.2). Restrict for now to squares with $\min_B p\ge d_0>0$. Then, for small enough $l$,

$$
 \delta\ \ge\ \sum_B\frac{e_B^2}{D_r\sup_B p+C l} .
 \tag{X.3}
$$

In fact, take $q_B$ to be the Riesz representative of this error divided by the denominator and use the relative perturbation $-g\sum_B q_B$ with opposite half-displacements. The slip is unchanged. The clamped bounds $\|q_B\|_\infty\le C l\|D^2 q_B\|_2$ and $e_B\le C l$ for bounded budgets ensure admissibility for either sign. The continuous first variation vanishes. After averaging all critical translates and $\nu$, the linear decrease is twice the right side of (X.3). The leading quadratic term is bounded by $\sum_B D_r\sup_B p\,\|D^2q_B\|_2^2$ after integrating the determinant of the relative perturbation to zero. The remaining terms cost at most $Cl\sum_B\|D^2 q_B\|_2^2$ by the product rule, the uniform interior $C^1$ gap bound of V.2 and bounded masses. Apply (W.4). These estimates only require $\delta$ bounded.

To handle rough densities, first fix an open square $F$ with $p\ge d_0$. Partition it into equal squares of side $l\sim\sqrt{M/N}$ with $M>0$ fixed. Let $r_B$ be the cell mean of $p\rho$. Keep squares with $r_B\le R_0$ and
$\|p\mu_*-r_B\,dx\,dy\|_{\rm TV;B}\le\varepsilon l^2$.
On these squares, with $n_B$ interior sites, scaling and the triangle inequality give

$$
 e_B\ge l^3\left(\frac{\sqrt{\mathcal Q_2-\xi}\,r_B}{n_B+c_\xi}
                         -C\varepsilon\right)_+ .
 \tag{X.4}
$$

For almost every point of density value below $R_0$ its cell eventually passes these tests by Lebesgue differentiation of the density and of the singular measure. Square boundaries can be assigned arbitrarily for computing area averages. Boundary atoms of competitors are invisible on clamped tests. On squaring use $(a-b)_+^2\ge(1-\varepsilon)a^2-b^2/\varepsilon$. The scaled total subtraction is at most $C_{d_0,F}\varepsilon M^2$. Apply Hölder to the retained terms with denominators $(n_B+c_\xi)^2$. The numerator before cubing is the sum of $l^2 r_B^{2/3}/(D_r\sup_B p+Cl)^{1/3}$. The sum of the counts with offsets divided by $N$ is at most the count fraction of $F$ plus $c_\xi |F|/M+o(1)$.

Take a subsequential weak limit $\alpha$ of the counts divided by $N$, and take $F$ with $\alpha$-null boundary. Pass first to the limit in $N$ using Fatou, then send $\varepsilon$ to zero, $R_0,M$ to infinity and $\xi$ to zero. The same proof on disjoint squares adds their bounds. Exhaust the open set $p>0$ by interior squares with null boundaries, using shifted nested meshes and finite partial families. By Hölder, for any finite partition into rectangles $F$ with null internal boundaries we obtain

$$
 \liminf N^2\delta\ge\frac{\mathcal Q_2}{D_r}
 \sum_F \frac{(\int_F \rho^{2/3}p^{1/3})^3}{\alpha(F)^2}.
 \tag{X.5}
$$

Here and below planar integrals use $dx\,dy$. Outer boundary counts may be included on the right. A positive numerator over zero is infinite and zero numerators contribute zero. With one rectangle maximize over $\nu$ to get (15i) from below. If the coefficient is positive and attained asymptotically, equality in Hölder for a maximizing $\nu$ forces mass one and (15j) on every such partition. This also proves independence of the resulting density from the maximizing measure and from the chosen uniform optimum once the upper bound holds.

### X.3. Regularity needed for the direct work error

Set $z=\mathcal A s$, $F_a=g_a^2+|z_a|_R^2$. We record two different properties of this fixed rectangular observation. On the full energy ball $z$ is bounded in $H^2$ on a neighborhood of the strip, and $\partial_{xy}z$ is bounded in $H^1$. Indeed one derivative of a box gives a difference of edge traces in convolution form, and one derivative in each direction gives a sum of four translates of $s\in H^1$. All footprints stay strictly inside the common physical domain. For the minimizing family we also have, componentwise,

$$
 D^4 F_a=f_a\,dx\,dy+\lambda_a,\qquad
 \{f_a\}\text{ precompact in }L^1,\qquad
 |\lambda_a|\le C\,dx\,( \beta_s+\tau_{2c}\beta_s+\tau_{-2c}\beta_s).
 \tag{X.6}
$$

Here $\tau$ denotes translation in $y$ and $c$ is the transverse half-width. Measures are taken on a slightly enlarged strip. The assertion concerns fourth weak derivatives, without any claim of four classical derivatives at a spring row.

**Local operators.** Use nested interior cutoffs. For the gap the principal equation is $D_r\Delta^2 g_a=$ contact pressure minus $g_a\mu_*$ plus terms precompact in $L^2$ from prestress and the finite projection. Pressures have uniformly bounded mass as in W.5. The sum of sheet deflections has no local normal or pressure source. Its leading forcing is a divergence of the shear density $\mathcal A^*(Rz_a\mu_*)$ times a fixed constant. The two membrane equations have the same density with opposite signs and the constant isotropic elasticity operator. This follows by testing (2a) in the difference, sum and membrane coordinates. Projection reactions are smooth locally with bounded coefficients, as follows by testing the finitely many carriers. The shear density is bounded in $L^2$ and precompact there by uniform convergence of $z_a$ along subsequences. The sum is locally precompact in $H^3$ by the biharmonic interior estimate.

For clarity the resulting convolution estimates are detailed next. Use the principal whole-plane inverses at frequencies above one with a smooth low-frequency cut. Local remainders away from the sources are smooth by interior ellipticity. One may take the sources for the shear equations on their full compact footprints, solve first there by the whole-plane inverses, and restrict the homogeneous remainder to a neighborhood of all footprints before the last averaging. Low-frequency errors are smooth with uniform bounds. The second-order prestress in the sum equation is precompact in $H^1$ locally by the preceding $H^3$ estimate. Its response after taking a gradient and averaging once is precompact in $H^4$ locally. This argument uses only a smaller positive margin beyond the footprints.

**Order-zero kernels on rows.** The fourth derivatives of the principal gap inverse are order-zero operators. For the slip, before the two box convolutions the membrane inverse and the gradient of the biharmonic inverse acting on a divergence both have order minus two. In Fourier variables each fourth derivative of their twice averaged response can therefore be written as a smooth homogeneous degree-zero multiplier at high frequencies applied to

$$
 (-\Delta)(a*a)*(R z_a\mu_*),\qquad
 a=\frac{1_{[-h,h]\times[-c,c]}}{4hc}.
 \tag{X.7}
$$

The box is even. The Laplacian of its tensor product of triangular kernels is a finite signed measure. In the first coordinate the second derivative gives three shifted point masses times a transverse triangle. This term has a precompact $L^2$ density after convolution with the source. In the other coordinate it gives three transverse shifts $0,\pm2c$ with a longitudinal triangle. The latter terms are longitudinally Hölder densities against translated copies of $\beta$.

Here is the kernel estimate used in both equations. For a degree-zero smooth multiplier $T$ off zero in two dimensions and a source $b(x,y)\,dx\,d\gamma(y)$ with $\gamma$ fixed finite and $b$ uniformly Hölder and precompact in the uniform norm, its image consists of a constant multiple of the same source and a precompact $L^1$ remainder locally, for the even multipliers here. Indeed freeze the longitudinal factor at the evaluation coordinate $x$. Integrating the kernel along the longitudinal line corresponds to the multiplier at $(0,\xi_y)$, constant for the two signs since the symbols are even under simultaneous reversal. Subtracting low frequencies adds a smooth local term. The difference $b(x',y')-b(x,y')$ bounds the off-diagonal kernel by $C|X-X'|^{-2+\gamma_0}$ for a Hölder exponent $\gamma_0>0$, where $X=(x,y)$. The contribution within distance $d$ is $O(d^{\gamma_0})$ in $L^1$ uniformly. Truncation away from the diagonal gives compactness. For the kernel bound, decompose the smooth symbol into dyadic annuli. The inverse transforms are bounded by $C_j2^{2k}(1+2^k|X|)^{-j}$ on scale $2^k$ by integration by parts. Summation gives the stated estimate and justifies freezing by first using finite sums. Periodizing in $x$ or localizing a periodic extension changes only smooth far terms. All estimates also hold for matrix entries.

**Contact cancellation.** In $g_a D^4g_a$, commute multiplication by $g_a$ past the order-zero multiplier. The commutator is precompact in $L^1$ by the same integrable difference estimate, now using the uniform Hölder bound on $g_a$ and weak compactness of bounded source measures on the cutoff domain. The pressure contribution inside the multiplier vanishes because $g_a=0$ on its support. The remaining row source is proportional to $g_a^2\mu_*$. Apply the frozen estimate above and split $\beta$ into its integrable and singular parts. The other terms in $D^4(g_a^2)$ are precompact in $L^1$. Indeed second derivatives are precompact in $L^2$, first derivatives converge uniformly along subsequences by the continuous first derivative of the local biharmonic fundamental solution, and third derivatives are precompact in $L^1$ by convolution of bounded measures with the locally integrable third derivative kernel. For a distributional justification, smooth the local equation and gap together. The commutator estimate is uniform and the smoothed product of gap and pressure tends weakly to zero before applying the multiplier. Testing against smooth functions passes this limit. Lower products converge as above.

For $z_a$, (X.7) already gives the fourth derivative as a measure of the indicated form plus an $L^1$ term. The principal third derivative after the same extraction of $-\Delta$ has order minus one, hence a locally integrable kernel by the annular estimate. First derivatives of $z_a$ are precompact in the uniform norm by moving one derivative to the strongly compact $H^1$ slips and translating the $L^2$ box. Second derivatives are precompact in $L^2$. The product rule, or smooth approximation, now proves (X.6). The argument also covers $R=0$ by omitting slip throughout.

**Local consequence.** A positive rule of the same mass $m_B$ as the target in a square of side $l$ and exact through total degree four has work error bounded by

$$
 C m_B l^2\left(\|f_a-d_B\|_{L^1(B)}+
                         |\lambda_a|(B)\right)
 \tag{X.8}
$$

for any constant fourth derivative tensor $d_B$ with the derivative symmetries. Subtract its quartic polynomial, then subtract a cubic to give vanishing means of the remaining derivatives through order three, working down by degree. On the unit square repeated $L^1$ Poincaré inequalities, the first one for bounded variation, and the bound of the sup norm by the $W^{2,1}$ norm give the estimate. The last bound also follows by integrating in each variable using the mixed derivative. Scale back and use positivity. Closed-square bounds can be used, with bounded overlap for equal grids. For variable subdivisions use the open interiors in (X.8), extending the continuous representative to the closure. The corresponding bilinear estimate on an $H^2$ test $v$ by subtraction of an affine function is $C m_B l\|D^2v\|_{2,B}$.

### X.4. Square rules that suppress shear harmonics

We need a positive rule on a unit square $B$ matching area moments through degree four, with error represented for all $H^2(B)$ tests by $\int_B T:D^2v$. Given any $\varepsilon>0$ we can arrange, with $j$ the point allowance (including 15 spare points),

$$
 j\|T\|_2\le\sqrt{\mathcal Q_2}+\varepsilon,\qquad
 j\left(\left\|\int_0^1 T_{xx}\,dy\right\|_{L^2_x}
       +\left\|\int_0^1 T_{yy}\,dx\right\|_{L^2_y}\right)\le\varepsilon .
 \tag{X.9}
$$

Also $\int T=0$ for a symmetric representative by quadratic exactness.

To prove this start from a fixed periodic $k$-site rule in (X.2). Let $P=D^2\phi$ be the zero-mean periodic tensor solving $\Delta^2\phi=\omega-1$, so $\|P\|_2^2=E(\omega)$. Rotate the pattern so every nonzero reciprocal vector has both components nonzero. This excludes countably many angles. At small pitch $d$ write $P_d$ for the rotated and scaled tensor, rotating both its indices too. The corresponding area-normalized periodic rule $\omega_d$ satisfies $\omega_d-1=d^2\operatorname{div}\operatorname{div}P_d$. Choose a smooth cutoff $0\le\chi\le1$ compactly supported inside $B$ and equal to one except in a thin boundary strip. Use the positive rule $(1-\eta^2)\chi\omega_d$ with $0<\eta<1$ and $\|1-\chi\|_2\le\eta^2$.

For the error against $(1-\eta^2)\chi\,dx\,dy$ the leading tensor is $(1-\eta^2)d^2\chi P_d$. Terms differentiating $\chi$ are $o(d^2)$ in the dual of $H^2$ by weak convergence of $P_d$ to zero and compactness into $H^1$. Each of the two indicated transverse averages of $\chi P_d$ tends strongly to zero in $L^2$. For a finite Fourier sum integrate each nonconstant mode in the averaging coordinate. The general case follows by approximation in the periodic $L^2$ norm and covering the square by rotated cells. Similarly $\|\chi P_d\|_2^2\to E(\omega)\int\chi^2$.

The errors on all degree-four moments are $o(d^2)$. Add to the remaining density $1-(1-\eta^2)\chi$ a polynomial of norm $o(d^2)$ to cancel them exactly using the invertible polynomial Gram matrix. The density stays positive for fixed $\eta$ and has $L^2$ norm at most $2\eta^2+o(1)$. On a grid with about $\eta k/d^2$ small squares, replace this density by positive rules of at most 15 sites per square matching the 15 monomials through degree four. Such a rule follows by taking the convex hull of the 14 nonconstant moments. By the affine estimate after (X.8) and Cauchy–Schwarz its dual error is at most $C d^2\eta/k$ in Hessian norm. After removing the leading tensor, the remaining error annihilates affine functions. The bound on $H^2$ thus gives the same order in Hessian norm up to a fixed constant by affine subtraction. Represent it by a symmetric tensor of that norm by Hilbert space duality on Hessians.

The total allowance is at most $(1+15\eta)k/d^2+O_k(d^{-1}+1)$ including the spare sites. First choose $k,\omega$ nearly optimal, then $\eta$ small, then $d$ small. This proves (X.9) with a fixed finite template. The rotation is internal to the square. There is no rotation of the physical shear law.

**Perturbed cells.** For any sufficiently small total variation perturbation of unit area measure to a probability on $B$, the same conclusion holds with tolerance $2\varepsilon$, using sites in its closed support. For a fixed template, move every point to that support. Distances tend uniformly to zero since a missing disk portion costs area. The induced functional changes by $o(1)$ on the $H^2$ unit ball by compact embedding. Retain a factor $1-\kappa$ of this moved rule. The moment vector still required divided by $\kappa$ tends to the uniform vector for fixed $\kappa>0$. The latter is interior to the convex hull of nonconstant monomial vectors, since a nonconstant polynomial cannot have its mean as an extremum. The hulls over the perturbed supports converge in Hausdorff distance, hence contain a fixed ball about this vector. Supply the remainder using the 15 spare points. The change of error annihilates affine functions and has Hessian dual norm $O(\kappa)+o(1)$. First take $\kappa$ small for the fixed allowance $j$, then choose the variation tolerance. This proves the claim without any assumed interior in the permitted set.

### X.5. Allocating the grid and treating singular stiffness

First use a bounded areal density $r=\min(\rho,R_0)$ as the main purchase, with $R_0$ fixed. Take a strictly positive bounded piecewise constant site density $a(y)$ on finitely many horizontal bands with $\int_{\mathcal P}a=1$ and a reserve fraction $0<\theta<1/2$. In each band tile from inside by squares of side $l$ given by $l^2=j/((1-\theta)Na)$. Boundary strips have vanishing area. Use (X.9) on cells whose normalized measure $r\,dx\,dy$ passes the perturbation tolerance, scaling weights to the exact cell mass. Their total count is at most $(1-\theta)N$. For fixed parameters the missed main mass tends to zero by Lebesgue differentiation at every positive Lebesgue point up to a null set.

Additionally omit cells meeting a compact planar null set carrying all but an arbitrarily small mass of the fixed singular majorant in (X.6). Their total area tends to zero. For retained cells $N^2m_B l^2$ is bounded for the fixed template and parameters. Equation (X.8), with cell averages of $f_a$ as polynomial data (here the subscript refers to the minimizing family), makes the scaled direct work error arbitrarily small uniformly. Indeed cell averaging converges in $L^1$ uniformly on compact families by approximation by continuous functions. Choose the omitted singular tail small after fixing the template. The same reasoning works for the translated copies in (X.6).

**Reserve rule.** For any finite positive measure on a fixed square of area $V$, mass $M_0$, subdivide into four equal squares until every nonempty leaf satisfies $m_B l^2\le t/N^2$. Assign boundary mass once. At depth $k$ the number of split cells is at most

$$
 \min\left(4^k,\ \frac{M_0 V N^2}{t\,4^k}\right).
 \tag{X.10}
$$

Summing the two geometric tails and using at most 15 supported moment nodes per leaf gives a count at most $C(1+N\sqrt{M_0 V/t})$. Stopping is finite. The rule has absolute direct error at most $Ct/N^2$ by (X.6)–(X.8) and squared Hessian dual error at most $CtM_0/N^2$ by $\sum m_B^2 l^2\le tM_0/N^2$. These bounds can use one common bounding square by bounded extension of tests. More explicitly, lift one longitudinal period, include the strip in a square and smoothly cut off the periodically continued observations in the larger interior neighborhood where available, keeping them unchanged on the strip. This preserves the derivative bounds. All rule sites remain in the closed support of the assigned measure.

Apply this construction to the singular stiffness on finitely many disjoint mesh squares covering a compact subset of its support of full mass up to a chosen small error and zero area. Such a compact subset exists by singularity and inner regularity. The total covering area can be arbitrarily small. Use one more bounding square for all remaining mass, including the omitted main cells and the tail $\rho-r$. At fixed $t$ the total count fits in $\theta N$ with strict slack for large $N$, by Cauchy–Schwarz on $\sum\sqrt{M_i V_i}$, taking the covered area and residual mass sufficiently small. Direct errors sum with bounded overlap, and so do squared dual errors with the same bounded-overlap factor. This includes dense singular supports. All reserves are exact in mass. The full rules converge weakly to $\mu_*$ by the dual estimates and density of smooth tests. In particular their work forms converge in operator norm by compactness of the observations.

### X.6. The residual and the full stability test

For a normalized projection write $u$ for its continuous minimizer. Denote the difference of discrete and continuous connector forms before any budget correction by $G_N$. Fix $\theta$ and tolerances $\delta_0,\gamma>0$. For sufficiently large $R_0$, any fixed allocation $a$ as above and all sufficiently large $N$, the construction gives uniformly on the minimizing family

$$
 \begin{aligned}
 N^2|G_N[u]|&\le\delta_0,\\
 N^2\|G_N(u,\cdot)\|_{H^{-1}}^2
 &\le (1+\gamma)h(u)+\delta_0,\qquad
 h(u)=\frac{\mathcal Q_2}{D_r(1-\theta)^2}
                \int_{\mathcal P}\frac{r^2 g_u^2}{a^2}.
 \end{aligned}\tag{X.11}
$$

The reserve count requires $R_0$ sufficiently large for the chosen reserve threshold. The order of choices below avoids a dependence of that threshold on $R_0$.

**Main residual.** Let $T_B$ be the unit-square tensor of the actual rule transported in value to its physical square. The signed rule there acts by integration against $m_B T_B:D^2v$, since the derivative and area scalings cancel. The tensors $N m_B T_B$ on disjoint retained squares are bounded in $L^2$ and weakly null by their zero cell means and vanishing diameters. For unit complementary tests $v$ take a weakly convergent subsequence and subtract its limit. The limit contributes $o(1)$ after scaling by $N$, by compactness of the minimizing family and continuity of products in $H^2$. For weakly null remainders in the energy space all product terms with fewer than two derivatives on the test observations vanish in $L^2$ by compact embedding into continuous functions and $W^{1,4}$. Use compactness of the other factors where the derivative falls entirely on the minimizing field.

For the shear term the mixed second derivative of $z_v$ tends strongly to zero in $L^2$ by X.3. In pairing $D_{xx}z_v$ against the $xx$ entry of the tensor times $Rz_u$, first freeze $Rz_u$ within the cell by uniform continuity. Replace $D_{xx}z_v$ by its average in $y$ there. The total $L^2$ error is $O(\max l)$ since $\partial_y D_{xx}z_v=\partial_x D_{xy}z_v$ is bounded in $L^2$. Now only the small average in (X.9) contributes. Interchange the coordinates for the other entry. Together these terms cost at most $C\varepsilon+o(1)$ at the scaled norm level for fixed density bound and allocation.

The remaining normal test uses $D_r\int_{\mathcal P}|D^2 g_v|^2\le1+o(1)$. Indeed the weakly null remainder has complementary energy at most $1+o(1)$ by Hilbert splitting. Its geometric term tends to zero. Localize the relative field with a cutoff equal to one on the strip, integrate its Hessian determinant to zero, and use strong $H^1$ convergence on derivatives of the cutoff. The discarded common bending and membrane energies are nonnegative. Freeze $g_u$ by uniform continuity and use (X.9). Writing $\bar r_B$ for cell means, the squared tensor bound is

$$
 \sum_B\int_B |N m_B T_B|^2 g_u^2
 \le \frac{(\sqrt{\mathcal Q_2}+2\varepsilon)^2}{(1-\theta)^2}
 \sum_B\int_B\frac{\bar r_B^2 g_u^2}{a^2}+o(1).
 \tag{X.12}
$$

Bound the sum by including the omitted cells and use $L^2$ convergence of cell means. Cauchy–Schwarz proves the main residual estimate. On the reserve, the $H^2$ product inequality and X.5 bound the scaled residual norm by $C\sqrt t$, independently of $r,a,j$. Use the squared sum inequality with a fraction of $\gamma$ on the main term and $C(1+1/\gamma)t$ on the reserve, leaving room for template and limit errors. First fix $\theta,\gamma,\delta_0$, then $t$ small, then $R_0$ large enough for the reserve count. Next choose the allocation, then the template accuracy, the compact exclusions and finally $N$.

**Recovery.** Use (X.1) with $(1+\gamma)h+C_0\delta_0$ on the $G=L$ critical set. The constant $C_0$ is fixed large enough to absorb the two errors in (X.11) after normalization. Indeed on zero slices with unit projection $G$ is bounded above and bounded away from zero by compactness and the finite projection normalization. Realize a nearly infimizing strict correction $\eta=\eta_+-b\beta$ at scale $N^{-2}$ by multiplying all existing masses by $1-N^{-2}b(y)$ and adding the positive atoms as longitudinal grids with $\lfloor\sqrt N\rfloor$ sites each. The reserve slack permits this. Before scaling, the correction converges in form norm to its continuous counterpart by compact observations. Its mass converges to $\eta(Y)$.

The square completion (W.9) now uses $N^{-2}$ in place of $N^{-3}$. A violating sequence has bounded unit-projection representatives by coercivity and form convergence, since there is no tilt kernel. Retaining half the coercive term shows convergence along a subsequence to a zero-slice minimizer. Multiplication by $N^2$ in the full square completion gives a strictly positive lower limit by the strict correction and (X.11), a contradiction. Zero projection is stable by coercivity. Thus the scaled upper cost is at most

$$
 \frac{(1+\gamma)\mathcal Q_2}{D_r(1-\theta)^2}
       \max_{\nu\in\mathcal D}\int_{\mathcal P}\frac{r^2p_\nu}{a^2}
       + C_0\delta_0\max_{\nu\in\mathcal D}\nu(U)
 \tag{X.13}
$$

up to arbitrarily small purchase slack. Here $a,r$ depend only on $y$, so longitudinal integration replaces the squared gap by its mean.

### X.7. Common allocation and the power law

For bounded $r$ the infimum over the allocations used in X.5 satisfies

$$
 \inf_a\max_{\nu\in\mathcal D}\int\frac{r^2p_\nu}{a^2}
 =\left[\max_{\nu\in\mathcal D}\int(r^2p_\nu)^{1/3}\right]^3 .
 \tag{X.14}
$$

Hölder gives the lower bound. For the other direction add a constant $s>0$ to every $r^2 p_\nu$ inside the cube root and maximize the integral. Write $w=r^2p_{\nu_s}+s$ at a maximizer, $Z=\int w^{1/3}$. The first variation towards each other measure gives $\int w^{-2/3}(r^2p_\nu+s)\le Z$. Thus $a=w^{1/3}/Z$ bounds every cost by $Z^3$. It is bounded above and away from zero. Its band averages approximate it in $L^1$ with the same bounds, hence approximate all costs uniformly. Send $s$ down to zero using $0\le (v+s)^{1/3}-v^{1/3}\le s^{1/3}$.

Since $r\le\rho$, the right side of (X.14) is at most the expression with $\rho$, finite by integrability on a bounded strip. Use (X.13) in the order of choices just given, and send $\delta_0,\gamma,\theta$ to zero. Together with (X.5) this proves Theorem 5, including the zero case. No rate of approximation of the singular measure by finite rows has been assumed.

Both Theorems 4 and 5 have the same allocation structure. In dimension $d=1$ use counting measure on finitely many rows, with stiffness $b_i$ and normal fraction $p_i$. In dimension $d=2$ use area, with stiffness density $\rho$ and normal fraction $p_\nu$. Denoting these data by $b,p$ and the corresponding measure by $dm$, the optimized factor and count density for a positive leading term are

$$
 \left[\max_\nu\int (b^2p)^{1/(5-d)}\,dm\right]^{5-d},
 \qquad
 \frac{(b^2p_*)^{1/(5-d)}}{\int (b^2p_*)^{1/(5-d)}\,dm}.
 \tag{X.15}
$$

The power of $N$ in the denominator is $4-d$ in these two proved cases. The mechanical prefactors differ because the row budget is integrated over the period and the area density is per unit area. Equation (X.15) does not interpolate to arbitrary fractal dimensions. A purely singular optimum has zero coefficient on the area scale, and need not have finite row support.

**Algebraic check.** Consider two unit-area regions of densities 1 and 8 with equal unit total exposures in each of two test states. Give the states normal fractions $(1,0)$ and $(0,1)$. The common mixture of weights $t,1-t$ maximizes $t^{1/3}+4(1-t)^{1/3}$ at $t=1/9$. The fractions of the count are $1/9,8/9$ and the factor in (X.15) is 81. Equivalently minimize the maximum of $1/\alpha^2$ and $64/(1-\alpha)^2$. Taking both normal fractions as one would give 125. This is an allocation check, with no claim of realization by the reference plates.

## Appendix Y. Recovering the transverse stiffness from admissible fields

### Y.1. Elimination of the design variable

Work at a fixed strict target under Theorem 5. Use the gauges of Appendix V and omit membrane variables when $R=0$. Write $A=B+M-\sigma_\star G$ for the design-independent form and $A(u,v)$ for its polarization. Use $u$ for the complete field and $a_u=\mathcal A s_u$ for averaged slip. The admissible fields belong to the full contact cone with $G=L$. Let $\lambda$ be a finite positive measure of compact support on these fields. Put $W_\lambda=\int W_u\,d\lambda$ and $p_\lambda=\int P_u\,d\lambda$. Then

$$
 K=\max_{\lambda\ge0}\left\{-\int A[u]\,d\lambda(u):
             W_\lambda(y)\le1\quad(y\in Y)\right\}.
 \tag{Y.1}
$$

Indeed integrate stability of a longitudinally uniform optimum against any such measure. Equality is attained by (X.1), since $A[u]=-\int W_u\,d\beta$ on the critical family. For any maximizer and any uniform optimum, both nonnegative terms on the right of

$$
 K+\int A[u]\,d\lambda
 =\int \mathcal Q_{\mu_*,R}[u] \,d\lambda+
   \int(1-W_\lambda)\,d\beta
 \tag{Y.2}
$$

vanish. Thus the maximizing measures are precisely the supporting measures of (X.1). Compact support in field space does not require a finite number of modes or fields. The supremum over finite mixtures is the same by uniform approximation on the compact critical family and rescaling to restore $W_\lambda\le1$. Formula (Y.1) requires no assumed locations, budget or equilibrium multipliers. Solving it can still be demanding.

### Y.2. Recovery of both work channels

Fix one maximizer. For a real polynomial $f(z)$ extend it smoothly with a cutoff equal to one on $Y$ and supported inside the physical overlap. Let $V_u(f)$ be the opposite normal variation of W.2 with this multiplier. It preserves slip and permits either sign at small amplitude. Stationarity gives

$$
 H_\lambda(f):=\int f p_\lambda\,d\beta
       =-\int A(u,V_u(f))\,d\lambda .
 \tag{Y.3}
$$

This alone cannot see stiffness at a zero of $p_\lambda$. For shear, change the two membrane fields by $\pm b_u/2$ with no change in bending. Denote the variation by $Z(b_u)$. Both signs are admissible and the relative translation is retained. Hence

$$
 -A(u,Z(b_u))=\int_Y
 \langle a_u^T R\,\mathcal A b_u\rangle_x\,d\beta .
 \tag{Y.4}
$$

We construct $b_{u,j}$ with $\mathcal A b_{u,j}\to f a_u$ uniformly for the fields in the support of $\lambda$. First apply angular Fejér means to $a_u$. The Fourier coefficient at $m$ vanishes if $\ell_m=\sin(mqh)/(mqh)$ vanishes, with $\ell_0=1$. Multiplication by $f$ preserves these zeros. Approximate each remaining transverse coefficient of the product by Bernstein polynomials on $Y$, preserving conjugacy. These two approximations converge uniformly in successive limits by joint continuity on a compact set. Divide each retained coefficient by its nonzero $\ell_m$. The remaining transverse averaging map on polynomials is triangular with unit diagonal, since

$$
 \frac1{2c}\int_{-c}^c(y+s)^i\,ds
 =\sum_{0\le 2l\le i}{i\choose 2l}
       \frac{c^{2l}y^{i-2l}}{2l+1}.
 \tag{Y.5}
$$

Back substitution gives a polynomial preimage. Use it throughout the overlap and extend to the sheets. The positive clearance $c<\epsilon$ ensures that the same polynomial is averaged throughout $Y$. Each finite construction is an admissible periodic membrane perturbation, continuous in the field. Its variation changes only membrane energy and slip work. In particular, no derivative of the contact reaction is needed. Uniform boundedness of its inverse norm as the degree increases is unnecessary. Take the limit on the work side of (Y.4). On the support of $\beta$, $W_\lambda=1$, so

$$
 \boxed{\int f\,d\beta=H_\lambda(f)
       -\lim_j\int A(u,Z(b_{u,j}))\,d\lambda.}
 \tag{Y.6}
$$

For $R=0$ the last term is absent. No point values of membrane displacement or of plate slope enter the proof. A general smoothing operator need not permit this construction.

The right side is the same for every uniform optimum at this fixed maximizer. Polynomial density determines the measure on the compact interval. Averaging a nonuniform optimum by longitudinal translations preserves feasibility, mass and its transverse marginal. This proves marginal uniqueness for all optima. It makes no assertion of longitudinal uniqueness. Reflection invariance now implies symmetry of the marginal. Scaling the lengths by $b$ in (2a) gives (15k). For (15l), $D_x$ is four times $e^2q^2$ times the product of the two positive averaged shapes. The stated numerical intercepts and slopes follow by interval evaluation of (4) and (15a).

### Y.3. Row recovery and exclusion with finite accuracy

The first test in (15m) integrates the nonnegative polynomial $z(1-z)$, whose only zeros are the cuts. Symmetry and $K>0$ give equal masses there. For the second test the matrix is the Gram matrix of $1,z,\ldots,z^j$. A null vector gives a nonzero polynomial vanishing on the support. Conversely the polynomial with the occupied levels as roots gives a null vector. At the first zero determinant the monic null polynomial therefore recovers all the levels. Solve the Vandermonde equations with moments of orders zero through $j-1$ for $\beta$ and $H_\lambda$ separately. The second vector of masses divided by the first gives the normal shares for this maximizer. Retain the common maximization in (15f).

There is also a finite error test. Let $\lambda$ now be any feasible finite mixture in (Y.1) and $U$ any verified upper cost. Set $D=U+\int A[u]\,d\lambda$. Choose a finite membrane approximation with $\sup_{u,x,y}|\mathcal A b_u-f a_u|_R\le\delta$ on these fields and write $V_u=V_u(f)+Z(b_u)$. Let $C$ bound $\int \mathcal Q_{\mu_*,R}[V_u]\,d\lambda$ from above. One may use $\int (B[V_u]+M[V_u]+U\max_Y W_{V_u})\,d\lambda$. For $0<\tau\|f_{\rm ext}\|_\infty\le1$, where the extension includes the cutoff, one has

$$
 \left|\int f\,d\beta+\int A(u,V_u)\,d\lambda\right|
 \le \|f\|_\infty D+U\delta\sqrt{\lambda(\mathcal K_L)}
 +\frac{D}{2\tau}+\frac{\tau C}{2}.
 \tag{Y.7}
$$

Here $\mathcal K_L$ denotes the normalized cone. For a zero multiplier the claim is trivial with zero variations. Indeed (Y.2) bounds each nonnegative term by $D$. Test $u\pm\tau V_u$, integrate and divide the quadratic expansion by $2\tau$. The slip error uses Cauchy–Schwarz and $W_\lambda\le1$. Replacing the mixed exposure by one costs at most $\|f\|_\infty D$. This proves (Y.7). A strictly positive lower bound with $f=z(1-z)$ excludes the extreme pair. A verified positive definite Gram matrix excludes every design on at most $j$ levels at optimum. Neither test relies on declaring a small computed determinant zero.

**A sequence using only the input problem.** One can recover moments without knowing an exact maximizer. Enumerate an energy-dense countable family of admissible normalized fields. For instance approximate the periodic fields by smooth trigonometric and transverse polynomials, repair the gap by a vanishing constant using uniform convergence, and renormalize. Rational coefficients before repair and normalization suffice. On the first $n$ fields maximize (Y.1), discarding terms with $A[u]\ge0$. Each retained field has positive work somewhere by strict feasibility. Its allowed mass is therefore bounded, and a finite maximizer exists. The constraint is polynomial in the transverse coordinate for these fields, including the translated rectangle integrals. The values increase to $K$ by the finite-mixture approximation in Y.1 and continuity. This is a hierarchy of field problems with no purchase coordinates.

For its maximizing mixtures $\lambda_n$, the masses are uniformly bounded by testing a strict competitor as in (W.1). More precisely if its cost is $K^+$ at stress $\sigma_\star+\Delta$, the bound is $K^+/(L\Delta)$. The integral of the squared energy-space norm in the chosen gauge is bounded uniformly as well. Indeed $A[u]<0$ bounds bending and membrane energies individually at fixed normalization. Work at one fixed permitted level, integrated against the mixture, is at most one. The affine and translation bounds of W.1 then give the assertion.

Use the same linear approximation in Y.2 on the unit ball of that space. Compactness of the observation gives uniform error $\delta_j\to0$, choosing the transverse degree after the angular order. For each fixed $j$ the variation has bounded operator norm, so the quadratic bounds in (Y.7) stay finite uniformly in $n$. The integrated slip error is bounded by $K\delta_j(\int\|u\|^2\,d\lambda_n)^{1/2}$ by Cauchy–Schwarz. In the proof of (Y.7) take $U=K$ for convergence only. First let $n$ tend to infinity, then let $\tau$ decrease to zero and finally increase $j$. Thus the limsup and liminf in $n$ of the negative polarized free work both approach the same moment as $j$ increases. No rate or known upper price is required for this limit. A certified finite error bound still needs a verified upper cost. The recovered stiffness moments are unique. One maximizing sequence alone need not maximize the normal contribution in (15o).

### Y.4. A decreasing area test

For any two finite nonnegative measures on the unit interval, the limit in (15n) equals

$$
 J(B,H)=\int_0^1 (B'_a H'_a)^{1/3}\,dz ,
 \tag{Y.8}
$$

where the primes denote densities of the absolutely continuous parts. To see monotonicity, mix the binomial distribution of $n$ trials against each of $B,H,dz$. The last mixture is uniform on $0,\ldots,n$. From $n+1$ trials discard one uniformly chosen trial. This same stochastic map acts on all three vectors. Hölder at each output and summation show that discarding a trial increases or preserves the sum of cube roots of the triple products.

For the limit, let $\gamma=B+H+dz$ and let $b_1,b_2,b_3$ be the three Radon–Nikodym derivatives. If $\gamma$ is normalized to a probability for sampling, draw $z$ from it and then $k$ from the binomial law at $z$. The sum in (15n) is $\gamma([0,1])$ times the expectation of the geometric mean of the three conditional means of $b_i$ given $k$. Each conditional mean converges in mean absolute error to $b_i(z)$. For continuous functions this follows by comparison with the estimator evaluated at $k/n$ and the variance bound $1/(4n)$. Approximate bounded measurable functions in $L^1(\gamma)$ by continuous ones and use contraction of conditional expectation. The geometric mean is uniformly continuous on the unit cube. On the singular part the density of Lebesgue measure relative to $\gamma$ vanishes almost everywhere, giving (Y.8).

For the pushforward of $\beta$ the density is $Lw\rho$ and for $H_\nu$ it is $Lw\rho p_\nu$. Hence $I(\nu)=(Lw)^{1/3}J(\beta,H_\nu)$, which gives (15o). The finite sums decrease uniformly over the compact set of maximizers in (Y.1) by Dini's theorem, since $p_\nu$ varies continuously in the uniform norm and (Y.8) is continuous there. Thus one may also maximize each finite sum before taking its limit. This gives descending upper estimates for the coefficient, without a uniform finite termination rule for testing zero.

For example an equal pair of total mass $K$ at the endpoints gives $(2K^2/(n+1))^{1/3}$ for $B=H=\beta$ and $n\ge1$, whereas a uniform distribution gives $K^{2/3}$ at every order. Both have mean coordinate $1/2$. An infinite singular distribution can have all Gram determinants positive and still give zero in (Y.8). The two tests are complementary.

**Why finite moments do not generally certify area.** A uniform probability and three atoms at $0,1/2,1$ with weights $1/6,2/3,1/6$ agree on degrees zero through three. More generally, for any fixed degree $m$, the normalized vector of moments of degrees one through $m$ lies in the convex hull of the compact curve $(z,\ldots,z^m)$. It therefore has a representation on at most $m+1$ levels. This obstruction concerns unrestricted positive measures. Additional plate equations can exclude a moment-matching rule. It would be incorrect to identify area from full rank at a finite order alone.

## Appendix Z. Testing prescribed rows by redistribution

### Z.1. A scalar constraint on the layout

Use the contact cone, gauges and fixed footprint of Appendix Y. Translation averaging preserves the fraction constraint. Write a uniform transverse design as a budget times a probability $q$ on $Y$. The allowed probabilities are exactly $(1-t)q_S+tq_Y$, with $q_S$ supported on $S$ and $q_Y$ arbitrary. Indeed one can extract mass $1-t$ proportionally from the restriction to $S$ when $t<1$. This gives a compact convex set in the weak topology. No change is made to the physical contact domain.

Fields with $G=0$ or $A[u]\ge0$ impose no restriction. For the rest homogeneity and stability give

$$
 H_S(t)=\max_q\inf_{u:\ d_u>0}\int_Y (W_u/d_u)\,dq .
 \tag{Z.1}
$$

The maximum exists by upper semicontinuity. The family of fields is nonempty above free buckling. A zero value means no finite budget suffices. For a finite list of fields the maximum of the minimum equals the minimum over mixtures of the maximum. Indeed the compact convex set of attainable work vectors is disjoint from the open orthant strictly above the game value in all entries. A separating normal is nonnegative and can be normalized to sum to one. It supplies the required mixture. If a number exceeds (Z.1), the closed constraints demanding at least that number have empty intersection. Compactness gives a finite subfamily with empty intersection. Taking the number down to (Z.1) proves the same infimum formula for the full family. Maximizing each mixture over the two independent probabilities gives (15p). In particular even when the cuts cannot stabilize the target, $H_S(t)\ge t/K$.

Each line ends at $b_F\ge1/K$. The envelope reaches $1/K$ precisely when every line has reached that level. Horizontal lines impose no restriction. Solving the other affine inequalities gives the supremum in (15p). At equality the maximizing probability in (Z.1) yields an unrestricted optimum, whose marginal must be $\beta$ by Theorem 6. Conversely $\beta/K$ attains equality as soon as it is permitted. This establishes the mass identity including both endpoints.

**Finite exclusion.** If $U\ge K$ is a proven feasible cost, every mixture obeys $b_F\ge1/U$. When $a_F<1/U$ the positive fraction bound in (15p) decreases as either maximum increases with the other fixed. Upper enclosures of both maxima therefore suffice, provided the first stays below $1/U$. For polynomial trial fields one can bound the maxima by endpoints and stationary points. Admissibility on the whole overlap and the upper cost must be verified separately. A finite list of trial fields alone generally gives only a lower cost bound.

### Z.2. The right derivative for the two cuts

Write $q_c$ for equal cut weights. Symmetry and concavity in $q$ make this a maximizing choice at zero. Write $C_u=\int W_u\,dq_c$. A strict pair competitor of cost $K^+$ at increment $\Delta>0$ above target can be symmetrized, so $K^+C_u\ge d_u+\Delta L$. On $\mathcal U_c$ one has $d_u=K_c C_u>0$. By W.1 the family is compact. The minimum in (15q) exists by joint continuity and compactness, and $\Gamma\ge1$ by cut averaging. Symmetrizing a minimizing mixture cannot increase its maximum and gives equal values at the cuts. Testing this mixture in (Z.1) yields

$$
 K_c H_S(t)\le 1+t(\Gamma-1).
 \tag{Z.2}
$$

Indeed on the critical family $K_c W_u/d_u=W_u/C_u$. General mixtures here are uniform limits of finite mixtures in their work functions.

There exists a probability $q_1$ on $Y$ for which every critical field has $\int W_u\,dq_1\ge\Gamma C_u$. Apply the finite separation and compactness argument of Z.1 to the continuous functions $W_u/C_u$ on the critical family. Symmetrize $q_1$ if desired. Take $q_t=(1-t)q_c+tq_1$. Choose fields within $t^2$ of the infimum of $K_c\int W_u\,dq_t/d_u$ at this choice. By (Z.2) and stability,

$$
 1\le K_c C_u/d_u\le
 \frac{1+t(\Gamma-1)+t^2}{1-t}.
 \tag{Z.3}
$$

Since $d_u\le\sigma_\star L$, their pair energies $K_c C_u-d_u$ tend to zero. W.1 gives subsequential strong convergence along any sequence tending to zero, with critical limit and positive limiting deficit. The liminf of $K_c\int W_u\,dq_1/d_u$ is therefore at least $\Gamma$. Substitution into the work of $q_t$ gives the reverse first-order bound. Invert to obtain (15q). If $\Gamma=1$, (Z.2) forces equality throughout. If $\Gamma>1$, every sufficiently small positive allowance strictly reduces cost. This argument does not require differentiating the contact pressure.

**Bounds from the pair alone.** For any trial probability on the critical family let $B$ be an upper bound on the maximum in (15q). Equation (Z.2) gives $K_c/B\le K\le K_c$. If $B=1$, the equal pair is optimal over the strip. Conversely a distribution $q_1$ with a verified lower bound strictly above one on $\int W_u\,dq_1/C_u$ for every critical field excludes the pair. For a single orbit reflection averaging minimizes the maximum by convexity and invariance. When $R=0$, all these tests use only the mean squared opening. With fixed positive $R$ they use the same averaged slip as (2a), including the relative membrane translation.

### Z.3. Recovering the three mass fractions

The supremum of the mass on finite sets equals the sum of the atomic masses by countable additivity. For unions in (15r) the absolutely continuous contribution tends uniformly to zero by absolute continuity of the integral. The singular part is carried by a null set. For any positive tolerance choose a compact subset of that set missing less singular mass than the tolerance. Cover it by open intervals of total length below $\ell$, take a finite subcover, close the intervals and intersect with $Y$. Their union retains the chosen mass. This proves the second equality in (15r), since $d\beta_a=L\rho\,dy$. The difference of the two fractions is nonnegative. A zero first fraction permits countably many atoms. Finiteness requires attainment at a finite set or the rank test (15m).

**Two algebraic checks.** Let $z$ run from zero to one and put $v=4z(1-z)$. In reciprocal stiffness units take two normalized work functions $1+2v$ and $2-v$. With a cut allowance relaxed by $t$, the mean of $v$ ranges from zero to $t$. Equalizing the works at mean $1/3$ gives $H_S(t)=\min(1+2t,5/3)$, $\Gamma=3$ and $t_S=1/3$. For the second check take $1+v$ and $1-v/2$. Both are critical at the cuts. Weighting the first by $1/3$ makes the mixture constant, so $\Gamma=1$ despite the first field's interior peak. These finite games verify the optimization steps only. They are not solutions of the plate equations.

### Z.4. Placement without a mode-selection inequality

**Free work.** Retain the gauges of V.1 and set $\lambda=1$. Use $\rho$ as in (5), $\xi=2y/o-1$ and $\Sigma(y)=\phi(y+b/2-o)+\phi(y-b/2)$ with $b$ the sheet width. Write the affine gap as $H+T\xi$. The relative membrane translation minimizes at zero on the free waves by longitudinal averaging. The minimum $E_*$ is the minimum of

$$
 H^2+\rho^2T^2+(A_1-\Delta_0^2)(1-x)+B_1 x
 \quad\text{subject to}\quad H+T\xi\ge |F(y)a+\Sigma(y)b'|
 \quad(0\le y\le o).
 \tag{Z.4}
$$

Here $x=|b'|^2$, $|a|^2=1-x$. The norms on the right account for all longitudinal phases. The work is positive since both $\Delta_\epsilon$ and $\Sigma_\epsilon$ are positive. All minimizers exist by compactness of the amplitude sphere and coercivity in $H,T$.

For a scalar representation use $a\cdot b'=s\sqrt{x(1-x)}$ with $-1\le s\le1$. Minimize over $x,s,T$ after replacing $H$ by $\max_y(|Fa+\Sigma b'|-T\xi)$, which is nonnegative by the midpoint constraint. One may restrict $|T|\le\sqrt{A_1}/\rho$ by the equal-wave trial. For fixed $x,s,T$ put $J=F^2(1-x)+2F\Sigma s\sqrt{x(1-x)}+\Sigma^2 x$. Test both endpoints, zeros of $J$, and positive points satisfying $J'=4T\sqrt J/o$. The latter follow from $(J')^2=16T^2J/o^2$ with the sign checked. These analytic equations have finitely many roots on the closed overlap. Indeed the largest exponential rate in the vector $Fa+\Sigma b'$ has a nonzero coefficient in at least one direction at plus or minus infinity, by the even and odd hyperbolic expansions and $o<b$. Thus $J$ is neither identically zero nor quadratic, which also excludes the squared derivative identity. This leaves a compact minimization in three real variables, without a plate solve. It is a variational representation in the middle range.

**Sharp thresholds.** Put $h=\Delta_0\sqrt{1-x}$ and $j=\Sigma_0\sqrt{x}$. Squaring the two endpoint constraints and adding gives $H^2+T^2\ge h^2+j^2$. The triangle inequality gives $H\ge\max(h,j)$. Consequently

$$
 H^2+\rho^2T^2\ge
 \max(h^2+\rho^2j^2,j^2+\rho^2h^2).
 \tag{Z.5}
$$

The corresponding lower bound in (Z.4) is the maximum of two lines
$A_1+(D_--D)x$ and $B_1+\Sigma_0^2+(D-D_+)(1-x)$.
At zero the first line is attained with $H=\Delta_0,T=0$, and at one the second is attained with $H=\Sigma_0,T=0$. The latter follows from strict convexity and equal endpoint values of $\Sigma$.

The lines are also attainable in one-sided neighborhoods of their respective endpoints. Choose parallel amplitudes pointing in the same direction. Near zero take $(H,T)=(h,j)$, and near one take $(H,T)=(j,h)$. These choices interpolate the absolute wave amplitudes at both ends. At zero the slack $\Delta_0-|F|$ is strictly positive inside and increases strictly inwards at both ends because $F'>0$. At one the slack $\Sigma_0-\Sigma$ has the same properties by the positive even hyperbolic expansion. In fixed small end intervals the wave stays away from zero and the inward slack derivatives stay positive under these perturbations. On the remaining compact interval uniform convergence suffices. Thus the interpolants satisfy the full constraint. The slopes of the two lines prove (15u) including the assertions at equality. Extrapolating their intersection through the intermediate range would require a further contact check.

**Passage to positive budget.** Let $k$ be the total budget of the uniform pair. The spectral gap and the two trace bounds in V.1 apply independently of amplitude selection. Compare with a minimizer of (Z.4) to get stable norm $O(\sqrt k)$ and bounded affine and translation coordinates. Deleting the stable part, repairing contact by a constant and renormalizing as in V.1 gives stable norm $O(k)$, hence minimum stress $\sigma_0+kE_*/L+O(k^2)$. Every sequence of normalized pair minimizers as $k\downarrow0$ has a subsequence converging in energy to a minimizer of (Z.4), with zero relative membrane translation. Their pair work tends to $E_*>0$. Concavity and comparison at two budgets as in V.1 give local strict increase, strict feasibility on the cuts and the inverse in (15u).

**Why the cuts survive.** For any pair minimizer take the arithmetic mean of its exposure and the reflected exposure. Reflection here includes the sheet transformation of V.1, which preserves the cone. Along each convergent subsequence the mean tends in $C^1(Y)$ to

$$
 \begin{aligned}
 \Psi(y)={}&H^2+T^2\xi^2+
 \tfrac12[(1-x)F^2+x\Sigma^2]\\
 &+\tfrac{e^2r_x q^2}{2}
 [(1-x)\bar\Sigma^2+x\bar F^2]\\
 &+\tfrac{e^2r_y}{2}
 [(1-x)(\bar\Sigma')^2+x(\bar F')^2].
 \end{aligned}\tag{Z.6}
$$

The bars have the meaning of (15a). To justify this convergence, the constant opening test bounds the contact mass by $O(k)$ as in V.2. Opposite bending variations cancel slip, and the free limit solves the interior gap equation even for mixed waves. The local biharmonic estimate of V.2 then gives convergence of the gap and its first derivatives on the permitted strip. Rectangle averaging gives the same conclusion for slip. These arguments need no uniqueness of the limiting orbit or strictly positive gap on the rows.

About the midpoint $F$ is a positive sum of odd hyperbolic sines and $\Sigma$ a positive sum of even hyperbolic cosines. The averaging factors are positive. Every square in (Z.6) is nondecreasing with distance from the midpoint. The normal wave term is strictly increasing with positive outward derivative at the cuts for every $x$. Hence the reflected mean has strict maxima only at the two cuts for all sufficiently small positive budgets. Otherwise a contradicting sequence would have a convergent subsequence with a strict interior deficit and nonzero end slopes, which persist by $C^1$ convergence.

For every critical field $u$, its reflected pair has common cut average $C_u$. Equal probabilities on these two fields give $\Gamma=1$ in (15q). This proves global optimality. The strict deficit forces every optimum onto the cuts by testing all translations. Every translate of both fields is then critical for every optimum, since the mean excess vanishes and the individual excesses are continuous and nonnegative.

For uniqueness one needs opening on a patch, not on an entire row. In the free limit the mean normal work on the pair is at least $\min(\Delta_\epsilon^2,\Sigma_\epsilon^2)/2>0$. The same positivity holds at small budget. Reflection and longitudinal translation therefore supply a common critical field with strictly positive gap near any prescribed point of either cut. Subtract the two polarized equilibrium identities for that field, using smooth opposite bending variations compactly supported on the patch. Both signs are admissible and slip is unchanged. The difference of the two design measures multiplied by the positive gap vanishes there. A finite cover proves equality of the designs.

**Count coefficient.** In (15f) any supporting measure satisfies $\int C_u\,d\nu=1$. Its mean normal share over the cuts is bounded by $\chi_c$ using the probability $C_u\,d\nu$. Concavity of the fourth root bounds the sum by $2\sqrt{K/2}\,\chi_c^{1/4}$. For a maximizing field in (15s) take equal masses $1/(2C_u)$ on it and its reflection. The exposure inequality just proved makes this measure admissible on the whole strip, with both shares equal to $\chi_c$. This proves (15s) and the count split by (15g). On the two strict pure branches, respectively, the limits of $\chi_c$ as $d\downarrow0$ are

$$
 \frac{\Delta_0^2+\Delta_\epsilon^2/2}{A_1},
 \qquad
 \frac{\Sigma_0^2+\Sigma_\epsilon^2/2}{B_1+\Sigma_0^2}.
 \tag{Z.7}
$$

Here the count limit precedes the onset limit. At zero shear both fractions reduce to one.

### Z.5. Cancelling shear and testing a layout at finite load

The admissible periodic membrane pair $v^c=(e\nabla w_1,-e\nabla w_2)$ cancels slip pointwise in the weak-field sense before averaging. Its strains are signed Hessians times $e$. Substitution in (2a) gives

$$
 M[v^c]=\frac{Et e^2}{1-\nu^2}
 \sum_i\int_{\Omega_i}\left[(1-\nu)|\nabla^2 w_i|^2+
 \nu(\Delta w_i)^2\right]=\kappa B[u].
 \tag{Z.8}
$$

Free longitudinal edges impose no essential trace on this trial. The contact condition involves only $u$. Testing stability with this choice gives normal-only stability after division of both stress and budget by $1+\kappa$. Nonnegative shear and membrane energy give the other bound in (15w). This also bounds the critical stress for a given design $\mu$ between its scalar value and $1+\kappa$ times the scalar value at $\mu/(1+\kappa)$.

For (15x) use $\alpha v^c$ and optimize the constant relative translation. The two added energies sum to $\alpha^2 J+(1-\alpha)^2kT$. Minimization over $\alpha$ proves (15x). The bound concerns the minimum over membrane fields for a given transverse field. For $d_u>0$ and $P,T,J>0$ write $b_0=J(P+T)-d_uT$. Monotonicity gives

$$
 k\ge\frac{\sqrt{b_0^2+4PTd_uJ}-b_0}{2PT}.
 \tag{Z.9}
$$

If $TJ=0$ require $kP\ge d_u$. If $P=0$ and $TJ>0$, a finite budget requires $J>d_u$ and $k\ge d_uJ/[T(J-d_u)]$. For the reflected cuts with diagonal shear, use equal weights by symmetry. A strict lower bound exceeding a feasible strip price excludes all layouts on the two cuts by translation and reflection averaging. The argument also applies to a specified nonsymmetric layout using its actual weights.

**A strict example for every fixed positive diagonal shear matrix.** Use the trial and the trimmed competitor of (E7) and (E8) in the edge-clearance supplement, with $o=20$ mm, $\sigma=1.514995$ MPa and $0<\epsilon\le10^{-67}$ mm. Choose any fixed footprint satisfying (2a) for the chosen clearance. In the archived dimensional normalization $d_u>0.00005765$, $G[u]<10.426$, hence $B[u]<15.8$. For $0<e/t\le1/2000$ we have $J\le0.0000474$. Thus even complete cancellation costs less than the deficit and the remaining deficit exceeds $10^{-5}$. The mean normal work of the equal pair is at most $3(10^{-6})^2\epsilon^2/4$ by (E7). Consequently the necessary budget exceeds $10^7/\epsilon^2$ in N/mm with lengths in mm. The same scalar strip competitor remains feasible with shear and costs less than $2.425\times10^{57}Lo$ in these units. This proves strict loss for the pair with positive transfer offset, irrespective of the magnitude of the fixed shear ratios. These extreme clearance and offset conditions are mathematical examples only. They do not test the practical clearances or the offset $e=t/2$.

### Z.6. A certified series for the mixed free wave

**Equality check.** In the strict middle range the maximum of the two lines in Z.4 has a unique minimum at $x_0$. Equality there forces $H=T$ or $H=-T$ with $H=\Delta_0\sqrt{1-x_0}=\Sigma_0\sqrt{x_0}$ by equality in (Z.5) and $0<\rho<1$. One endpoint opening vanishes, forcing collinear wave amplitudes. After reflection the zero is at $y=0$ and the two amplitudes are parallel. Dividing the contact constraint by $H$ gives (15y), which also suffices by construction.

Put $a_0=b/2$, $A=\phi(a_0)$, $B_0=\phi(a_0-o)$, $P(y)=\phi(a_0-o+y)$ and $Q(y)=\phi(a_0-y)$. The left side in (15y) equals $2|AP-B_0Q|/(A^2-B_0^2)$. One necessary endpoint test is

$$
 A^2-B_0^2-o[A\phi'(a_0-o)+B_0\phi'(a_0)]\ge0.
 \tag{Z.10}
$$

The two enclosures in the normalization of (3) are $[-0.0034184784,-0.0034184783]$ and $[-0.0233593900,-0.0233593899]$ in Table 1 order. Either negative sign rules out equality by a one-sided derivative. A nonnegative sign alone need not decide the full constraint. For the exact test evaluate both signed differences $y(A^2-B_0^2)/o\pm(AP-B_0Q)$ at endpoints and all interior derivative zeros. The derivative equations are analytic and nonidentical by the hyperbolic expansion, so this test has finitely many candidates.

**Finite expression.** Remove the common longitudinal phase by writing $a=(\cos\theta,0)$, $b'=\sin\theta(\cos\omega,\sin\omega)$, with $0\le\theta\le\pi/2$ and $0\le\omega\le\pi$. Only their inner products enter. Put $p=A_1-\Delta_0^2$, $q_b=B_1$ and $m=p\cos^2\theta+q_b\sin^2\theta$. For integer $n\ge1$ use the grids $\theta_i=i\pi/(2n)$, $\omega_j=j\pi/n$, $y_l=lo/n$, all indices from zero to $n$. At each angular pair take $r_l=|F(y_l)a+\Sigma(y_l)b'|$, $\xi_l=2l/n-1$, $z_l=(1,\xi_l/\rho)$. The lowest squared norm of $v=(H,\rho T)$ satisfying $z_l\cdot v\ge r_l$ at the grid points is computed as follows.

Include zero, the projections $r_l z_l/|z_l|^2$, and every intersection of two distinct boundary lines $z_l\cdot v=r_l$.
Discard candidates violating any inequality and take the least squared norm of the rest.

Indeed the feasible polygon contains a constant majorant. Its nearest point to zero is zero, an orthogonal projection onto an edge, or a vertex. Distinct lines have distinct slopes because $\rho>0$. Denote the minimum of this squared norm plus $m$ over the angular grid by $V_n$.

**Error without a contact-set hypothesis.** Define

$$
 \begin{aligned}
 S&=\sqrt{\Delta_0^2+\Sigma_0^2},\qquad
 \delta_n=(S+2\Sigma_0)\pi/(4n),\\
 \eta_n&=2\sqrt{A_1}\delta_n+\delta_n^2+
 |q_b-p|\pi/(4n),\\
 \lambda_n&=\frac{2o^2\phi''(b/2)}{8n^2},\\
 L_n&=\max\{E_{\rm low},V_n-\eta_n\},\qquad
 C_n=\eta_n+2\sqrt{A_1}\lambda_n+\lambda_n^2 .
 \end{aligned}\tag{Z.11}
$$

Here $E_{\rm low}$ is the minimum of the maximum of the two lines in Z.4, obtained by testing $0,x_0,1$. For a true minimizer, $0\le H\le\sqrt{A_1}$ by the equal-wave trial. Rounding its angles to the nearest grid changes the wave vector by at most $\delta_n$ since its two partial derivatives have norms bounded by $S,\Sigma_0$. The change of $m$ is at most $|q_b-p|\pi/(4n)$. Raising $H$ by $\delta_n$ yields a grid competitor and proves $V_n\le E_*+\eta_n$.

In the other direction the grid minimizer also has $0\le H\le\sqrt{A_1}$ by the endpoints and the same trial. The vector $Fa+\Sigma b'$ equals $P(a+b')+Q(b'-a)$. Its second derivative has norm at most $2\phi''(b/2)$ by the parallelogram identity and the positive hyperbolic expansion. Linear interpolation on a cell has error at most the squared cell length times this bound divided by eight, by integrating the Dirichlet kernel for the second derivative. The norm of the interpolated vector is bounded by the interpolated affine opening by convexity. Hence increasing $H$ by the interpolation error restores contact everywhere, even at zeros of the wave. It follows that $E_*\le V_n+2\sqrt{A_1}\lambda_n+\lambda_n^2$. This proves (15z) with absolute convergence by the dyadic error bound. No monotonicity of the raw $L_n$ is required.

### Z.7. Exchange of the two stiffness budgets

Write $A=B+M-\sigma_\star G$, $P=g^2$ and $T=|\mathcal A s|_{R_0}^2$ locally. Stability at ratio $r$ means $A+\int(P+rT)\,d\mu\ge0$ on the full cone. All observations are continuous functions of the site for a fixed field. The admissible measures in either class with bounded mass form a weakly compact set, by padding with zero weights for a count limit.

**Scaling.** Increasing $r$ to $s$ preserves feasibility. A design feasible at $s$ becomes feasible at $r$ after multiplication by $s/r$. These operations prove the inequalities in (15aa). A shear-only design divided by $r$ is feasible at $r$. Hence $rK_{\mathcal C}(r)$ increases weakly to a limit at most $J_{\mathcal C}$. If that limit is finite, along any sequence tending to infinity the scaled optimal measures $r\mu_r$ have a weakly convergent subsequence. Normal work vanishes on each fixed field and the limit buys feasible shear-only work. This proves equality even if the original shear-only infimum was not assumed attainable. It also shows that every such limit is shear-only optimal.

**Exact prices from finite field constraints.** Extend the dense repaired fields of Supplementary Note 1 by both periodic polynomial membrane fields with rational coefficients in dimensionless variables. Use growing finite lists exhausting this family. No normalization is necessary. For either observation $W=P+rT$ or $W=T$, let $a_m$ be the minimum mass satisfying the first $m$ inequalities
$\int W_i\,d\mu\ge -A_i$. With a count limit use $N$ sites including zero weights. Without one, at most $m+1$ sites suffice for these inequalities. Indeed the vector of works per unit mass lies in the convex hull of a compact subset of $\mathbb R^m$, and a linear dependence of augmented vectors eliminates excess sites. Zero mass is handled separately.

A site is described by its transverse coordinate and two coordinates on the unit circle. For the trial polynomials the translated rectangle means are polynomial in those variables, with the fixed Fourier averaging factors included in the coefficient field. Finite minima thus use real polynomial elimination as in Note 1, with exact input constants. A finite infimum is attained by bounded-mass compactness. For finite price $C$ the exact representation is

$$
 C=a_1+\sum_{m=1}^{\infty}(a_{m+1}-a_m).
 \tag{Z.12}
$$

Indeed the sequence increases weakly. If bounded, a subsequential weak limit satisfies every listed constraint and therefore every constraint by energy density, continuity and the vanishing contact repair. If unbounded, or a finite problem is infeasible, the price is infinite. This is a series of lower approximations. No rate, elementary expression for its sum or finite equality test is implied. It requires neither a chosen active set nor a spectral truncation assumed exact.

**The limit with unrestricted placement.** Every feasible measure is feasible on $\mathcal L$ with normal work alone. Conversely choose an optimal normal measure on $\mathcal L$, which exists by compactness and strict feasibility. Mix it with a small fraction $\gamma>0$ of the higher-stress design. On $\mathcal L$ at $G=1$ the resulting margin is at least $\gamma\Delta$ for the positive stress increment $\Delta$. Add an arbitrarily small fixed positive mass with full support. The resulting measure stabilizes the target for all sufficiently large $r$.

To prove the last assertion, otherwise take violating fields with $G=1$ along $r\to\infty$. Bending, membrane and normal work are bounded and the integrated squared slip tends to zero. In the gauges of V.1 the nonaffine bending and mean-free membrane terms are bounded by plate coercivity and Korn's inequality. The constant relative translation is bounded by the slip observation. The remaining affine gap is bounded below on the overlap by nonpenetration and the bounded nonaffine trace. Its mean against the added mass is bounded above by normal work, which controls both coefficients since the barycenter is strictly interior. The compact observations of W.1 therefore converge uniformly along a subsequence. The limit has $G=1$ and belongs to $\mathcal L$ by full support. Lower semicontinuity gives nonpositive normal-plus-elastic target work, contradicting the margin. Fields with $G=0$ are automatically stable. Send the added mass and then $\gamma$ to zero. This proves the limit in (15ac). On $\mathcal L$ a negative free target work forces positive normal mass by bounding the gap on that field. If there is no negative work, zero mass suffices.

**Shear alone.** For $\sigma_\star<\sigma_s$, use growing multiples of a fixed probability with full support to buy shear work. The same contradiction applies without normal work after resetting the relative affine gap to a sufficiently large bounded constant. This is possible because opposite affine changes of the sheets preserve their sum, bending and $G$. The bounded nonaffine part then satisfies contact after this repair. For $\sigma_\star>\sigma_s$ a violating field in $\mathcal L$ is invisible to every shear purchase. At equality a penalty can approach a constrained eigenvalue without attaining it. If a minimizing field of (15ab) exists and its transverse part is not a free eigenfield at $\sigma_s$, no finite shear-only price can attain equality. Indeed contact can be repaired by a constant for every transverse trial, so the shear-only form is nonnegative on the full linear space. Its polarization at a zero vanishes against all tests, and the zero slip removes the connector term.

### Z.8. Counting independent shear observations

A constant relative opening restores contact without changing $B,G,M$ or slip. Thus the shear-only problem has the same value with or without the gap inequality. At $N$ sites, two components of constant relative membrane translation remove the common observed vector. For any real $m$-dimensional transverse subspace on which $B-\sigma_\star G$ is negative definite, the remaining differences of averaged slopes define a map to $\mathbb R^{2(N-1)}$. If $m>2(N-1)$ a nonzero vector in the kernel violates stability after translation and contact repair. Consequently for a finite shear-only price one needs

$$
 N\ge 1+\lceil m/2\rceil .
 \tag{Z.13}
$$

For a matrix of rank one the analogous difference count is $N-1$ using its observed component. This is a necessary rank bound. The actual map may lose rank even above the bound.

**Two sites.** The two free sheet waves with both longitudinal phases span a real four-dimensional space at $\sigma_0$. For at most two sites choose an invisible vector as above with $G=L$. In the notation of V.1 its oscillatory gap has magnitude bounded by $\sqrt{F^2+\Sigma^2}\le\sqrt{\Delta_0^2+\Sigma_0^2}$. More precisely one can choose the relative affine opening by a constant equal to this last bound. This gives $g^2\le4(\Delta_0^2+\Sigma_0^2)$ pointwise. Testing stability proves (15ad) with this bound. The estimate is uniform in the locations, weights and shear ratio.

**Three sites.** Write $f_i=\bar\phi_i(y)$ for the two positive averaged free shapes at a common level. Up to a rotation of the first pair of sine and cosine coefficients, the two harmonic slope observations act on the two sheet amplitudes through the matrix

$$
 e\begin{pmatrix}qf_1&qf_2\\ f_1'&f_2'\end{pmatrix},
 \qquad
 \det=e^2 q f_1 f_2\left(\frac{f_2'}{f_2}-\frac{f_1'}{f_1}\right)\ne0 .
 \tag{Z.14}
$$

Indeed each $f_i$ is a translate of the same positive sum of hyperbolic cosines from (4), with positive averaging factors. Its logarithmic derivative is strictly increasing since the second derivative of the logarithm is the variance of the distinct signed exponential rates under positive weights. The first argument exceeds the second by $b-o>0$. Three distinct points of the unit circle are not collinear. A first harmonic taking one constant value on all three must therefore vanish identically. Applied to both components this forces zero amplitudes by (Z.14).

For fixed positive weights the shear-only quotient is at least $\sigma_0$. If its infimum equalled $\sigma_0$, a sequence with $G=L$ would have vanishing stable component by the free spectral gap, vanishing membrane strain and vanishing observed slips. Remove affine bending, compensating common slopes by translation, and remove common membrane translation. Relative translation is bounded by one observation. Passing to a subsequence gives a normalized free wave invisible at all three sites, a contradiction. Thus the increase is strict. At any fixed positive increment the shear price is bounded away from zero by testing one fixed normalized free wave with contact repair and zero membrane motion, whose observed slip is uniformly bounded on the strip.

**Midpoint coefficient.** At the midpoint $U=Y=0$ in (15a). A unit probability on the equilateral phases integrates the constant, first and second harmonics exactly. After minimizing over relative translation its shear work on the normalized free space equals

$$
 \tfrac12(s_xX^2|a|^2+s_yV^2|b'|^2).
 \tag{Z.15}
$$

For any other probability on that level the mean over rotations of either pure wave at zero translation is the corresponding diagonal coefficient. The least work cannot exceed the smaller coefficient. For the equilateral rule and a small shear budget $j$, the stress increase divided by $j$ tends to the minimum of (Z.15) divided by $L$. The free trial gives the upper bound. For the lower bound take fields within $o(j)$ of the minimum quotient at $G=L$. Their stable bending part and mean-free membrane part are $O(\sqrt j)$ and their translated observations are bounded by comparison with the free trial. The same compactness argument as above gives a normalized free limit whose work is at least the minimum of (Z.15). Inverting the positive slope proves (15ae). The rotation bound gives the same lower cost bound for all other midpoint designs, including ones varying with the target.

### Z.9. Exact shear-only price for a prescribed pattern

Fix a probability $q_0$ of sites, including a continuous distribution if desired. In the auxiliary shear-only problem discard the gap constraint by constant repair. Remove affine bending and membrane translations as in Z.8, compensating constant slope changes by translation. Project out constant observed vectors in $L^2(q_0)$ as in (2b). Denote the resulting bounded map of both bending and membrane fields by $D$, so the added work is $j\|Du\|^2$. Here $u$ denotes the complete field. Use the elastic energy $B+M$ as the squared norm after removing the kernels. In these coordinates the bare target form is represented by $I-\sigma_\star G_{\rm el}$, where $G_{\rm el}$ represents geometric work and is compact, self-adjoint and nonnegative by the compact plate embedding.

Split the energy space into negative, zero and positive spectral parts of this target operator. Denote the pieces of $D$ by $D_-,D_0,D_+$, the negative block by $-A_-$ and the positive block by $A_+$. The first two subspaces are finite dimensional, and $A_+$ has a bounded inverse. Let $m$ be the negative dimension. Project the observation onto the orthogonal complement of the range of $D_0$ by $P_0$, which exactly minimizes over zero modes at no bare cost. Set

$$
 F=P_0D_-A_-^{-1/2},\quad H=P_0D_+A_+^{-1/2},
 \qquad Z=FF^*-HH^* .
 \tag{Z.16}
$$

All adjoints use the stated energy and observation metrics. The observation is compact by uniform translation continuity of the rectangular averaging kernel on bounded energy sets. Thus $Z$ is compact and self-adjoint with at most $m$ positive eigenvalues. With independent energy coordinates $x,y$ the form to test is $-|x|^2+\|y\|^2+j\|Fx+Hy\|^2$. Minimizing in $y$ gives the matrix condition

$$
 F^*(j^{-1}I+HH^*)^{-1}F\ \succeq\ I_m .
 \tag{Z.17}
$$

Write $C=j^{-1}I+HH^*$. The squared singular values of $C^{-1/2}F$ must all be at least one. Equivalently $C^{-1/2}FF^*C^{-1/2}-I$ must admit an $m$-dimensional subspace with nonnegative quadratic form. Congruence by the bounded invertible square root gives the same test for $Z-j^{-1}I$. Hence for $m>0$ a finite budget exists exactly when $Z$ has $m$ positive eigenvalues. The minimum is the reciprocal of the smallest of these. Equality in the test is allowed. With $m=0$ zero cost suffices.

For finitely many sites the matrix size after the first projection is at most $2(N-1)$. In Euclidean coordinates multiply each observation by the square root of its probability before projecting. No finite mode cutoff is implicit. For an orthonormal positive-block eigenbasis $v_l$ with bare eigenvalues $\alpha_l>0$, the stable term is the sum of $(P_0D v_l)(P_0D v_l)^*/\alpha_l$. For finitely many sites it converges entrywise absolutely by Bessel's inequality and the gap on the positive block. The membrane subspace with bare eigenvalue one must be included. A truncated stable sum subtracts too little and can underestimate the required budget. For a general distribution the corresponding increasing partial sums converge in operator norm by compactness of $H$. This construction makes no simplicity assumption on the free spectrum and does not interchange optimization over layouts with spectral truncation.

### Z.10. Duality at fixed negative coordinates

The free split in Section 8.15 is independent of the purchase. Equip the gauge-fixed space with elastic energy plus a norm on its finite rigid kernel. The bare target operator is identity plus a compact self-adjoint perturbation, since the elastic kernel is finite and geometric work is compact in this norm. Thus its nonpositive space is finite dimensional and its positive part is gapped. Rescale nonzero blocks by the square roots of the absolute target eigenvalues. The gap map into continuous functions and the averaged slip map are compact by the plate embedding and translation continuity of the averaging kernel. In particular their site evaluations vary continuously in operator norm. The neutral field $z_e$ giving constant gap one by opposite constant deflections has zero slip. Retaining this field will control pressure mass.

Fix $|a|=1$ in the negative coordinates and $k>0$. The least compensation for the unit negative work is

$$
 f_k(a)=\inf_{y,z}\{\|y\|^2+k\|D(a,z,y)\|^2:
                  C(a,z,y)\ge0\}.
 \tag{Z.18}
$$

Here $(a,z,y)$ denotes the reconstructed field in the three blocks. Stability is equivalent to $f_k(a)\ge1$ for every such direction by positive homogeneity. Fields with zero negative projection already have nonnegative target work.

The function of $(y,z)$ in (Z.18) is convex. A sufficiently large multiple of $z_e$ makes the inequality strict in the uniform norm. To see the dual equality, perturb the right side of the constraint to a continuous function $w$ and denote the infimum by $v(w)$. This convex function is finite and locally bounded above by constant-opening trials. It is continuous and admits a supporting functional at zero by separation of its open strict epigraph. Monotonicity makes the functional positive, hence it is integration against $2p$ for a finite nonnegative measure. Taking $w=C(a,z,y)$ and using the support inequality shows that the infimum after subtracting $2\int C(a,z,y)\,dp$ equals $f_k(a)$, by the reverse weak bound on feasible trials.

For this fixed pressure, the remaining unconstrained least-squares problem has a minimizer. The map $(y,z)\mapsto(y,\sqrt k(D_+y+D_0z))$ has closed range as a graph plus a finite-dimensional space. Finiteness forces the linear term to vanish on its kernel, and the inverse on the orthogonal complement is bounded. The normal equations give $h=kD(a,z,y)$, $b_0=0$ and $y=-b_+$. Equivalently expand the square by its conjugate to obtain

$$
 f_k(a)=\max_{p\ge0,\ h,\ b_0=0}
 \left[2a\cdot b_--\|b_+\|^2-k^{-1}\|h\|^2\right].
 \tag{Z.19}
$$

The signs correspond to subtracting the work of nonnegative pressure for a nonnegative gap. Evaluating neutral balance at $z_e$ gives $p(\Omega_c)=\int h_n\,dq_0\le\|h\|$, with $h_n$ the normal component. Thus $h=0$ forces $p=0$. Optimizing (Z.19) along each nonzero ray by a nonnegative multiplier gives the quotient $(a\cdot b_-)_+^2/(\|b_+\|^2+k^{-1}\|h\|^2)$. The value reaches one or more exactly when some ray, normalized by $\|h\|=1$, scores at least $1/k$ in (15ah). Allowing the unit ball includes zero and discards negative scores. This proves the formula including the infinite-price case.

For fixed $q_0$ the normalized forces and pressures are compact in the weak and weak-star topologies. The adjoints into the blocks take these bounded convergent sequences to norm-convergent sequences by compactness of the observations. The balance is closed. This proves attainment and continuity of the inner value in $a$ and attainment on the sphere. For varying patterns write $d\tau=h\,dq_0$. The norm condition is equivalent to

$$
 2\int f\cdot d\tau-\int |f|^2\,dq_0\le1
 \quad\text{for every continuous vector }f .
 \tag{Z.20}
$$

Indeed scaling the tests bounds the linear functional by its $L^2(q_0)$ norm, and the converse follows by completing the square. The bounded measure pairs have closed graph by (Z.20). The same compactness argument gives upper semicontinuity of each directional maximum in the pattern, and the infimum preserves upper semicontinuity. This proves (15ai), also with a fixed bound on the number of pressure atoms. The count class is compact by padding with zero weights.

**Checks on the reduction.** Without contact put $p=0$ and impose $D_0^*h=0$. In each direction both force signs are available. The condition from (Z.19) then reduces to (Z.17) with the corresponding observation. With shear only one can remove contact by constant repair as in Z.8. With normal springs the positive part cannot generally be replaced by a square. For example let the bare form be $-x^2$, the affine variable be $z$, the gap constraint $z-x\ge0$ and the sole connector measuring $z$ at a second point where $z\ge0$. At $x=-1$ zero purchase work is possible. Balance gives $h=p_1+p_2$ and $b_-=p_1$. Squaring the signed work would falsely give score one for both directions.

### Z.11. Sparse pressure with exact neutral balance

Fix a feasible normalized force and pressure in (15ah). Write $c_i(z)$ for the block Riesz vectors of gap evaluation at point $z$ and $P=p(\Omega_c)\le1$. When $P=0$ there is nothing to compress. For a finite pressure on more than $\ell$ points, the neutral vectors are linearly dependent. Any dependence has coefficients summing to zero by evaluation at $z_e$. Move the weights in the two opposite directions of this dependence until one vanishes in each direction. A convex combination of the resulting measures gives the original one, with the same neutral work and mass in both. Iteration gives a random measure $\widehat p$ with at most $\ell$ atoms, exact neutral work, and expectation $p$.

For a general pressure first approximate it weakly by finite positive measures of the same mass. The above decompositions are probabilities on the compact space of measures of mass $P$ with at most $\ell$ atoms. A weakly convergent subsequence has barycenter $p$, by testing each continuous scalar function. Neutral work is still exact almost surely by continuity and convergence of the prescribed moments. This proof allows pressure singular with respect to area.

Average $n$ independent copies of $\widehat p$ to obtain $\bar p$. The connector force is unchanged. Convexity of the squared positive part gives no loss in expectation in the negative term of the spectral split. In the stable term the cross error has zero expectation and

$$
 \mathbb E\|C_+^*(\bar p-p)\|^2
 =\frac{\mathbb E\|C_+^*(\widehat p-p)\|^2}{n}
 \le \frac{P^2M_+^2}{n}.
 \tag{Z.21}
$$

Thus some realization loses at most the stated error. This is an existence proof for deterministic optimization over atom positions. Neither a random sample nor a prescribed contact mesh has that guarantee. Maximization for each direction and then minimization and placement optimization preserve the additive bound.

**A spatial refinement.** Partition the two-dimensional overlap into at most $n$ cells of diameter at most $c/\sqrt n$ using a square array with $\lfloor\sqrt n\rfloor$ divisions on each axis and a geometry-dependent constant $c$. Assign shared boundaries measurably and use the cell closures for the decompositions. In each nonempty cell of mass $P_i$ use $n_i=\lceil nP_i\rceil$ independent copies for its average. Use independent choices between cells. At most $2n\ell$ atoms result. The plate embedding into $C^{0,\alpha}$ for each $0<\alpha<1$ and the stable gap give $\|c_+(z)-c_+(w)\|\le H_\alpha |z-w|^\alpha$ in the physical metric. Subtract the value at a fixed point of each cell since its mass is preserved. Variances add and $\sum_i P_i^2/n_i\le1/n$, giving

$$
 0\le\Lambda-\Lambda_{2n}
 \le H_\alpha^2 c^{2\alpha}n^{-1-\alpha}.
 \tag{Z.22}
$$

For the uniform bound use the last expression, independent of the maximizing pressure. Constants depend on the fixed target and geometry. This argument does not assert uniformity through a moving spectral crossing.

### Z.12. Positive spectral tails and a two-sided price enclosure

For a fixed pattern of $N$ bolts, (15ah) with at most $n\ell$ pressure points uses the $3N$ real connector coordinates (zero channels may be dropped), pressure weights and positions, and an $m$-dimensional unit direction. Weight the observations by square roots of the site probabilities in Euclidean coordinates. The stable squared norm is the quadratic form of the Gram matrix of the signed observations on the positive block. Its entries are sums of products on an orthonormal basis of that block, absolutely convergent by bounded evaluation. The neutral equations and negative work need no inverse at a free pole.

Let $P_j$ project onto the first $j$ positive coordinates and $d_+(s)$ be the positive-block map to the vector observation at site $s$. Define

$$
 \delta_j=
 \sup_s\|(I-P_j)d_+(s)^*\|_{\rm op}
 +\sup_{z\in\Omega_c}\|(I-P_j)c_+(z)\| .
 \tag{Z.23}
$$

The suprema tend to zero by compactness of the site sets and norm continuity. By Cauchy–Schwarz and the mass bound, $\|(I-P_j)b_+\|\le\delta_j$. If $V_{n,j}$ denotes the score with both at most $n\ell$ pressure atoms and this positive projection, then

$$
 \max(0,V_{n,j}-\delta_j^2)\le\Lambda
 \le V_{n,j}+M_+^2/n .
 \tag{Z.24}
$$

Indeed truncating the stable penalty increases the score, whereas limiting the pressure support decreases it. Taking the same placement maximum throughout preserves the enclosure. Invert the endpoints in reverse order for the cost, with a zero lower score giving no finite upper price. A numerical certificate needs actual enclosures of both tails and global bounds on the finite extrema. These formulas do not certify a local optimizer.

With the full stable sums the increasing sparse scores give the exact telescoping representation $\Lambda=\Lambda_1+\sum_{j\ge0}(\Lambda_{2^{j+1}}-\Lambda_{2^j})$. Each term at fixed count is a finite-dimensional extremum with spectral kernel entries. This is a convergent analytical reduction, not an elementary formula for the optimal bolt positions. Unlike a contact mesh the pressure points in the inner problem may depend on the tested direction. The connector positions may not.

### Z.13. A force certificate beyond the two plates

There is an equivalent test that does not require a strictly opening neutral field. For a closed convex cone $\mathcal K$ in the split Hilbert space, write $\mathcal K^*$ for continuous linear functionals nonnegative on it. In (15ag) replace $C^*p$ by any $l\in\mathcal K^*$. At $k>0$ the exact test is

$$
 \forall\, |a|=1\quad\exists\, h,l:\qquad
 b_-=a,\quad b_0=0,\quad
 \|b_+\|^2+\|h\|^2/k\le1 .
 \tag{Z.25}
$$

For necessity, map the cone to $(a\cdot x,y,\sqrt{k}Du)$ with $u=(x,z,y)$. Stability makes its image disjoint from the open cone of triples $(t,v,w)$ with $t>(\|v\|^2+\|w\|^2)^{1/2}$. Separate the convex cones by a continuous linear functional nonpositive on the image and nonnegative on the open cone. The coefficient of $t$ must be strictly positive since otherwise the functional vanishes. Normalize it to one. The other coefficients can be written as $b_+,-h/\sqrt k$ with squared norms summing to at most one. Moving the image inequality to the other side gives $l(u)=\langle h,Du\rangle-a\cdot x-\langle b_+,y\rangle\ge0$ on $\mathcal K$, exactly (Z.25). Conversely Cauchy–Schwarz bounds $a\cdot x$ by the norm of $(y,\sqrt k Du)$ on the cone. Take the supremum over directions. This proof does not assume the image is closed.

For the plates every such $l$ is $C^*p$. It vanishes on $\ker C$, so it defines a positive functional on the range of $C$. Since the range contains the constant one, this functional has uniform norm $l(z_e)$ by comparison with constants. A norm-preserving extension to continuous functions is positive, and hence represented by a nonnegative measure. For more general cones retain the dual functional unless this representation is justified.

In particular each direction has a price given by the infimum of $\|h\|^2/(1-\|b_+\|^2)$ under the two linear equations and $\|b_+\|\le1$. Use zero for $0/0$, infinity for positive numerator over zero and for an empty set. The supremum of the directional prices is the required budget. Indeed feasibility gives the lower bound, and every strictly larger positive budget satisfies (Z.25). Passing down to the infimum in the primal inequalities includes the endpoint. For the plates (15ah) and (Z.25) yield the same price, but the freely varying negative reaction in (15ah) permits the pressure compression in Z.11.

### Z.14. Optimal stiffness fractions for a list of sites

Let $D_i$ now denote the unweighted vector observation at site $i$, including the shear square root. For each unit direction choose $f_i$ and $l\in\mathcal K^*$ such that $b=\sum_i D_i^*f_i-l$ satisfies $b_-=a$, $b_0=0$, $\|b_+\|\le1$. If the last norm is one require all forces to vanish and set $c=0$. Otherwise form $c$ as in (15al). For fractions $q_i$ the weighted dual norm squared is $\sum_i |f_i|^2/q_i$, with zero over zero set to zero and positive over zero infinite. This follows by writing the Euclidean observation as $\sqrt{q_i}D_i$ and rescaling its dual force. Thus a family works at cost $k>0$ exactly when $\sum_i c_i(a)/q_i\le k$ for every direction. Any such family is bounded since $c_i(a)\le kq_i$. Conversely (Z.25) supplies a family for every feasible purchase, with no continuity selection required.

Fix a bounded family and let $V$ be its closed convex hull in $\mathbb R^N$. The supremum of the linear cost over the family equals its supremum over $V$, also for zero fractions by restricting to the supported face. By Cauchy–Schwarz every allocation costs at least $(\sum_i\sqrt{\bar c_i})^2$. If $\bar c_i=0$ then every vector in $V$ has that coordinate zero, since otherwise a small step toward that vector gains order square root of the step and loses at most linear order elsewhere. On the remaining coordinates the directional derivative at the maximizer yields

$$
 \sum_{i:\bar c_i>0}\frac{c_i}{\sqrt{\bar c_i}}
 \le\sum_i\sqrt{\bar c_i}\qquad(c\in V).
 \tag{Z.26}
$$

This proves attainment by the fractions in (15al). If $V=\{0\}$ every allocation works at arbitrarily small positive cost. An empty class of bounded families has infinite cost. Otherwise taking the infimum over families and using compactness of the fraction simplex at finite cost proves (15al), with a minimizing family supplied by (Z.25) at a positive optimum. At most $N+1$ vectors from the closure of the chosen family suffice to represent $\bar c$ by the finite-dimensional convex hull theorem. Feasibility must still hold in all directions.

**Algebraic example.** For the two cost vectors $(4,0)$ and $(0,1)$ the maximizing mixture puts probability $4/5$ on the first vector. The optimal fractions are $4/5,1/5$ and the cost is five, equal to the minimum of $\max(4/q_1,1/q_2)$. Separately assigning all stiffness to the more effective site for each direction would report four and would not give a common layout.

**Combined sign and normalization check.** For a reduced example take bare work $-x^2+y^2$, constraints $z\ge Ax$ and $z\ge-Bx$ with $A,B>0$, and observations $(z,cx+y)$. At $|x|=1$ minimization over $z,y$ gives $kt^2+kc^2/(1+k)$ where $t=A$ or $B$ according to the sign of $x$. The limiting direction uses the smaller $t$. The reciprocal threshold is the largest eigenvalue of the symmetric matrix with diagonal $t^2,c^2-1$ and off-diagonal $tc$, by expanding its characteristic equation. At equality and positive $x=1$ the force is $(kt,kc/(1+k))$ and the pressure on the first constraint is $kt$. These numbers satisfy (Z.25) for that direction. This example tests the doubled energy convention and stable compliance subtraction without representing a plate calculation.

### Z.15. A location criterion with the weights eliminated

For $k>0$ the stability inequalities at the proposed sites are $q\cdot v_u\ge1/k$, where $q$ ranges over the probability simplex and $v_u=(f_u(s_i))_{i=1}^N$. The other fields have nonnegative bare work. A feasible $q$ proves (15an) by averaging. Conversely if the inequalities have no common solution, closedness and compactness of the simplex give a finite infeasible subsystem. For that list the maximum of the least work is strictly below $1/k$. Separate the compact convex set of attainable vectors of works on the list from the closed orthant with every coordinate at least $1/k$. A strictly separating normal is nonnegative and can be normalized to a probability on the list. It gives a convex combination of the $v_u$ strictly below $1/k$ in every coordinate.

At most $N$ vectors suffice. If the finite hull has dimension at most $N-1$, eliminate affine dependences. Otherwise move the combination in direction $-(1,\ldots,1)$ until it reaches the boundary. All coordinates remain strictly below the threshold. The reached face has dimension at most $N-1$, so the same elimination applies. This proves necessity and sufficiency including equality, without assuming attainment of a minimizing mixture. The cap is sharp for general vector observations. For $N$ coordinate work vectors on $N$ sites any mixture using fewer than $N$ has peak at least $1/(N-1)$ when $N>1$, while the equal mixture has peak $1/N$. This example concerns the finite separation step, without claiming realization by the plates.

The list score in (15ao) is an infimum of continuous functions of the sites, hence upper semicontinuous. Compactness gives the maximum, with zero meaning infinite cost. For each failing list some mixture has strict deficit on every site. The open products

$$
 \{s\in\mathcal P:F(s)<1/k\}^{N},\qquad F\in\mathcal F_N ,
 \tag{Z.27}
$$

therefore cover every compact infeasible set of lists and admit a finite subcover there. Conversely any such cover certifies exclusion. The mixtures may vary between products. A single mixture covering the whole design space would also exclude unrestricted placement and is not needed. Finite witnesses can be chosen from repaired rational polynomial fields and rational mixture weights by uniform continuity of each retained work function under energy approximation with strictly positive deficit. Indeed the maximum over the compact excluded region of the minimum of the finitely many peak values is strictly below $1/k$. Periodic sites represented by sine and cosine coordinates turn each resulting cover test on a semialgebraic region into a finite polynomial decision. This is a finite certificate of strict exclusion, without an a priori bound on the number of products.

For prescribed fields the criterion depends on the contact cone only through admissibility and the work observations. It extends to the compact dictionary in the general theory whenever weights can be chosen independently and work is linear in the purchase measure. With identical mandatory weights the simplex argument must be replaced.

### Z.16. A uniform bound for moving sites

Work at fixed $k\ge0$ and normalize $G[u]=1$. Denote the elastic seminorm by $\|u\|_E^2=B[u]+M[u]$ and geometric work by $G[u]=\|Ju\|^2$. Retain the entire elastic kernel, including the relative affine gap and translations. Geometric work vanishes on this kernel. Choose a fixed closed complement, for example by subtracting the affine and translation moments on each sheet. The elastic norm controls the energy-space norm there by the plate and Korn inequalities. Write $D_s$ locally for the vector observation at site $s$ in (2a) and $C_z$ for gap evaluation at $z$ on the closed overlap.

Take nested finite spaces containing the kernel, dense in energy, with a nonconstant common longitudinal wave already at the first stage. For the plates use trigonometric polynomials in the periodic variable and polynomials in each transverse coordinate, increasing both degrees. Use tensor products so the affine moment removal stays in the space. Let $P_j$ be elastic orthogonal projection on the complementary part and $T_j=I-P_j$ there, extended by zero on the kernel. Let $z_e$ have constant gap one, zero slip and zero elastic energy. In these units $\|D_s z_e\|=1$. Define the following norms on the elastic complement,

$$
 \eta_j=\|JT_j\|,\qquad
 \tau_j=\sup_{s\in\mathcal P}\|D_s T_j\|
       +\sup_{z\in\Omega_c}\|C_z T_j\| .
 \tag{Z.28}
$$

Compactness of $J$ and operator-norm continuity of the finite-dimensional evaluations on compact site sets give convergence to zero. Indeed the adjoints of these evaluations applied to unit vectors have compact union, and the complementary projections converge strongly and uniformly on compact sets. This uses point values of the gap and only fixed-area averages of slip. Positive-block projections at a target stress in Z.12 differ from the elastic projections here.

For any admissible $u$ put $w=T_j u$, $t_w=\|w\|_E$, and repair the projected gap by setting $v=u-w+\|Cw\|_\infty z_e$. Then $v$ belongs to the restricted cone, $\|Jv\|\ge1-\eta_j t_w$ and $\|v\|_E^2=\|u\|_E^2-t_w^2$. Write $E_k(u)=\|u\|_E^2+k\int|D_su|^2\,dq(s)$. Triangle inequalities in the direct sum of the elastic and observation spaces give

$$
 \begin{aligned}
 \sqrt{\sigma_j}(1-\eta_j t_w)
 &\le\sqrt{E_k(v)}
 \le\sqrt{E_k(u)-t_w^2}+\sqrt{k}\,\tau_j t_w,\\
 \sqrt{\sigma_j}
 &\le\sqrt{E_k(u)-t_w^2}
       +(\sqrt{k}\,\tau_j+\sqrt{\sigma_j}\,\eta_j)t_w .
 \end{aligned}\tag{Z.29}
$$

The first inequality holds even if $Jv=0$. Cauchy–Schwarz in two real coordinates and the infimum over $u$ prove (15ap). The lower function $L_j(s,k)=s/[1+(\sqrt k\,\tau_j+\sqrt s\,\eta_j)^2]$ is increasing in $s$ and strictly below $s$ when the combined error is positive. Apply it to the best restricted design to obtain the lower bound for the true maximum. The same argument applies on any compact subset of layouts.

For an explicit common upper stress $U$, take $w_1=w_2=\cos(2\pi x/L)$ and $v_1=e\nabla w_1$, $v_2=-e\nabla w_2$. Both observations vanish. By (Z.8) the quotient is $U=(1+\kappa)D_s(2\pi/L)^2/t$, where $D_s$ here is the sheet rigidity. Thus for every probability and all budgets in $[0,k_{\max}]$,

$$
 0\le\sigma_j-\sigma\le
 U(\sqrt{k_{\max}}\,\tau_j+\sqrt U\,\eta_j)^2 .
 \tag{Z.30}
$$

For a modal evaluation of (Z.28), the squared norm at a site is the largest eigenvalue of the matrix of omitted observation products over an elastic orthonormal basis adapted to the projection. For the gap this is a scalar sum. The squared geometric tail is the norm of $T_jJ^*JT_j$. Numerical use of (15ap) needs certified upper bounds on these tails. The convergence proof gives no universal numerical stopping index.

### Z.17. Recovery of the global layouts and their coordinates

Represent a layout by $N$ triples of circle coordinates and height, together with the probability simplex. In detail each site is $(\cos(2\pi x/L),\sin(2\pi x/L),y)$ with the unit-circle equality imposed. Call the resulting compact space $X$. Coincident sites may be merged and zero weights discarded after recovery. For any fixed field its quotient is continuous in the layout. The infimum over admissible fields gives upper semicontinuity and hence attainment of each maximum over a nonempty compact region. A finite quotient is guaranteed by the common wave above. For each finite field space the condition $\sigma_j\ge s$ is a universal polynomial inequality in the coefficients, subject to the gap inequality for every point of the overlap. The latter is also polynomial after the circle substitution. Translated averages of a harmonic use its fixed sinc factor, with value one at zero frequency. All energy integrals are finite sums. Real polynomial elimination over the ordered input coefficient field therefore gives the restricted extrema and feasible sets, including multiple critical modes. This statement assumes exact comparisons of the input constants. It makes no complexity claim.

Write $V_j=S_{N,j}(k)$ and $B_j=L_j(V_j,k)$. The decreasing upper bounds and the converging lower bounds give the exact fixed-budget stress

$$
 S_N(k)=V_1-\sum_{j=1}^{\infty}(V_j-V_{j+1}),
 \qquad B_j\le S_N(k)\le V_j .
 \tag{Z.31}
$$

All terms are nonnegative differences. Let $\mathcal X_j$ be the set of layouts with $\sigma_i\ge B_i$ for every $1\le i\le j$. They contain all optimizers, are nonempty nested compact sets and their intersection is exactly the maximizing set by convergence. Any certified tail overestimates tending to zero can be used instead. For recovery without tail evaluations one can also use the threshold $S_N(k)$ from (Z.31) at every stage. For a prescribed target with finite positive cost use $k=K_N$ from (15ao) or (Z.12) and replace every $B_i$ by $\sigma_\star$. The resulting intersection is precisely the set of minimum-cost layouts. The price is attained by compactness. Alternatively use the minimum costs $k_j$ of the nested field problems. They increase to $K_N$ by closedness of each finite feasibility condition and a convergent subsequence of bounded purchases. An unbounded sequence means infeasibility. None of these arguments requires strict increase of the stress with budget.

There is a coordinate representation even when the solutions form a continuum. Cover the ambient coordinate box by closed dyadic children, intersected with $X$. A child $Q$ contains an optimizer exactly when every $\mathcal X_j\cap Q$ is nonempty. Starting at the root choose the first such child in a fixed order and repeat within it. If the ambient box has diameter $D$ and $c_l$ denotes the center of the chosen box at depth $l$, the selected layout is

$$
 x_* = c_0+\sum_{l=0}^{\infty}(c_{l+1}-c_l),
 \qquad |x_*-c_l|\le D\,2^{-l-1}.
 \tag{Z.32}
$$

The nested intersections with the optimizer set and shrinking diameters prove the claim. Use dimensionless height in the box and recover longitudinal position modulo $L$ by the polar angle. Keeping every surviving child recovers all solutions. An empty child is excluded at a finite stage by compactness. Survival at every stage is a limit test and need not be decidable by any finite prefix. The geometric bound in (Z.32) assumes correct child selection. It is not an error bound for choosing the first child that happens to pass one finite test.

### Z.18. An explicit enclosure without spectral tail inputs

A second choice of trial spaces gives a less sharp bound with elementary constants. This option makes the location test independent of evaluating a Green tail. Use longitudinal frequencies through $j\ge1$, and divide each sheet width into $j^3$ equal intervals. Use piecewise quadratic transverse deflections with continuous first derivative and continuous piecewise linear membrane fields. All coefficients may vary. Only the analysis spaces are subdivided. The contact inequality is imposed everywhere and the connector footprint is unchanged. Use dyadic $j$ for nesting. Each finite problem still admits the polynomial formulation of Z.17, splitting each translated integral at the finitely many knots. Denote its minimum stress by $\widehat\sigma_j$.

Put $q_f=2\pi/L$, $P=jq_f$, $d_y=b/j^3$, $W=[D_s(1-\nu)]^{-1/2}$ and $V=[Et/(1+\nu)]^{-1/2}$, where $D_s$ denotes rigidity. Define

$$
 \begin{aligned}
 H&=b+5/q_f+4/(bq_f^2),\qquad H'=3+P H,\\
 A_j&=d_y\left[\sqrt{D_s(1+\nu)}(bP^2+4P)W
       +2\sqrt{(1+\nu)/(1-\nu)}\,P H'\right],\\
 B_j'&=\sqrt t\,W(P^{-1}+bP d_y),\\
 C_j'&=\sqrt2 W\left[
 \sqrt{(2j+1)b/L}\,d_y+
 \sqrt{\frac2L\left(\frac1{3bq_f^4 j^3}
                         +\frac1{q_f^3 j^2}\right)}\right].
 \end{aligned}\tag{Z.33}
$$

Use $\|R\|$ for the matrix operator norm, $h,c$ for the two footprint half-widths and set

$$
 \begin{aligned}
 F_j={}&\sqrt{2\|R\|}\left[
 \frac{d_y(H'V+e(1+bP)W)}{\sqrt{4hc}}
 +\frac{\sqrt{2/(Lq_f^2j)}}{h\sqrt{2c}}
       (H V+2e W/q_f)\right],\\
 T_j'={}&2C_j'+F_j .
 \end{aligned}\tag{Z.34}
$$

For every layout and budget one has

$$
 \boxed{\frac{\widehat\sigma_j}
 {(1+A_j+\sqrt k\,T_j'+\sqrt{\widehat\sigma_j}\,B_j')^2}
 \le \sigma(q,k)\le\widehat\sigma_j .}
 \tag{Z.35}
$$

The denominator tends uniformly to one on bounded budget intervals, with error $O(j^{-1/2})$ for fixed geometry and material. The lower function increases with its stress argument. Thus (Z.35) can replace (15ap) in the entire location construction. This conservative rate concerns approximation order, not bolt count.

**Norm estimates.** It suffices by scaling to bound errors for elastic seminorm one. The two-sheet Hessian and symmetric membrane gradient have summed-square $L^2$ norms at most $W$ and $V$, respectively. Use complex harmonics orthonormal in physical length. For one nonzero frequency of magnitude $p$ write the membrane amplitude as $(u,v)$ and its strain norm as $s$. Then $p\|u\|\le s$, $\|v'\|\le s$, and $\|u'+ip v\|\le\sqrt2 s$ up to the frequency sign. Average $v$ against $\omega(y)=6y(b-y)/b^3$ on a translated sheet interval $[0,b]$. This weight has integral one, vanishes at both ends and has norms bounded by $2/\sqrt b$ and $4/b^{3/2}$ for itself and its derivative. Integrating the last strain relation against it and integrating by parts bounds $\sqrt b\,|\int\omega v|$ by $(2\sqrt2/p+4/(bp^2))s$. The distance in $L^2$ from that constant is at most $b\|v'\|$. Hence $\|(u,v)\|\le Hs$ and for $p\le P$ the derivative norm is at most $H's$. At zero frequency only the derivative estimate is needed and follows directly from the strain. No free translation is bounded or discarded by this calculation.

**Reconstruction.** Discard frequencies above $j$. On each retained harmonic replace the second transverse derivative of each deflection and the first derivative of each membrane field by their cell means. Integrate with the original left-end data of the sheet. For a derivative replaced by its mean the primitive error vanishes at every knot and has $L^2$ norm at most $d_y$ times the original derivative norm, by integration and orthogonal projection. Thus errors in the retained $w_y,w$ and membrane displacement are bounded in $L^2$ by $d_yW,bd_yW,d_yH'V$, respectively. Affine bending and constant translations are reproduced exactly.

Compare the reconstructed Hessian and strain with the cell means of their original retained tensors. Taking means contracts the elastic norm. The transverse second derivative of deflection agrees exactly. For the mixed derivative the discrepancy is bounded by $2P d_y W$, using also $\|f-\operatorname{mean} f\|\le d_y\|f'\|$ on each cell. For the longitudinal second derivative it is bounded by $(bP^2+P)d_y W$, using the original mixed derivative for the mean error. Combining the two mixed entries in Frobenius norm gives the bending term in $A_j$. For the membrane gradient the transverse column agrees and the longitudinal discrepancy is at most $2P d_y H'V$. Symmetrizing contracts the Frobenius norm. The largest elastic tensor factors in (1) and (2a) give the second term of $A_j$. The geometric norm error is bounded by $B_j'$ since discarded longitudinal derivatives have norm at most $W/P$.

**Uniform observations.** The retained deflection error is controlled pointwise in the transverse variable by $\sqrt b$ times its derivative error in $L^2$, since it vanishes at the left end. Sum the retained harmonics by Cauchy–Schwarz. For a discarded deflection amplitude $f$ with Hessian norm $w_p$, use

$$
 \|f\|_\infty^2\le b^{-1}\|f\|^2+2\|f\|\|f'\|
 \le (b^{-1}p^{-4}+2p^{-3})w_p^2 .
 \tag{Z.36}
$$

The first inequality follows by averaging the integral of the derivative of $|f|^2$. Sum over both frequency signs using $\sum_{l>j} l^{-a}\le j^{1-a}/(a-1)$ for $a>1$. The two sheets give the factor $\sqrt2$ in $C_j'$, bounding the gap error on the full overlap.

For the retained slip error the rectangle mean has norm at most $1/\sqrt{4hc}$ on $L^2$. The discarded displacement and slope norms are bounded by $H V$ and $2W/q_f$. The longitudinal average multiplies each discarded harmonic by a factor bounded by $1/(ph)$. Cauchy–Schwarz in harmonic index, followed by transverse averaging, gives the second term in $F_j$. Repair the gap by adding $C_j'z_e$. This costs no elastic or geometric work and changes no slip. The total connector norm error is at most $T_j'$.

For arbitrary elastic seminorm $a$ the errors scale by $a$. With $G=1$ we have $a\le\sqrt{E_k(u)}$. For the repaired reconstruction $v$ the triangle inequality now gives
$\sqrt{\widehat\sigma_j}(1-B_j'a)\le\sqrt{E_k(v)}\le\sqrt{E_k(u)}+(A_j+\sqrt k\,T_j')a$.
Rearranging and taking the infimum proves (Z.35). The invisible common wave used for (Z.30) belongs to every one of these spaces. In particular a restricted maximizer has true stress within the explicit upper-minus-lower gap of the global maximum, even when its coordinates are not unique.

### Z.19. A phase-dependent trial excluding reflected two-bolt layouts

For this subsection let $p,s$ have the meanings in (15aq). Use the shapes in (4) and (15a). After a translation and, if required, reversal of the longitudinal axis, put the sites at phases $-\theta,+\theta$ with $0\le\theta\le\pi/2$, the first on the left transverse level. Equivalently choose the sign of the sine component of the trial to match the signed separation. No reflection invariance of $R$ is needed since both observed slips will vanish. Write $u=\sin\theta$, $v=\cos\theta$ locally. In the amplitude convention of V.1 choose

$$
 a=(0,-1),\qquad b'=(-\lambda\Delta_0/\Sigma_0,0),
 \qquad H=\Delta_0\sqrt{1+\lambda^2},\quad T=0 .
 \tag{Z.37}
$$

Here $\lambda\ge0$ is a trial parameter. Since $a,b'$ are perpendicular, the wave gap amplitude squared is $F^2+\lambda^2(\Delta_0/\Sigma_0)^2\Sigma^2\le H^2$ throughout the overlap. The geometric work is $L(1+\chi\lambda^2)$ and bending work is $\sigma_0$ times this. Both physical gaps at the sites are $H-\Delta_0(pu+\lambda s v)$.

To check shear, at reflected levels indexed by $j=-1,+1$ the two incident components before adding the constant relative translation are proportional to $(X a+jU b')\cdot n_\perp$ and $(jY a+V b')\cdot n$, up to fixed signs, evaluating the amplitudes at $o-y$. Here $n=(v,ju)$ and $n_\perp=(ju,-v)$. Both expressions are independent of $j$. Centered averaging preserves parity. A single relative membrane translation therefore cancels both components at both sites at zero membrane energy. This also works for coincident phases. Consequently for every weight split stability requires

$$
 K\Delta_0^2\left(\sqrt{1+\lambda^2}-pu-\lambda s v\right)^2
 \ge Ld(1+\chi\lambda^2).
 \tag{Z.38}
$$

Choose $\lambda=sv/\sqrt{1-s^2v^2}$, finite because $s<1$ for interior levels. The bracket becomes $\sqrt{1-s^2+s^2u^2}-pu$. It is nonnegative by contact and convex in $u$ by the Euclidean norm representation. Its maximum on $[0,1]$ is at an endpoint. Dropping the nonnegative increment on the right proves (15aq). Keeping it gives a stronger separation-dependent screen. The proof uses the actual footprint but no restriction on its dimensions beyond (2a).

For the references Appendix E supplies a normal-only midpoint design with cost $Ld(1+\chi\tau^2)/\Delta_0^2+O(d^2)$ and $\tau<1$. Nonnegative shear and membrane energies keep that design feasible. This proves (15ar). Directed evaluation of (4) gives the intervals $[3.99313145,3.99313146]$ and $[3.97294724,3.97294725]$ for the conservative expression on the right before decimal rounding. These intervals enclose a lower bound, not the actual cost ratio. The numerator bound is at arbitrary stress, whereas the comparison with Appendix E is asymptotic. More generally the same argument excludes a reflected pair near onset whenever $(1+\chi)\max\{1-s^2,(1-p)^2\}<1$ in either example. Asymmetric levels require a separate test.

### Z.20. Necessary moments for recovery of the onset slope

Write $H_0=\Delta_0$, $S_0=\Sigma_0$, $\rho=1-2\epsilon/o$. Work in the normalization of V.1 with amplitudes $a,b'$ and affine gap $H+T\xi$. For readability write $b'$ as $b_c$ in this proof. Use scaled constant relative translation in the observed shear directions, dropping unobserved translations. The normalized free work of a probability is the least connector work per unit normal budget over this cone at $|a|^2+|b_c|^2=1$.

**Passing to the free problem.** Denote the infimum by $J(q_0)$. The contact cone for these fields is exactly (Z.4). The infimum is attained. Indeed $H\ge |T|$ at the physical ends, so on the installation strip the affine opening is at least $(1-\rho)H$. The oscillations are uniformly bounded, as are the optimal constant translations after completing their squares. A fixed trial therefore gives common compact bounds and $J$ varies continuously with the probability and, locally, with the ratios. For the latter assertion minimize translation first, leaving weighted variances. At a free trial stability requires $KJ\ge Ld$. Conversely for a fixed design with $J>0$ the stable bending and mean-free membrane complement has target energy controlling its squared norm $X_s^2$ at small $d$. Normalize the free projection to $G=L$ if it is nonzero. Deleting the complement and repairing contact by a constant changes the root mean square observation by at most $C X_s$. Thus the energy is bounded below by $-Ld+X_s^2+K(\sqrt J-CX_s)_+^2$. With zero projection the energy is nonnegative. This proves $K=Ld/J+O(d^2)$ for that design. Hence the minimum count in (15at) is exactly the smallest support of a probability with $J=E_*$. Compactness with zero-weight padding gives necessity even for moving arrays. The argument also shows continuity of the best free work at fixed count.

**Support.** Translate a minimizing wave of (Z.4) through all phases and repeat after reflection. The averaged exposure (Z.6) has strict maxima only at the cuts, with maximum $E_*$. A recovering probability must therefore be supported there. Each of the translated tests of either sign of the reflection attains exactly $E_*$ by continuity. Denote the two angular measures by $\mu_j$, $j=\pm1$, their masses by $p_j$ and set

$$
 m_j=\int n\,d\mu_j,\qquad
 R_j=\int(nn^T-I_2/2)\,d\mu_j,\qquad n=(\cos qx,\sin qx).
 \tag{Z.39}
$$

The matrices $R_j$ are angular moments, unrelated to the shear matrix $R$. Use subscripts $\Sigma,\Delta$ for sums and positive-minus-negative differences. The normal observation is $H+j\rho T+(jf a+S b_c)\cdot n$. The two signed slip waves are as in V.1. The following argument uses the first harmonic of the normal work alone since the squared slip waves with zero translation have no first harmonic.

**Pure minimizing wave.** If $b_c=0$, equality for all rotations gives $m_\Delta=0$ and $d_a R_\Sigma=0$. Vary $b_c=\delta a$ for a unit $a$ and use the affine chord through the two physical endpoint amplitudes. For small signed $\delta$ it is feasible by the strict inward slopes in Z.4. Its derivatives are $H'=0,T'=S_0$. The normalization changes only at second order. The first harmonic of the derivative divided by two is $(H_0 S+\rho S_0 f)a\cdot m_\Sigma$, hence $m_\Sigma=0$. Its constant and second harmonics give

$$
 \left(\rho H_0 S_0+\frac{fS+r_xXU+r_yYV}{2}\right)
 (p_+-p_-)I_2+c_{ab} R_\Delta=0 .
 \tag{Z.40}
$$

The trace forces equal masses. For the pure $a=0$ wave start with $m_\Sigma=0$, $d_b R_\Sigma=0$. Vary $a=\delta b_c$ with $T'=H_0$. The remaining first harmonic has coefficient $S_0 f+\rho H_0 S>0$ multiplying $b_c\cdot m_\Delta$, and (Z.40) is unchanged. This also covers the ties in (15u) by using the available pure minimizer.

**Mixed minimizing wave.** Suppose both amplitudes are nonzero. Their inner product cannot be zero at a free minimum. Otherwise the endpoint amplitudes are equal and their constant chord minimizes the affine cost. The squared wave norm is then $(1-x)F^2+x\Sigma^2$, strictly increasing outwards with positive end slopes. Varying the inner product slightly at fixed lengths keeps the new endpoint chord feasible, by uniform slack on the interior and the end derivatives. The sum $H^2+T^2$ of its squared coefficients is unchanged by the endpoint identities, but $T$ becomes nonzero. This strictly decreases $H^2+\rho^2T^2$ since $0<\rho<1$.

After reflection take $a\cdot b_c>0$. Then $T\ge0$. Indeed the maximum wave norm is at the positive endpoint by $|F|\le H_0$, $\Sigma\le S_0$ and the sign of the cross term. A negative tilt would require an intercept larger than that maximum and could be improved by a constant. The phase means on the two cuts now differ by
$4\rho HT+2(fS+r_xXU+r_yYV)a\cdot b_c>0$.
Equality for the reflected trial gives equal masses. The first harmonic of the work under rotation is the sum of the two pairings of

$$
 H f a+\rho T S b_c\quad\text{with }m_\Delta,
 \qquad H S b_c+\rho T f a\quad\text{with }m_\Sigma .
 \tag{Z.41}
$$

Reflecting by $(b_c,T)\mapsto(-b_c,-T)$ separates the two pairings. Both vectors are nonzero, so rotating them forces both moments to vanish. Taking the difference of the second harmonics for these two trials gives $c_{ab}a^TR_\Delta b_c=0$ for all simultaneous rotations. For nonzero $a,b_c$ the amplitude of this rotating bilinear expression without $c_{ab}$ is $|a||b_c|\|R_\Delta\|_{\rm op}$ since $R_\Delta$ is traceless symmetric in dimension two. Thus every branch requires $c_{ab}R_\Delta=0$. This proof does not require either shear ratio to be positive.

### Z.21. Why the minimum skips five

With positive mass and zero first moment each cut needs at least two distinct sites. If it has exactly two they are equal antipodes. When $c_{ab}\ne0$, the second moments on the two cuts must coincide. The moment of an antipodal pair with mass $1/2$ has eigenvalues $\pm1/4$. Equality of moments forces the other row onto the same diameter since the squared projection on its perpendicular integrates to zero. Zero first moment then forces the other row to be an equal antipodal pair as well. Any recovering probability with at most five sites in this case is therefore the four-site aligned design.

When $c_{ab}=0$ two equal antipodal pairs on perpendicular diameters have $m_j=0$, $p_j=1/2$, $R_\Sigma=0$. Their only remaining second-moment correction is $2c_{ab}a^TR_\Delta b_c$, identically zero. They integrate the entire free work including constants and translations exactly. In every case a regular triple on each row with equal weights integrates harmonics of orders one and two exactly, proving (15at).

**Aligned test.** Use the free variables in (Z.4) with the same full contact constraint. The aligned antipodes cancel the cross term between the two waves, and constant translations minimize at zero. For a common diameter chosen as the first axis the pure quadratic coefficients along and perpendicular to it are $(f^2+r_yY^2,r_xX^2)$ for $a$ and $(S^2+r_yV^2,r_xU^2)$ for $b_c$. Minimizing over common rotation therefore subtracts from (Z.4) the quantity
$\tfrac12|d_a\cos^2\theta+d_b e^{2i\omega}\sin^2\theta|$
in the angle convention of Z.6. This yields $E_\parallel$. In (Z.11) add $(|d_a|+5|d_b|)\pi/(8n)$ to $\eta_n$ for angular rounding of this correction. Indeed the two partial derivatives of the complex argument are bounded by $|d_a|+|d_b|$ and $2|d_b|$. The intercept bound remains valid by nonnegative oscillatory work and a pure equal-wave trial. This gives a controlled series even in the mixed range.

If a pure equal wave minimizes the continuous work, testing all its phases requires $d_a=0$. The least possible coefficient for the other wave is $\min(r_xU^2,S^2+r_yV^2)$. The first bound of (Z.5) proves sufficiency in (15au). Necessity follows by taking a small parallel second wave along its cheaper axis and the feasible chord in Z.4. The equal wave costs the same in either orientation. By the second bound of (Z.5) and the same perturbation near the opposite wave, for $D\ge D_+$ the exact criterion is

$$
 E_\parallel=E_*\quad\Longleftrightarrow\quad
 d_b=0,\quad
 \rho^2 H_0^2+\min(r_x X^2,f^2+r_yY^2)\ge B_1+S_0^2 .
 \tag{Z.42}
$$

**Reference reduction.** In both examples directed evaluation of (4) and (15a) gives
$S^2/2+\rho^2 S_0^2>H_0^2+f^2$ and $V^2/2>Y^2$.
Hence $B_1+\rho^2 S_0^2>H_0^2+f^2+r_yY^2$ for all nonnegative ratios. If $D\ge D_-$, (Z.5) implies $E_*\ge B_1+\rho^2 S_0^2$. The right side of the preceding strict comparison is the cost of an aligned pure equal trial on its diameter. Thus alignment fails in that entire range. For $D<D_-$ use (15au). Conversely $d_a=0$ already implies $D<D_-$ by the strict comparison. This proves (15av). In the isotropic case both denominators in (15aw) are positive and the tilt inequality holds at the first root. The roots are distinct. At the second root $d_a\ne0$ and the equal wave is minimizing for both examples, so $R_\Sigma=0$ is necessary there. At count four this forces perpendicular diameters. At the first root $c_{ab}\ne0$, forcing aligned diameters. At other isotropic ratios the minimum is six. This argument proves a minimum count, without asserting uniqueness of the six-site rule in every regime.

### Z.22. Why a finite array cannot give exact equality at a strict target

Assume a finite optimal purchase equals the continuous price above free buckling. Average its translations to obtain a uniform optimum on the same finitely many distinct levels $y_i$, with positive masses $b_i$. Write the original measure on each level as $\mu_i$ and put $\delta_i=\mu_i-b_i\,dx/L$. Choose a supporting measure from W.1 for this uniform optimum. For every field in its support and every longitudinal translate, both designs have zero target work. Indeed the original work is nonnegative and its phase mean is the uniform work, which vanishes. The supporting family is nonempty by strict attainability and positive price.

Equation (W.5) at zero excess, using smooth multipliers depending on both coordinates, gives $p_i\delta_i=0$ at each level. Equivalently subtract the opposite gap variations for the two designs and average translations and the supporting measure. A finite positive mass on finitely many points cannot be uniform on a circle. Hence all $p_i=0$. Since every supporting field has zero mean squared gap on every row by continuity and nonnegativity, its gap vanishes there identically. For scalar purchase this already contradicts unit exposure. The rest of the proof treats the possibility of purely tangential supporting work.

**The mean slip cannot supply that work.** Fix a supporting field of the uniform optimum. Polarize its target form against the constant relative opening $z_e$ in Z.16. The value is zero since the purchased gap vanishes and this test has no slip or derivatives. For any full test field $v$ choose $c$ large enough that $cz_e\pm v$ has nonnegative gap everywhere. These are feasible one-sided directions. Nonnegative target work at perturbations of the critical field and the zero pairing with $z_e$ imply zero pairing with $v$. Thus the field is stationary even against unrestricted tests. In particular testing the longitudinal mean of the field gives zero energy of that mean by Fourier orthogonality for the uniform rows. Its geometric work vanishes, and its elastic and connector terms are nonnegative. The mean observed slip weighted by $R^{1/2}$ is therefore zero on every row. This argument is used only after proving zero purchased opening on all rows.

**A nonzero wave cannot be hidden by the averaging window.** Unit supporting exposure on a chosen row supplies a field with a nonzero Fourier coefficient of $R\mathcal A s$ there at some $m\ne0$. Necessarily $\ell_m=\sin(mqh)/(mqh)\ne0$, using $q=2\pi/L$ and $\ell_0=1$. Take the difference of membrane stationarity for the original and the uniform optimum on every translate of that field. The membrane test can prescribe the averaged vector $e^{ilqx}v$ on this row and zero on all other rows whenever $\ell_l\ne0$. Indeed interpolate the finitely many row values by a transverse polynomial, invert its box average by (Y.5) and divide by $\ell_l$. Real and imaginary parts are admissible. Extracting harmonic $m$ in the translation variable and choosing the component $v$ with nonzero coefficient gives

$$
 \int e^{i(m+l)qx}\,d\delta_i(x)=0
 \qquad(\ell_l\ne0).
 \tag{Z.43}
$$

Translation extraction is an integral of continuous functions, requiring no absolute convergence of a Fourier series. If $2h/L$ is irrational, every integer $l$ is available. Otherwise write $2h/L=p_0/q_0$ in lowest terms. The missing harmonics are precisely the nonzero multiples of $q_0$. Since $m$ is visible and nonzero, for every integer $k$ the choice $l=kq_0-m$ is visible. Hence all multiples of $q_0$ vanish in (Z.43). The pushforward of $\mu_i$ under $x\mapsto q_0x$ modulo $L$ must equal uniform mass $b_i$ by uniqueness of Fourier coefficients. This is impossible for finitely many atoms. The irrational case gives the same contradiction directly. Attainment at fixed count by compactness now proves (15ax), including an infinite fixed-count cost. This argument concerns a fixed positive footprint and does not justify a joint shrinking-footprint limit.

# Sharp detuning and crossover of the fixed fractional continuum

## 1. Exact parameter and normalized carrier coordinates

Use the fixed hybrid six-strip continuum of INVERSE_MECHANICAL, including its compound station accounting, fixed interior disks, permanent beds and rigid reaction frame. All fast-family parameters remain fixed. Detune only the slow prescribed stress, by defining sigma_s(delta) as the unique root
$$
 1+(b_0+\delta)R_s^{\rm full}(\sigma_s(\delta),0)=0
$$
near delta=0. Thus delta (N/mm) is the *exact* change of the uniform purchased row budget that would make the isolated slow unrestrained sector critical. It is not a geometric imperfection parameter in general. For sufficiently small |delta|, b0+delta>0; the implicit derivative is positive since the full scalar compliance has strictly positive stress derivative off poles. The slow negative free amplitude stays nonzero and the stable complement gap remains positive. All other physical and design conditions of INVERSE_MECHANICAL are retained.

Let K_N(delta) and K_*(delta) be the discrete and continuous optimal budgets at that same stress. Normalize the fast and slow carrier inequalities by |g_f|² and |g_s(0)|², respectively (both fixed positive numbers). Use the following budget-unit coordinates, distinct from the stress-unit A,B,C in the derivative theorem:
$$
 a_d=(h_1+h_2+h_3)/3,\quad b_d=(h_1-h_2)/\sqrt6,\quad
 c_d=(h_1+h_2)/2,\quad h_i=b_i-b_0.
$$
The exact excess over the undetuned continuous cost is 3a_d. Set
$$
 k=\frac{2R_f^c}{1+b_0R_f^c}>0,\quad \kappa=1/\sqrt6,\quad
 J=9\,2^{-2/3}k^{1/3}\kappa^{-4/3},\quad
 d_i=b_0^2 V_s(0)\omega_i,\quad
 D(\alpha)=\sum_i d_i\alpha_i^{-4},\quad
 D_0=(\sum_i d_i^{1/5})^5.
$$
The exact normalized fast matrix has first derivative [[a_d,b_d],[b_d,c_d]], is matrix concave, and has charged diagonal expansion a_d-k c_d²+o(c_d²) along sequences dominated by the c_d direction. The Hessian formula of MECHANICAL_REALIZATION gives this k in budget-unit coordinates. Its other Taylor remainders are O(||h||²). The normalized scalar slow constraint at W=0 is
$$
 f_s(h,\delta)=a_d+\kappa b_d-\delta+O((\|h\|+|\delta|)^2).       \tag{1}
$$
The coefficient of -delta is exactly -1 by differentiating its defining zero on h=(delta,delta,delta). All expansions are analytic near h=0,delta=0. The objective and concavity identities are exact. The principal aliases are W_{f,i}=V_f n_i^-6 and W_{s,i}=V_s(delta)n_i^-4; V_s is the prestressed coefficient of PRESTRESSED_DISK_SYMBOL. Both groups have independent scalar ports but the same purchased budgets and counts. The slow alias loss of the normalized constraint, whenever all n_i->infty and h,delta->0, is relatively (1+o(1)) sum d_i n_i^-4, by the positive resolvent loss identity and nonzero limiting forces on every row. For comparable counts n_i~N alpha_i this has the sharper absolute remainder O(N^-4(||h||+|delta|)+N^-8). No unproved remainder of the *physical* principal symbol is used here.

## 2. Continuous detuning law

For delta<=0 sufficiently small, K_*(delta)=3b0 and the unique averaged optimum is still b_i=b0: the fast witness proves the lower bound and the slow constraint is nonnegative there. For delta>0:
$$
 \boxed{K_*(\delta)-3b_0\sim J\,\delta^{4/3}\quad(\delta\downarrow0).}   \tag{2}
$$
Moreover the leading-optimal continuous budget coordinates satisfy
$$
 b_d\sim\delta/\kappa,\quad
 c_d\sim[(\delta/\kappa)^2/(2k)]^{1/3},\quad
 a_d\sim J\delta^{4/3}/3 .
$$

Proof: construct an upper solution with b_d=(1+epsilon)delta/kappa, c_d=[b_d²/(2k)]^{1/3}, a_d=k c_d²+b_d²/c_d+epsilon delta^{4/3}. The fast Schur inequality has strict margin for large inverse scale; the slow linear margin epsilon delta dominates its quadratic remainder O(delta^{4/3}). Thus excess O(delta^{4/3}). For the lower, compactness and uniqueness at delta=0 give h->0; a_d,c_d>=0 by fast concavity, a_d=O(delta^{4/3}). Positivity and Taylor expansion give |b_d|<=sqrt(a_d c_d)+O(||h||²). Absorbing b_d² and using k>0 implies c_d=O(sqrt(a_d)), b_d=O(a_d^{3/4}), exactly as in MECHANICAL_REALIZATION §7. Indeed if c_d/sqrt(a_d)->infty then b_d/c_d->0, so the charged diagonal becomes a_d-k c_d²+o(c_d²)<0. Equation (1) forces b_d>=(1-o(1))delta/kappa. The fast off-diagonal is b_d+o(delta), hence c_d>=c delta^{2/3}. Its scalar Schur inequality yields a_d>=k c_d²+b_d²/c_d+o(delta^{4/3}). Minimizing gives 3 min_c(kc²+B²/c)=9*2^-2/3*k^1/3*B^4/3; send epsilon to zero. Strict uniqueness of the minimum in c and strict monotonicity in positive B give the stated leading coordinates. This proof does not infer a regular Taylor series of the optimal budgets.

## 3. Sharp joint count/slow-load law

Let N->infty and delta_N N^4->ell, where ell is any fixed finite real number in budget units. Then
$$
 \boxed{\begin{aligned}
 N^{16/3}(K_N(\delta_N)-3b_0)&\longrightarrow J(\ell+D_0)_+^{4/3},\\
 N^{16/3}(K_N(\delta_N)-K_*(\delta_N))&
 \longrightarrow J[(\ell+D_0)_+^{4/3}-(\ell)_+^{4/3}].
 \end{aligned}}                                                       \tag{3}
$$
Here x_+=max(x,0). If ell> -D0 the second constant is strictly positive and the limiting count fractions of leading-optimal layouts are alpha_i=d_i^(1/5)/sum d_j^(1/5). If ell<=-D0 this theorem gives a zero scaled limit, not an equivalence to zero or a determined next term.

**Proof for the finite effective problem.** Take fixed positive fractions alpha, count total N, and write B0=(ell+D(alpha))_+/kappa. Choose b_d=(B0+epsilon)N^-4, c_d=[(B0+epsilon)^2/(2k)]^(1/3) N^-8/3, a_d=k c_d²+b_d²/c_d+epsilon N^-16/3. The fast continuous margin is order N^-16/3 while fast alias loss is O(N^-6)=o(N^-16/3); the slow constraint has positive order N^-4 margin since delta_N N^4->ell, and all Taylor and relative alias errors are smaller. This supplies the upper bound for every alpha and then for its unique D-minimizer. Send epsilon->0 after N. It works also for ell+D(alpha)<=0 by the positive epsilon in B. For the lower, take a near-optimal sequence, with h->0 by uniqueness at the undetuned optimum, a_d=O(N^-16/3) by the upper, and use the fast concavity and curvature argument of §2 to get c_d=O(N^-8/3), b_d=O(N^-4). The normalized slow scalar test has available work O(N^-4) and alias loss bounded below by a positive constant times sum d_i n_i^-4, even if some n_i remain bounded (the PSD resolvent denominator stays bounded for n_i>=1). Hence every count fraction is bounded below. Now the sharper slow expansion gives
$$
 \kappa b_d N^4\ge \ell+D(\alpha)+o(1)
$$
on any limiting fraction subsequence. If ell+D(alpha)>0, fast Schur gives the same lower minimization as §2, with delta replaced by (ell+D(alpha))N^-4. If ell+D(alpha)<=0, the nonnegative fast cost supplies the zero lower bound. Thus the effective scaled excess is J(ell+D0)_+^4/3. When ell>-D0 its strict dependence on D enforces the unique fractions.

**Transfer to arbitrary longitudinal layouts.** All the lower force-defect and upper equal-grid estimates of HIGHER_ORDER_DESIGN are uniform for delta in a sufficiently small closed interval: fixed finite carrier dimensions and indices, positive complementary gaps and low-mode restricted positivity by independence of disk port loads, uniform bounded budgets and strict feasibility, and uniform principal symbols from PRESTRESSED_DISK_SYMBOL. The slow d^load stays positive even though small. The necessary and sufficient effective tests with (1-eps)W and (1+eps)W therefore apply. For arbitrary stations pad each count by max(N_i,floor sqrt N) in the necessary test, changing total count by o(N); for the sufficient test use rounded grids, and decrease the chosen real count total by o(N) if needed. Replacing V_s,V_f by (1±eps) multiples changes D to (1±eps)D, and leaves the proof and bounds above valid. Let eps->0 after the limits; the map x->x_+^4/3 is continuous. This proves (3) for actual layouts and the count-fraction assertion without a quantitative rate of convergence of the physical symbols. Alternatively apply the uniform count-dilation squeeze with delta fixed at each N, tracking the changed scale ell. Subtract the continuous law (2), with its exact zero on delta<=0, to get the second line of (3).

## 4. The sharp sextic law on the strictly slack side

Define the fast coefficient functional and its unconstrained minimizer
$$
 F(\alpha)=b_0^2V_f\sum_i\alpha_i^{-6},\quad
 F_0=3^7 b_0^2 V_f,\quad \alpha^{eq}=(1/3,1/3,1/3).
$$
For the same detuning scale as (3), but ell<-D0 strictly, there is a finer leading law:
$$
 \boxed{K_N(\delta_N)-K_*(\delta_N)\sim
 N^{-6}\ \min_{\alpha_i>0,\ \sum\alpha_i=1,\ D(\alpha)\le-\ell} F(\alpha).} \tag{4}
$$
This is an attained unique strictly convex finite-dimensional minimization. It is explicitly characterized by positive roots of scalar monotone equations:
* If -ell>=D(alpha^eq)=81 b0²V_s(0), use equal counts and coefficient F0.
* If D0<-ell<D(alpha^eq), there is a unique minimizing alpha and positive multiplier mu for the active slow count constraint, with
$$
 6 b_0^2 V_f\alpha_i^{-7}+4\mu d_i\alpha_i^{-5}=\nu,\quad
 \sum_i\alpha_i=1,\quad \sum_i d_i\alpha_i^{-4}=-\ell.
$$
For a fixed mu>=0 solve the positive decreasing-in-alpha equations and the sum constraint by their unique nu; tune mu to the prescribed D. The multiplier is unique in the active interior range since the gradients of F and D cannot both be proportional to the all-ones vector except at their respective distinct unconstrained minimizers. More explicitly, if two multipliers give the same active minimizer, subtraction forces grad D to be proportional to ones; this would require alpha to be the D-minimizer, impossible when -ell>D0 and D active. Existence and strict decrease of D along the penalized minimizers in this range follow from the two optimality inequalities and strict convexity. As mu->infty D->D0 by comparison with its minimizer. This is a closed algebraic root characterization for the integer powers, not an elementary radical solution for all ell.

Proof: choose any positive fractions with strict D(alpha)<-ell, possible because ell<-D0. With effective fast alias W_f, setting each b_i=b0/(1-b0 V_f n_i^-6) makes the effective fast stiffness exactly b0 on each row, because adding scalar compliance V_f n_i^-6 is equivalent to the replacement b_i'=b_i/(1+b_i V_f n_i^-6). The slow continuous detuning margin is order N^-4, strictly dominates the slow alias plus O(N^-6) budget changes. Thus the full effective design is feasible, with cost F(alpha) N^-6(1+o(1)). Any minimizer with non-strict D constraint can be approximated by strict ones by convex interpolation toward the D-minimizer. For actual grid upper use (1+eps)W and strict D margin, then eps->0.

For the effective lower take near-optimal designs with a_d=O(N^-6), h->0 and continuous fast feasibility. The same curvature bounds now give c_d=O(N^-3), b_d=O(N^-9/2)=o(N^-4). The slow constraint implies all counts comparable to N and D(alpha)<=-ell, since its non-detuning linear work is o(N^-4). Alternatively comparable counts follow from the fast cost bound. By absorbing the scalar fast alias into b_i', fast feasibility implies sum b_i'>=3b0 from the exact continuous witness. Thus
$$
 \sum b_i-3b_0\ge\sum_i\frac{b_i^2V_f n_i^{-6}}{1+b_i V_f n_i^{-6}}.
$$
With b_i->b0 this gives the claimed coefficient for limiting alpha. For arbitrary actual layouts apply the padded-count necessary test with (1-eps)W. The same proof gives coefficient at least (1-eps)F(alpha) subject to (1-eps)D(alpha)<=-ell. Those sublevel sets stay in a compact interior simplex, so letting eps->0 gives the desired lower. Unique count allocation follows by compactness and strict convexity. No result at the transition ell=-D0 is inferred by continuity of (4): a physical symbol relative o(1) error times N^-4 can be larger than the scale needed for a sextic upper there. A quantitative second symbol expansion and a finer detuning specification are required at that point.

## 5. Fixed nonzero detuning and the small-detuning quartic coefficient

For fixed small negative delta, the slow constraint has strict slack at b0. The same fast scalar absorption with equal counts and the fast-only lower bound, transferred via count dilation, gives K_N(delta)-K_*(delta)~F0 N^-6. For fixed sufficiently small positive delta:
$$
 K_N(\delta)-K_*(\delta)\sim C_4(\delta)N^{-4},\qquad
 \boxed{C_4(\delta)\sim \tfrac43 J D_0\,\delta^{1/3}\quad(\delta\downarrow0).} \tag{5}
$$
This is an iterated limit, not a uniform expansion outside the joint scale of (3).

Details of the continuous dual and uniqueness: use the normalized two by two fast matrix f_f and scalar slow constraint f_s, with dual Y>=0 and y>=0 for the cost 3a_d. Slater holds uniformly by increasing all budgets at the undetuned optimum. The continuous optima converge to b0, are interior, and dual multipliers stay bounded: the dual objective equality at an optimum and a fixed strictly feasible comparison give a uniform trace bound. At delta=0 stationarity in a_d,b_d,c_d gives Y11+y=3, 2 Re Y12+kappa y=0, Y22=0. Hence Y=diag(3,0), y=0 (PSD enforces Y12=0). Every multiplier limit as delta->0 is this pair.

For small positive delta the fast multiplier is nonzero. If y=0, concavity and the KKT equations would certify a fast-only optimum at the same budgets. Its unique optimum b0 is slow-infeasible for delta>0, contradiction. The continuous fast matrix has one simple zero direction because complementary slackness with Y nonzero forces a kernel and its second eigenvalue is asymptotic to the positive c_d from §2. Its null vector in the normalized u,v basis is (1,-b_d/c_d+o(delta^{1/3})) up to normalization and sign. Every row of its full critical observation is nonzero near delta=0 by continuity from u. This gives uniqueness of the continuous budgets: if another optimum existed, testing the dual critical fields gives zero work on each positively charged field (nonnegative energies and stationarity imply the cost difference is their nonnegative weighted work). On the fast critical field the equality and full stationarity, subtracted at the two designs, give the independence-of-row-loads identity in INVERSE_MECHANICAL §3. All row traces are nonzero, so all budgets agree. Equivalently the scalar fast work has strictly negative Hessian along any nonzero budget variation near the optimum, since R_f is SPD and every row trace in the charged direction is nonzero; the supporting Lagrangian is strictly convex locally. The two scalar active gradient vectors are independent for small delta, as their limits are the nonproportional vectors |u_i|² and omega_i. Thus the multipliers are unique.

Write Y=y_f aa^* with unit fast null vector a and y_f->3. Stationarity in b_d uses the exact first derivative matrix [[0,1],[1,0]]+O(||h||) and partial_b f_s=kappa+O(||h||+delta). Hence
$$
 y\sim\frac{6 b_d}{\kappa c_d}
 \sim 6(2k)^{1/3}\kappa^{-4/3}\delta^{1/3}=\tfrac43 J\delta^{1/3}.
$$
The slow physical force is nonzero on every row for these small positive delta, while the fast carrier has identically zero slow observation. All the hypotheses of the fixed-row rectangular active-force theorem of RECTANGULAR_MIXED §8 now hold, with its two blocks mechanically independent (one harmonic). In normalized constraints the coefficient is
$$
 C_4(\delta)=y(\delta)\left(\sum_i d_i(\delta)^{1/5}\right)^5,
 \quad
 d_i(\delta)=V_s(\delta)|[U(b^*(\delta),R_s(\delta))T_s]_i|^2/|g_s(0)|^2.
$$
These d_i(delta) tend to d_i of §1. This establishes (5), including a positive coefficient, and limiting count fractions at fixed delta proportional to d_i(delta)^(1/5). No assumption of generic strict complementarity in arbitrary geometry is needed.

## 6. Quantitative implications for the specified six strips

For the exact transfer data in INVERSE_MECHANICAL, b0=1 N/mm, and using corrected prestressed V_s:
| quantity | approximate value |
|---|---:|
| k (mm/N) | 4.471556618097346e-5 |
| J (units (mm/N)^(1/3)) | .664471345512168 |
| D0 (N/mm) | 40.30476363322491 |
| D(equal) (N/mm) | 43.46691458439095 |
| V_f (mm/N) | 14454.59958683557 |
| J D0^(4/3) (N/mm) | 91.82298963714278 |
| F0 (N/mm) | 31612209.29640939 |
| (4/3) J D0 (units (N/mm)^(2/3)) | 35.7084806958918 |

The exact stress derivative from implicit tuning is
$$
 \boxed{\sigma_s'(0)=1/[b_0^2\partial_\sigma R_s^{\rm full}(\sigma_s(0),0)]>0.}
$$
The work identity for the derivative of the inverse also gives sigma_s'=|g_s|²/G(critical field) with unit negative free amplitude. The numerical transfer gives 2.45165794739680385029e-6 MPa/(N/mm), so the stress detuning corresponding to |ell|=D0 has scale \(9.88134940793455\,10^{-5}N^{-4}\) MPa. At N=100 it is about 9.88e-13 MPa, at N=750 about 3.12e-16 MPa. These are evaluations of a mathematically defined crossover scale, NOT guaranteed tolerances for real fabrication or measurement. Generic perturbations can change more than this single scalar. Printed approximate stresses are not an exact tuned specification.

Moreover even at delta=0 the fast-only optimal excess is F0 N^-6(1+o(1)), which is an asymptotic lower comparison for the full problem. Comparing the two leading terms formally gives equality at \(N=(F_0/(JD_0^{4/3}))^{3/2}\), about 2.02e8. This is not a finite-N crossover certificate, since the two asymptotic errors have not been quantified; it illustrates the very large disparity of constants in this particular construction. The finite effective problem does have the exact fast absorption lower bound in §4 for every count, independent of slow detuning, but its leading-equivalence to actual layouts has no explicit finite-N rate.

If a nonoverlap restriction is imposed on disks along each prescribed row, N<=3 floor(L/(2a))=750. Then the literal fixed-footprint N->infty limit is inadmissible. The fractional law is a mathematical existence result for the permitted distributed-observation model; neither this coefficient comparison nor the tiny stress scales establish an observable fractional regime for conventional devices. Shrinking the footprint or altering the permanent beds changes the asymptotic problem. No such parameter is varied silently.

## 7. Verification and remaining scope

The new small tests use normalized analytical carrier matrices for recovery and the exact inverse transfer data for the stress conversion. They are not full discrete optimization, intervals, a fabricated structure or FE. Equations (3) and (4) are rigorous leading limits, not fits to the finite matrices. The boundary ell=-D0, perturbations that couple the two families or rotate the fast kernel, and the fully free transverse problem remain separate. The self-equilibrated ordinary screw problem is addressed by the compatible-field obstruction in SELF_EQUILIBRATED_CEILING, not claimed to be solved by this detuning analysis.

### Numerical constrained allocation example

At ell=-42 N/mm the constraint is active (D0<42<D(equal)). Evaluation of the monotone root equations in §4 gives alpha approximately (.34304343341710,.32337389912224,.33358266746066), and F approximately 32000835.37770314 N/mm. A sixth regression checks these KKT equations and the cost against the equal-count and D-minimizing counts. The initial synthetic joint recovery test with charged-diagonal scaled margin .1 failed at N=4096; the fast N^-6 loss was still too large. The final margin 3 yields feasible recoveries at N=4096,65536,1048576 and the test compares to the corresponding limiting cost including the added margin 9. The proof sends the margin to zero after N grows. Six new and twenty recent tests passed together (26/26); see verification/TEST_RESULTS.md. No finite-N exact optimum or interval proof follows from this recovery test.

## Finer inner-boundary resolution

INNER_DETUNING now resolves the exact boundary path and its N^-9/2 detuning neighborhood. For h<=-H* the arbitrary-layout coefficient is F* at scale N^-6. For h>-H* the exact grid result is proved but the sharp arbitrary-layout coefficient is not yet determined. This supersedes the open status of the exact boundary path in §§4,7 only with the stated finer detuning specification. A sequence merely satisfying delta_N N^4->-D0 may have an uncontrolled larger residual. No fixed-relative count squeeze is used as a finer-order theorem.

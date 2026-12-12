# A strict all-load placement counterexample: singular positive edge clearance

Continuation of [ALL_LOAD_PLACEMENT](ALL_LOAD_PLACEMENT.md) at 88d6dee. This resolves the universal yes/no question negatively in the original scalar Kirchhoff–Love model: there is a class of strictly positive permitted clearances for which the extreme pair is globally optimal near onset and strictly suboptimal at an attainable higher stress. The mechanism is a moment release at the physical overlap edge. The example does not settle the original 5 or 10 mm clearance cases, the first transition value at a particular clearance, or the optimal support cardinality. Boundary connectors are used only to construct a singular limiting trial, never as an admissible positive-clearance design.

## 1. Exact compatible spectrum

Let \(\sigma_C\) be the first Rayleigh stress of the subspace \(g=0\) on the entire overlap. In this subspace the two sheets are represented by a single transverse field on the union, with thickness multiplicity \(n(s)=2\) on \(|s|<c=o/2\) and \(n(s)=1\) on \(c<|s|<A=b-o/2\). Here \(s=y-o/2\), \(\ell=A-c=b-o\). For the longitudinal fundamental \(q=2\pi/L\) the exact quotient is
\[
 \sigma_C=\min_W\frac{D_s\int_{-A}^A n[|W''-\nu q^2W|^2+2(1-\nu)q^2|W'|^2+(1-\nu^2)q^4|W|^2]\,ds}
 {tq^2\int_{-A}^A n|W|^2\,ds}.
 \tag{E1}
\]
The full compatible problem reduces to this block if it lies below all higher longitudinal harmonics, as follows from the constant trial and \(4(1-\nu^2)>1\). The zero harmonic has no geometric work. A sufficient screen for the simple even first transverse field is
\[
 \frac{D_s}{t}\left[(1-\nu^2)q^2+(1-\nu)(\pi/(2A))^2\right]>D_s q^2/t .
\]
Indeed on the weighted-mean-zero subspace, \(\int nW^2\le2(2A/\pi)^2\int |W'|^2\le2(2A/\pi)^2\int n|W'|^2\), by minimizing the constant subtraction in weighted norm, then applying ordinary Poincare. Min-max gives the second-level bound. Reflection and simplicity give an even first field with nonzero weighted mean.

Use the physical state \((W,W',W'',W''')^T\), generator
\[
 {\cal T}_\sigma=\begin{pmatrix}
 0&1&0&0\\0&0&1&0\\0&0&0&1\\
 \sigma tq^2/D_s-q^4&0&2q^2&0
 \end{pmatrix}.
\]
At the right interface the displacement and slope are continuous, and multiplicity-weighted moment and shear are continuous. Define
\[
 J=\begin{pmatrix}1&0&0&0\\0&1&0&0\\-\nu q^2&0&2&0\\0&-(2-\nu)q^2&0&2\end{pmatrix},\qquad
 U=(e_1,e_3),\qquad
 F=\begin{pmatrix}-\nu q^2&0&1&0\\0&-(2-\nu)q^2&0&1\end{pmatrix}.
\]
The determinant equation is
\[
 \boxed{\det[F e^{\ell{\cal T}_\sigma}J e^{c{\cal T}_\sigma}U]=0.}\tag{E2}
\]
Select the first eigenvalue with the above screen. A null vector gives the even compatible field, with \(W(0)=1\) when this normalization is available. The critical compatible field \(u_C\) has both sheet displacements equal to \(W(s)\cos qx\) on the overlap, and the continued W on each wing. The per-sheet moment at the overlap edge is
\[
 M_C=D_s[W''(c^-)-\nu q^2W(c)] . \tag{E3}
\]
It is the moment on the central side, not the multiplicity-weighted moment. The physical free edge of either separate sheet is not forced to have zero moment in the compatible *subspace*: the equality constraint supplies a reaction.

## 2. Nonzero moment for an open long-wave class

For every fixed \(0<o<b\), \(0<\nu<1/2\), the first compatible eigenfunction is simple even at sufficiently small positive q by the screen above. Write \(z=q^2\). On the even subspace, the zero-q bending form has only the constant kernel and is coercive on its weighted-mean-zero complement. The analytic implicit-function theorem for the normalized weak eigenproblem (or simple isolated eigenvalue perturbation) gives an expansion in z of the eigenfield and elastic eigenvalue near zero. Normalize \(W(0)=1\), which is nonzero near the constant solution. The completed square and the trial \(1+\nu z s^2/2\) imply \(\sigma_C t/(D_s z)=1-\nu^2+O(z)\). The first weak correction gives \(W_2''=\nu\) (even and with normalization), hence
\[
 W=1+\nu z s^2/2+z^2 W_4(s)+O(z^3).
\]
The expansion holds for the one-sided derivative traces by the analytic transfer on each region. On each region the ODE gives \(W_4''''=2\nu-\nu^2\). The order-z² shear coefficient \(W_4'''-(2-\nu)\nu s\) is therefore constant on each region, zero at the outer free end, and zero across the interface by weighted continuity. The derivative of the moment coefficient \(W_4''-\nu^2 s^2/2\) is \(2\nu(1-\nu)s\). The outer free moment is zero and the inner per-sheet moment is half the outer one at c. Consequently
\[
 \boxed{M_C=-\tfrac12 D_s\nu(1-\nu)(A^2-c^2)q^4+O(q^6)<0}
 \tag{E4}
\]
for all sufficiently small q. The sign is strict because \(A^2-c^2=b(b-o)>0\). This proves a whole class, not a tuned single geometry.

For these long waves the original free shape has \(\Delta_0,\Delta_\epsilon=O(q)\), \(\Sigma_0,\Sigma_\epsilon=O(q^{-1})\) under \(tq^2\int\phi^2=1\), by the same even free-strip expansion. Thus both onset inequalities (5) hold for all sufficiently small q uniformly for \(0<\epsilon\le o/4\). The all-design odd screen in ALL_LOAD_PLACEMENT also holds there: \(S_{\min}^2\asymp q^{-2}\), \(\beta=O(q^2)\), \(d_U=O(q^2)\), and \(A_1^2=O(q^{-2})\), using the compatible ceiling bound \(d_U=\sigma_C-\sigma_0\) or the constant-trial upper bound. The clamped-strip sufficient screen of (F10) holds for long waves.

## 3. A global admissible trial that releases the moment

Define the mathematical boundary-only invisible stress \(\sigma_E\) by minimizing the original full cone Rayleigh quotient subject to \(g(x,0)=g(x,o)=0\), with no constraint on the interior gap. These are limiting observation lines, not allowed installations. In general \(\sigma_E\le\sigma_C\). It is strictly above \(\sigma_0\) under the original simple fundamental assumption: a zero-energy free critical field would have zero fundamental gap amplitudes at both endpoints, which require both sheet amplitudes zero since \(\Delta_0>0,\Sigma_0>0\); relative affine gap is then also zero. Coercivity with the two distinct endpoint traces and compactness at G=1 imply a minimizing field exists and exclude equality.

Suppose \(M_C\ne0\) at the left overlap edge (by even reflection its value is (E3)). Choose \(0<h\le o/2\), and define \(f(y)=y(1-y/h)^2\) on \([0,h]\), zero above h. This C¹ piecewise polynomial is nonnegative. Define a field variation on the whole plates by \(v_1=0\), \(v_2=-f(y)[1+s_0\cos(qx)]\) on the second sheet, with \(s_0=-\operatorname{sign}M_C\). The field is H², the outer physical edge remains free, the gap is nonnegative everywhere, and the gap vanishes on both overlap endpoints. In particular this is NOT just an interior polynomial satisfying a local ODE. It is an admissible full-domain trial with matching displacement and slope at the end of its support. With \(Q_C=B-\sigma_C G\), integration by parts on sheet 2 gives the exact cross term
\[
 Q_C(u_C,v)=s_0\,L M_C/2=-L|M_C|/2=-C .
 \tag{E5}
\]
The bulk term vanishes by the compatible eigen-equation, the value variation at the left edge is zero, its slope variation is \(-s_0\cos(qx)\) plus a mean, and the common mean does not contribute. The sign is from the left endpoint integration term \(-D_s(W''-\nu q^2W)v_2'\). The nonzero moment is released by permitting an inward gap slope at the overlap boundary; the nonnegative mean opening ensures feasibility for all phases.

Let \(u_T=u_C+\alpha v\), with any sufficiently small positive \(\alpha\), for example \(\alpha=C/(C+|Q_C[v]|)\). Then
\[
 Q_C[u_T]=-2\alpha C+\alpha^2Q_C[v]\le-\alpha C<0 .
\]
The work of v is explicit using \(I_0=\int f^2=h^3/105\), \(I_1=\int(f')^2=2h/15\), \(I_2=\int(f'')^2=4/h\), and \(\int ff''=-I_1\):
\[
 Q_C[v]=L D_s I_2+\tfrac L2[D_s(I_2+2q^2 I_1+q^4 I_0)-\sigma_C t q^2 I_0].
\]
The sine/cosine phase factor is 1/2, the mean bending factor is 1. Hence the exact trial quotient \(\sigma_T=B[u_T]/G[u_T]\) is below \(\sigma_C\), and
\[
 \boxed{\sigma_0<\sigma_E\le\sigma_T<\sigma_C.}\tag{E6}
\]
All integrals involving W are integrations of matrix exponentials or their products, and polynomial factors; they admit convergent analytic evaluation. No contact pressure or equilibrium for the trial is assumed: negative target work of an admissible trial suffices for a necessary stiffness budget.

## 4. Strict loss at strictly positive clearance

Choose any \(\sigma_T<\sigma_*<\sigma_+<\sigma_C\). At the original two extreme rows \(\epsilon,o-\epsilon\), with \(0<\epsilon<h\) and \(\epsilon<o-h\), the gap of \(u_T\) is supported only on the first row. Its mean square is \(3\alpha^2 f(\epsilon)^2/2\). The equal-row budget \(K_R\) must therefore obey
\[
 \boxed{K_R(\sigma_*,\epsilon)\ge
 \frac{4[-Q_{\sigma_*}[u_T]]}{3\alpha^2 f(\epsilon)^2}
 \ge\frac{C_*}{\epsilon^2},\qquad C_*=\frac{4[-Q_{\sigma_*}[u_T]]}{3\alpha^2}>0 .}\tag{E7}
\]
Unequal longitudinally uniform row budgets cannot lower the optimum supported at those extreme lines: averaging any such design with its reflection preserves feasibility and total mass. Longitudinal translation averaging gives the same fact for nonuniform measures on those lines.

In contrast, a finite uniform areal spring density \(\kappa\) on the entire overlap stabilizes even the bilateral model at \(\sigma_+<\sigma_C\). The following explicit bound establishes this without a limiting compactness argument and also quantifies the trimmed design. The density on the full overlap is an auxiliary design; the actual competitor is trimmed to the permitted strip.

### Explicit sufficient area density

On the m=1 transverse block normalize \(G=tq^2\sum_i\int|W_i|^2=1\), removing common longitudinal factors. Suppose \(B+\kappa\|g\|_2^2\le\sigma_+\) with unrestricted bilateral g. Then \(\|g\|_2\le R=\sqrt{\sigma_+/\kappa}\), and \(\|g''\|_2\le Z=\sqrt{2\sigma_+/[D_s(1-\nu)]}\) by the bending form. For any \(0<H\le o/2\), exact affine reproduction using the linear weights \((4-6y/H)/H\), \((-6+12y/H)/H^2\) on the endpoint interval, and the integrated Taylor remainder, gives the trace bounds at either endpoint
\[
 |g|\le a_H=2R/\sqrt H+H^{3/2}Z/\sqrt3,\qquad
 |g'|\le b_H=\sqrt{12}R/H^{3/2}+\sqrt H Z.
\]
Indeed the remainder after subtracting value and slope has L² norm at most \(H^2 Z/\sqrt{12}\); the two weight norms are \(2/\sqrt H\) and \(\sqrt{12}/H^{3/2}\). The result holds for complex Fourier coefficients.

Replace both sheets on the overlap by their average. On each outer wing glue to this common field by adding a cubic Hermite lift with value and slope coefficients of absolute magnitude at most \(a_H/2,b_H/2\), and zero correction and derivative at the outer end. The two shape functions along a wing of length \(\ell\) are \(1-3z^2+2z^3\), \(\ell(z-2z^2+z^3)\), \(z\in[0,1]\). Their squared norms of order 0,1,2 are, respectively,
\[
 (13\ell/35,\ 6/(5\ell),\ 12/\ell^3),\qquad
 (\ell^3/105,\ 2\ell/15,\ 4/\ell).
\]
Define elastic norm bounds \(B_0,B_1\) and geometric norms \(G_0,G_1\) for these functions by
\[
 B_j^2=D_s[(1+\nu)(I_{2j}+q^4 I_{0j})+2(1-\nu)q^2 I_{1j}],\quad
 G_j^2=tq^2 I_{0j}.
\]
Here \(I_{ij}\) denotes the displayed squared norm of derivative i of shape j. The combined norm of both lifts is bounded by \(a_H B_0+b_H B_1\) and \(a_H G_0+b_H G_1\) (using the conservative factor 1 rather than \(1/\sqrt2\)). Replacing overlap by the mean reduces B by nonnegative gap work and reduces G by exactly \(tq^2\|g\|_2^2/2\). Triangle inequalities give for the compatible glued field
\[
 \sqrt{B_C}\le\sqrt{\sigma_+}+a_H B_0+b_H B_1,\qquad
 \sqrt{G_C}\ge1-tq^2R^2/2-a_H G_0-b_H G_1.
\]
Use any rigorous lower stress \(\underline\sigma_C\le\sigma_C\) with \(\underline\sigma_C>\sigma_+\). Put \(\Delta=\sqrt{\underline\sigma_C}-\sqrt{\sigma_+}\) and \(C_j=B_j+\sqrt{\underline\sigma_C}G_j\). If
\[
 C_0 a_H+C_1 b_H+\sqrt{\underline\sigma_C}\,tq^2R^2/2<\Delta
\]
with \(tq^2R^2/2<1\), then \(\sqrt{B_C}<\sqrt{\underline\sigma_C}\sqrt{G_C}\), a contradiction. One explicit choice is
\[
 H=\min\left\{o/2,(\sqrt3\Delta/(8ZC_0))^{2/3},(\Delta/(8ZC_1))^2\right\},
\]
\[
 R=\min\left\{\frac{\Delta}{4(2C_0/\sqrt H+\sqrt{12}C_1/H^{3/2})},
 \sqrt{\frac{\Delta}{2tq^2\sqrt{\underline\sigma_C}}}\right\},
 \quad\boxed{\kappa=\sigma_+/R^2.}\tag{E8}
\]
The curvature contribution is at most \(\Delta/4\), the linear-in-R contribution at most \(\Delta/4\), and the squared-R contribution at most \(\Delta/4\), leaving a strict margin. A sharper finite matrix alternative is to take \(\kappa\) above the largest zero of the m=1 characteristic determinant of the uniform-area coupled two-plate system: advance a free initial state on sheet 1 over its left wing, propagate both free-start states over the overlap with the eight-by-eight generator obtained by adding the relative penalty \(\kappa(W_i-W_j)\) in each plate ODE, then impose sheet 1 free moment/shear at the overlap end and sheet 2 free moment/shear after its right wing. Monotone penalty convergence and positivity on the fully compatible subspace ensure a finite largest root. Formula (E8) is more conservative but contains no further spectral search. Higher m have positive Q below the constant-trial level; m=0 has G=0 and nonnegative elastic and spring work. Thus the bilateral full-area form is stable at \(\sigma_+\).

### Trimming to the actual positive-clearance strip

For the fundamental block the simple 1D trace estimate gives \(\sup|g|^2\le4\sum_i(\|W_i\|^2/b+b\|W_i'\|^2)\). The loss of areal spring work from the two removed collars is therefore at most \(\kappa\epsilon(C_B B+C_G G)\), where
\[
 C_B=\frac{4b}{(1-\nu)D_sq^2},\qquad C_G=\frac8{btq^2}.
\]
The full-area elastic-plus-spring form is at least both B and \(\sigma_+G\). Take their convex combination with weight \(\theta=(\sigma_+-\sigma_*)/(2\sigma_+)\) on B, and let \(r_*=(\sigma_+-\sigma_*)/2\). The trimmed target form is bounded below by
\[
 (\theta-\kappa\epsilon C_B)B+(r_*-\kappa\epsilon C_G)G.
\]
The higher harmonics and zero harmonic remain stable independently. Consequently the following explicit positive sufficient clearance gives a feasible competitor with strict stress margin at the target and strictly lower budget than every design confined to the extreme pair:
\[
 \boxed{\epsilon_*=\min\left\{h/2,o/4,\frac{\theta}{2\kappa C_B},
 \frac{r_*}{2\kappa C_G},\sqrt{\frac{C_*}{2\kappa L o}}\right\}.}\tag{E9}
\]
For every \(0<\epsilon\le\epsilon_*\) the competitor is the uniform area density \(\kappa\) on the *permitted* strip with budget at most \(\kappa L o\), whereas \(K_R\ge C_*/\epsilon^2\ge2\kappa L o\). In particular
\[
 \boxed{K_P(\sigma_*,\epsilon)<K_R(\sigma_*,\epsilon)<\infty .}\tag{E10}
\]
Finiteness of \(K_R\) follows from the common invisible ceiling theorem (F10), applicable under its clamped-strip screen; the strict competitor margin ensures the target is strictly below that ceiling. For geometries satisfying the onset hypotheses at this clearance, optimality initially holds, so an actual first end of the initial optimal interval exists strictly below the ceiling. Under the all-range odd screen the critical orbit is unique up to phase and scale; by (F3) there must be a permitted interior y with \(\psi_d(y)>\psi_d(\epsilon)\) at the exhibited target. This is a proof of strict exposure violation for the actual critical field, without solving that field. It is not an approximate local gap profile.

## 5. Noncommuting limits and a general transition bound

For every positive clearance under the (F10) screen the row and strip invisible ceilings coincide. As \(\epsilon\downarrow0\), the strip-invisible subspaces with full nonpenetration shrink to the fully compatible subspace. Their minima increase to \(\sigma_C\), by compactness at G=1: all constraints include a fixed interior pair for small clearance, giving uniform affine control; trace compactness extends equality to the full overlap in the limit. At zero clearance, the two boundary lines alone constrain only the endpoint *values*, not the inward normal derivatives, and the ceiling is \(\sigma_E<\sigma_C\) by (E6). The fixed finite row-stiffness critical stress is continuous as \(\epsilon\to0\): row work converges in form norm on H² by uniform trace continuity, and affine control is uniform near the two distinct endpoints. Coercivity and compactness at G=1 give continuity of the infimum. The penalty-to-invisible-limit argument is the same as in (F10). Hence
\[
 \boxed{\lim_{\epsilon\downarrow0}\lim_{\Lambda\to\infty}\sigma_R(\Lambda,\epsilon)=\sigma_C>
 \sigma_E=\lim_{\Lambda\to\infty}\lim_{\epsilon\downarrow0}\sigma_R(\Lambda,\epsilon).}\tag{E11}
\]
This is the singular-clearance mechanism, not a change of the original fixed-positive-clearance count limit.

More generally, for every fixed \(\sigma_*\in(\sigma_E,\sigma_C)\), the row-invisible minimizer at zero clearance has strictly negative target work and its row work tends to zero as clearance tends to zero. Thus \(K_R(\sigma_*,\epsilon)\to\infty\), while the explicit trimmed-area bound (E8) gives uniformly bounded \(K_P\). The \(\epsilon^{-2}\) rate in (E7) is proved for the particular smooth trial and targets above \(\sigma_T\); a universal rate for every target above \(\sigma_E\) is not asserted. The common ceilings for sufficiently small positive clearance exceed any such fixed target. It follows
\[
 \boxed{\limsup_{\epsilon\downarrow0}d_{\rm end}(\epsilon)\le\sigma_E-\sigma_0<\sigma_C-\sigma_0
 =\lim_{\epsilon\downarrow0}d_{\rm inv}(\epsilon).}\tag{E12}
\]
The onset interval at each clearance is positive. No lower limit matching (E12), uniqueness of the transition, or exact value of \(\sigma_E\) is asserted. Even an alternative *pair* of inward rows can beat the extreme pair: choose a fixed positive clearance \(\eta\) sufficiently small that its common invisible ceiling exceeds the target; that pair has a finite target budget independent of smaller allowed clearances \(\epsilon<\eta\). The extreme pair's budget diverges, so it eventually loses. Thus the theorem disproves the universal extreme-pair assertion but does not prove that three or more distinct rows are indispensable.

## 6. Directed checks in the original dimensional sheet geometry

[edge_clearance_transition.py](../verification/analytical_validation/edge_clearance_transition.py) uses the original free-mode interval constants (65 digits) and independently encloses the compatible determinant using a dimensionless coordinate s/b and 96 Taylor terms. The matrix exponential remainder in infinity norm is at most \(e^r r^{97}/97!\), \(r=\|x{\cal T}\|_\infty\) for the scaled matrix. Rational bisection brackets the compatible first root, with the weighted Poincare and higher-harmonic screens checked. The edge moment is then evaluated without an extrapolated derivative. Polynomial trial work is exact up to interval arithmetic; an absolute Taylor coefficient sum bounds the compatible displacement uniformly, giving an upper bound on \(G[u_T]\). In the two cases use h=o/2, positive \(\alpha=10^{-6}\), and \(s_0=1\). The printed upper bound on G is not an enclosure of its actual value.

| o (mm) | compatible stress (MPa) | per-sheet moment at overlap edge, W(0)=1 mm | lower bound \(\sigma_C-\sigma_T\) (MPa) |
|---|---|---|---:|
|20|[1.514999285718673951,1.514999285718673952]|[-0.1394281235659064,-0.1394281235659063]|0.000009816119021426|
|40|[1.510064687761057988,1.510064687761057989]|[-0.1263068449559065,-0.1263068449559064]|0.000010464746267609|

All other parameters are those of the manuscript: E=200000 MPa, nu=0.3, t=1.5 mm, b=150 mm, L=1000 mm. These compatible stresses are tighter *upper bounds* for every positive-clearance invisible ceiling than the earlier quadratic trial (F11); they are not the actual positive-clearance ceiling. They are exact compatible-subspace roots independent of the selected clearance.

For o=20 the fixed target is 1.514995 MPa, the auxiliary bilateral target 1.514997 MPa, and the lower compatible root used in (E8) is 1.514999285718673950 MPa. The trial target work has upper bound -0.000057656630421666 in the stated normalization. Formula (E7) gives \(K_R\ge 76875507.22888863/\epsilon^2\) in N/mm with epsilon in mm. Formula (E8) selects a very conservative areal density about \(2.424\times10^{57}\) N/mm³. The code checks all trimming inequalities and strict budget comparison at the exact positive decimal \(\epsilon=10^{-67}\) mm and thus for every smaller positive clearance (the computed sufficient threshold is about \(2.29\times10^{-67}\) mm). This is a mathematical existence certificate, NOT a physical fastener clearance or a practical prediction; the huge density and tiny clearance come from crude trace-lift estimates. Both onset inequalities and the all-range odd screen are checked uniformly for \(0<\epsilon\le o/4\) using \(\rho\ge1/2,\beta\le3\Delta_0^2\) and \(S_{\min}\), with positive odd margin exceeding 457.343335641170. The (F10) clamped screen follows from the original width screen for this geometry. Hence actual strict loss of exposure optimality at an attainable target follows, not merely a negative trial at an unachievable target.

Run from verification/analytical_validation, without -O:
~~~sh
python -B edge_clearance_transition.py
~~~
[Raw directed output](../verification/analytical_validation/edge_clearance_transition_results.txt). An initial determinant bracket used a high endpoint exceeding the constant-trial screen and was rejected; the bracket was reduced to 1.60 MPa. An initial explicit clearance 1e-60 exceeded the conservative threshold and was rejected; 1e-67 passes. No data were altered to obtain a prescribed transition. No critical-pressure calculation, exact d_end at any given clearance, full branch continuation, old regression suite, FE or experiment was run.

**Resolution and limits.** The universal comparison inequality for every positive clearance and every attainable target is false even in the original identical periodic scalar model. This is a global admissible-field/feasible-design counterexample, and a general analytic nonzero-moment theorem covering an open long-wave class. It does not contradict the near-onset theorem or fixed-clearance N^-3 law. In particular the previous cases epsilon=5 and 10 mm remain unresolved as to their first transition, and the extreme small-clearance explicit certificate is not an experimentally usable regime. A sharper estimate, a full-field continuation, or a further comparison theorem restricted to finite practical clearances would be needed for those questions.

## Subsequent sharp clearance law

[SINGULAR_CLEARANCE_LAW.md](SINGULAR_CLEARANCE_LAW.md) strengthens (E7) and the all-target divergence statement: for every fixed sigma_E<sigma<sigma_C, epsilon² K_R tends to the strictly positive finite coefficient 2L kappa_star of an exact full-cone inward-slope penalty. The global budget converges to its full-overlap optimum. The coefficient has two-sided closed-limit representations and directed bilateral/feasible-trial bounds. The precise first-transition location, including at the original 5 and 10 mm clearances, is not implied.

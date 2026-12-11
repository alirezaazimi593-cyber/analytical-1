# Unilateral contact — stages 53 and 54

## Model and assumptions
Two identical periodic Kirchhoff–Love plates \(I_1=[0,b]\), \(I_2=[b-o,2b-o]\), both longitudinal edges free. Overlap \(Y_-=b-o,Y_+=b\). Actual rows \(y_\pm=Y_\pm\mp\epsilon\), interpreted as \(y_-=Y_-+\epsilon,y_+=Y_+-\epsilon\), ε>0. The ε=0 result denotes an infimum on the closure. Contact cone \(g=w_1-w_2\ge0\) over the entire overlap. Initially touching, no friction or initial contact pressure; maintain relative affine freedoms. Common rigid gauges removed. The first free-plate harmonic \(q=2\pi/L\) has simple even transverse mode and a positive gap to the complement.

## Leading mode and budget (stage 53)
Normalize \(tq^2\int_{-b/2}^{b/2}\phi^2=1\).
\(\chi=\sigma_0t/(Dq^2)\), \(r_\pm=q\sqrt{1\pm\sqrt{\chi}}\).
\(\phi=c_+\cosh(r_+s)+c_-\cosh(r_-s)\). Free moment fixes \(c_+/c_-=-[(r_-^2-\nu q^2)\cosh(r_-b/2)]/[(r_+^2-\nu q^2)\cosh(r_+b/2)]\); free shear gives the remaining transcendental characteristic equation. For 0<ν<1/2, 1−ν²≤χ<1 and the even ground mode increases for s>0 under the stated hypotheses.
Define \(\Delta_0=\phi(b/2)-\phi(b/2-o)\), \(\Delta_\epsilon=\phi(b/2-\epsilon)-\phi(b/2-o+\epsilon)\), \(\Sigma_0=\phi(b/2)+\phi(b/2-o)\), \(\mathfrak b=2\Delta_0^2+\Delta_\epsilon^2\), d=σ_target−σ0.
Critical fields have complex amplitudes a1,a2 and an affine relative gap \(\ell(y)\); with \(z=a_1\phi_1-a_2\phi_2\),
$$ g=\ell+\Re(ze^{iqx})\ge0\ \Longleftrightarrow\ \ell(y)\ge|z(y)|. $$
\(G=L(|a_1|^2+|a_2|^2)/2\). Each line of stiffness Λ stores \(L\Lambda(\ell^2+|z|^2/2)\). Witness \(a_1=a_2=1,\ell=\Delta_0\) and averaging longitudinal phase gives global lower bound \(K\ge2Ld/\mathfrak b\); bilateral lower bound \(2Ld/\Delta_\epsilon^2\).
Using \(a_S=(a_1+a_2)/\sqrt2,a_A=(a_1-a_2)/\sqrt2\), endpoint sum of |z|² = Δ0²|a_S|²+Σ0²|a_A|². Affine interpolation gives \(\ell(y_-)^2+\ell(y_+)^2\ge\Delta_0^2|a_S|^2+(1-2\epsilon/o)^2\Sigma_0^2|a_A|^2\). If \((1-2\epsilon/o)\Sigma_0\ge\Delta_0\), equal rows give sharp reduced minimum \(S/G=\Lambda\mathfrak b\).
Use complementary coercivity \(Q_b[v]\ge c_0\|v\|_{H^2}^2\), Q_b=B−σ0G, and H²→C⁰; add relative constant \(\|Cv\|_\infty\) to make the projected critical field admissible. Completing the square yields a sufficient condition \(\Lambda\mathfrak b-C_2\Lambda^2\ge d\). Thus under the model hypotheses
$$ K_{\infty,\mathcal K}^\star=2Ld/\mathfrak b+O(d^2),\quad K_{\infty,b}^\star=2Ld/\Delta_\epsilon^2+O(d^2). $$
Ratio tends to Δε²/𝔟 (1/3 only when clearance tends to zero). Three equal equispaced points per row integrate the square of an affine-plus-fundamental sinusoid exactly (harmonics 0,±1,±2); six suffice for leading order, not proved minimal. For N≥6 reported \(0\le K_N-K_\infty\le Cd^2\). Uniformity depends on assumptions.

## Fixed target exact constrained reduction
For a negative spectral subspace E and stable F, write \(Q_\mu(Ea+v)=a^TAa+2\langle La,v\rangle+\langle Hv,v\rangle\) with H coercive including relative affine modes. Let \(v_0=-H^{-1}La,\ S_E=A-L^*H^{-1}L,\ g_0=C(Ea+v_0)\).
$$ \Phi(a)=a^TS_Ea+\inf_{w\in F:g_0+C_Fw\ge0}\|w\|_H^2. $$
Slater via relative constant gives a nonnegative measure pressure p, \(w=H^{-1}C_F^*p\), \(g=g_0+\mathscr R_cp,\ \mathscr R_c=C_F H^{-1}C_F^*\), \(\langle p,g\rangle=0\).
$$ \Phi(a)=a^TS_Ea+\sup_{p\ge0}[-2\langle p,g_0\rangle-\langle p,\mathscr R_cp\rangle]. $$
Stability iff Φ(a)≥0 for all a. This is an exact reduction, not an explicit solution of the unknown active set. In reference p=4 real unstable directions at 1.51 MPa (reported); common phase symmetry reduces normalized amplitude search to two parameters.

## Contact and discretization at fixed target
For separated continuous rows, constrained minimizers u_a with fixed unstable projection give \(Q_\mu[u_a+w]\ge\Phi(a)+H[w]\) for admissible fields. Complementarity \(g_a=0\) on pressure support, pressure mass bounded by testing constant relative opening. Green symbol bounds \(|G_k(y,z)|\le C|k|^{-3}(1+|k||y-z|)^2e^{-c|k||y-z|}\), \(|\partial_qG_q|\le C|q|^{-4}\). Hence \(\widehat g=O(k^{-3})\); convolution for g² and complementarity cancel the leading local pressure term, using H² Hölder continuity, giving proposed uniform \(\widehat{g^2}=o(k^{-3})\). Trapezoidal error then o(h³). Cross residual \(\ell_{a,N}=(S_N-S_\mu)(u_a,\cdot)\) reportedly satisfies
$$ \|\ell_{a,N}\|_{H^{-1}}^2=\sum_r\Lambda_r^2H_r h_r^3/D_{r,r}\int g_{a,r}^2dx+o(N^{-3}). $$
Correct line stiffness by \(\Lambda_r^2H_r h_r^3/D_{r,r}+o(N^{-3})\) to offset relaxation, assuming strict reinforcement possible and critical fields observable. Matching lower bound requires uniform Blaschke localization, strict witness, support concentration \(1-\Psi\ge c\,\mathrm{dist}^\gamma,0<\gamma<3\), and the global proof. Do not declare this unconditional.

## Second-order onset (stage 54)
Choose \(u_0=(\phi_1\cos qx+\Delta_0/2,\phi_2\cos qx-\Delta_0/2)\) with G[u0]=L. Gap g0=Δ0+(φ1−φ2)cos qx. Contact limit points \(P_-=(0,Y_-),P_+=(L/2,Y_+)\). Pressure divided by d tends to \(p_1=L\lambda_1\Delta_0(\delta_{P_-}+\delta_{P_+})\) with λ1=1/𝔟.
\(T(u,v)=\sum_{\pm}\int g_u(x,y_\pm)g_v(x,y_\pm)dx\).
$$ f(v)=\lambda_1 T(u_0,v)-G(u_0,v)-\langle p_1,Cv\rangle. $$
It annihilates E and relative affine kernel Z by stationarity. For v in stable F choose affine r_v with gap equal to −Cv(P_−),−Cv(P_+) at overlap endpoints. Then tangent constraints at contact points vanish without B or G cost; a further o(d) constant shift ensures feasibility. Minimize \(H_b[v]+2f(v)\), \(H_b=Q_b|_F\), to get \(v_1=-H_b^{-1}f,\ \mathcal J=\langle f,H_b^{-1}f\rangle\).
$$ \Lambda_\star(d)=d/\mathfrak b+\mathcal Jd^2/(L\mathfrak b)+o(d^2),\quad K_{2R}=2Ld/\mathfrak b+2\mathcal Jd^2/\mathfrak b+o(d^2). $$
Matching lower bound needs compactness, control of mode mixing, uniform remainder. To promote to global optimum, use exact critical fields translated and reflected: \(\Psi_d(y)=(2L)^{-1}\int[g_d(x,y)^2+g_d(x,Y_-+Y_+-y)^2]dx\). If g_d→g0 in C¹ and witness maxima remain precisely the two extreme allowed rows, sufficient global optimality follows. Strictness follows from endpoint derivative and interior gap for small d, subject to the uniform proof. Uniqueness along rows requires separate proof. d_c not determined.

### Explicit spectral coefficient
For plate 1 write
\(F_0=\lambda_1\Delta_0(\delta_{y_-}+\delta_{y_+}-\delta_{Y_-}-\delta_{Y_+})\);
\(P_1=\lambda_1[-\Delta_\epsilon\delta_{y_-}/2+\Delta_\epsilon\delta_{y_+}/2-\Delta_0(\delta_{Y_-}-\delta_{Y_+})]\);
\(F_1=P_1-tq^2\phi_1/2\), projection \(\langle P_1,\phi_1\rangle=1/2\).
\(F_m=-\lambda_1\Delta_0(\delta_{Y_-}+(-1)^m\delta_{Y_+}), m\ge2\).
$$ J_0=(\lambda_1\Delta_0)^2(o\epsilon^2-4\epsilon^3/3)/D. $$
$$ J_1=\lim_{\eta\downarrow0}[\langle P_1,G_q(\sigma_0-\eta)P_1\rangle-1/(4\eta)]. $$
\(J_m=(\lambda_1\Delta_0)^2[G_{mq}(Y_-,Y_-)+G_{mq}(Y_+,Y_+)+2(-1)^m G_{mq}(Y_-,Y_+)]\).
$$ \mathcal J=2L[J_0+2J_1+2\sum_{m=2}^\infty J_m],\quad A_2=2\mathcal J/\mathfrak b. $$
Tail principal coefficient for bracket is \([1/4+2/((1-\nu)(3+\nu))]/(Dq^3m^3)\). Use Hurwitz ζ(3,M+1) correction; claimed O(M^-4) residual needs uniform proof. Numerical values in BENCHMARKS.md. Expansion invalid at d≈0.01617 MPa.

## Free-boundary pressure and exponential scale
Using p_d mass O(d), high-frequency Green bounds yield complementary C¹ control if justified. The limiting gap has strictly positive inward derivative at each edge contact point, so exact pressure remains on the two overlap edges for sufficiently small d. Relative high-frequency edge trace \(R_F(k)\sim c_F/(D_r|k|^3)\), \(c_F=1/8+1/((1-\nu)(3+\nu))\). Thus
$$ \mathscr G_F''(x)=\kappa_F\log(2|\sin(\pi x/L)|)+O(1),\quad \kappa_F=c_F/(\pi D_r). $$
A positive atom would give negative symmetric second difference at zero gap due to \(s^2\log|s|\), inconsistent with nonpenetration if other contributions have the stated upper bound.
For diameter W_d of one edge pressure support, mass \(P_d\sim L\Delta_0d/\mathfrak b\). At both extremes g=g'=0. Integrating g'' over diameter gives \(0=\Delta_0q^2+o(1)+\kappa_F P_d[\log(W_d/L)+O(1)]\). Therefore the reported conditional law:
$$ d\log(L/W_d)\to C_{\rm contact}=\pi D_r q^2\mathfrak b/(c_F L). $$
Beyond all algebraic orders. This is not proof of connected support or constant prefactor. An arcsine equilibrium measure on rescaled interval [-1,1] is a candidate only; use half-width coordinate \(X=2(x-x_c)/W_d\). Positive pressure outside atoms, regularity, uniform estimates, and inner/outer matching require audit. A possible \(d^\alpha\) prefactor is not excluded by the logarithmic limit. At atomic/sub-thickness scales ideal Kirchhoff–Love is physically invalid.

## Sequential limit
Conditional fixed-d global law with persistent equal rows yields \(A_{\mathcal K}(d)=16L^4H_r\Lambda_\star(d)^2/D_r\). Therefore as d→0 after N→∞, \(A_{\mathcal K}/A_b\to(\Delta_\epsilon^2/\mathfrak b)^2\), 1/9 for limiting zero clearance. Not a uniform simultaneous limit. No complete solution at target 1.51 MPa.

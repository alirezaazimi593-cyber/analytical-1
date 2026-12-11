# Recovered intermediate developments: vector connection capacity and finite footprints (stages 45–46)

## Source and mechanical scope

Reconstructed from the detailed retained conversation record on 2026-12-11; the original stage messages, computation scripts and numerical integration logs are not recovered. These are archival analytical formulas with explicit assumptions, not a new execution or independent mathematical certification. The normal point-observation theory in STAGES_29_44.md does not automatically apply to tangential or slope observations. All signs below use a common local (x,y) frame and Fourier convention with derivative i q; changing convention conjugates the mixed entries. D denotes single-facet bending rigidity unless indexed otherwise.

## Stage 45 — energy-space capacity and principal matrix symbol

For isotropic Kirchhoff–Love facets with thickness t, E, nu, let in-plane displacement u be in H^1(Omega;R²), normal displacement w in H²(Omega), and signed physical surface offset e. At a parallel overlap the relative observation is

$$
g_t=u_1-u_2-e_1\nabla w_1+e_2\nabla w_2,\qquad g_n=w_1-w_2.
$$

Plane-stress moduli mu=Et/[2(1+nu)], lambda=Et nu/(1-nu²), D=Et³/[12(1-nu²)]. Point normal displacement is bounded by the 2D H² embedding, but point u and grad w are not. A disk cutoff equal to one at radius epsilon and logarithmically decreasing to zero at R has squared gradient integral 2pi/log(R/epsilon)->0. Thus finitely many membrane point values can be adjusted on smooth approximating fields with vanishing energy. The relaxed point spring problem does not retain an arbitrary positive tangential stiffness. For a coupled point spring matrix partitioned into t,n channels, eliminating the freely adjustable tangential values gives the normal Schur stiffness K_nn-K_nt K_tt^dagger K_tn (PSD range conditions are automatic for a PSD spring). This is a relaxation statement, not an assertion that a physical bolt has zero shear stiffness.

### Membrane and bending principal traces

Write Q=|q|, s=sgn q, alpha=1/mu, beta=1/(lambda+2mu). In the full plane the inverse membrane symbol is alpha P_T/|xi|²+beta P_L/|xi|². Integration over transverse frequency gives the same-row compliance

$$
R_m(q,0)=\frac{\alpha+\beta}{4Q}I_2.
$$

At signed transverse separation d the retained record gives

$$
R_m(q,d)=\frac{e^{-Q|d|}}{4Q}
\begin{pmatrix}
\alpha+\beta+(\beta-\alpha)Q|d|&
i(\beta-\alpha)sQd\\
i(\beta-\alpha)sQd&
\alpha+\beta-(\beta-\alpha)Q|d|
\end{pmatrix}.
$$

It satisfies R(q,-d)=R(q,d)^*. The signs follow the transverse Fourier convention and require consistent observation/source ordering. Free half-plane membrane edge compliance:

$$
R_m^F(q)=\frac1{EtQ}
\begin{pmatrix}2&i s(1-\nu)\\-i s(1-\nu)&2\end{pmatrix},
$$

with eigenvalues (3-nu)/(EtQ), (1+nu)/(EtQ). This is the principal unloaded, isotropic plane-stress half-plane response, not a full prestressed finite-strip formula.

For full-plane bending with observation (w,w_x,w_y), integration of the symbol 1/[D(q²+eta²)²] gives

$$
R_b=\frac1{4D}
\begin{pmatrix}
Q^{-3}&-i sQ^{-2}&0\\
i sQ^{-2}&Q^{-1}&0\\
0&0&Q^{-1}
\end{pmatrix}.
$$

At a free edge with inward transverse coordinate y, the (w,w_y) trace block is

$$
R_b^F=\frac1{D(1-\nu)(3+\nu)}
\begin{pmatrix}2Q^{-3}&-(1+\nu)Q^{-2}\\
-(1+\nu)Q^{-2}&2Q^{-1}\end{pmatrix}.
$$

For two independent parallel interior facets, sum their compliances. Define A_m=sum (alpha_i+beta_i)/4, A_b=sum 1/(4D_i), E_1=sum e_i/(4D_i), E_2=sum e_i²/(4D_i), A_t=A_m+E_2. With consistent signed offsets, the relative trace block for (g_x,g_y,g_n) has principal form

$$
R=
\begin{pmatrix}
A_t/Q&0&-i s E_1/Q^2\\
0&A_t/Q&0\\
i s E_1/Q^2&0&A_b/Q^3
\end{pmatrix}.
$$

The eigenvalue orders are Q^-1,Q^-1,Q^-3; the effective normal Schur coefficient is A_b-E_1²/A_t>0 by Cauchy–Schwarz and positive membrane compliance. For a symmetric opposite-offset pair E_1=0. Eccentricities and directions must be transported to the same physical frame.

For a scalar strongly elliptic operator of order 2p in 2D with line trace of derivative order r, transverse integration suggests exponent s=2p-2r-1. Point evaluation requires s>1; at s=1 a logarithmic capacity/footprint correction is necessary. General anisotropic and boundary symbols need separate calculation.

### Longitudinally smoothed shear observation

For smoothing S=(I-ell_s² partial_x²)^-1 on both observation/source, the scalar shear symbol A/[Q(1+ell_s² Q²)²] yields a convergent alias sum. At q_m=2pi m/h, m nonzero, b_s=h/(2pi ell_s),

$$
R_{\rm alias}=\frac{Ah}{\pi}\mathcal D(b_s),\quad
\mathcal D(b)=\gamma_E+\Re\psi(1+ib)+(b/2)\Im\psi_1(1+ib).
$$

Equivalently D(b)=sum_{m>=1} 1/[m(1+m²/b²)²]; use this positive series to check signs and normalization. The digamma identity follows by differentiating sum b²/[m(m²+b²)] with respect to b. As b->0, D(b)=b⁴ zeta(5)+O(b⁶); as b->infty, D(b)=log b+gamma_E-1/2+o(1). With fixed positive smoothing length, shear alias is O(h⁵), normal O(h³), mixed O(h⁴) (odd terms cancel for kappa=0 and symmetric alias sets). At fixed ell_s/h the shear scaling is O(h), not O(h⁵).

Exact retained-mode renormalization in compatible coordinates:

$$
\Lambda_{\rm eff}=(\Lambda^{-1}+R_{\rm alias})^{-1}.
$$

For an isolated G-normalized continuum mode with observation g, leading lost load is g^* Lambda R_alias Lambda g, with appropriate line integration or modal normalization. A cluster requires the corresponding matrix of cross work; a finite footprint can also change the retained observation itself. No arbitrary-layout global vector coefficient was proved.

### Other one-dimensional reference channels

For a 1D direct slip/rotation spring and elastic segment of length d, compliance work is F²(d/A+1/k) in the simple series model. A distributed foundation with principal energy A||u^(p)||²+k||u||² and a derivative-order-r point force has compliance scale k^{-(2p-2r-1)/(2p)} when the integral converges. The p=1 two-sided line point compliance is 1/(2sqrt(Ak)); a half-line free-end load doubles it to 1/sqrt(Ak), the convention of the reported example. For p=2 on a free half-line with foundation, a=(k/4D)^(1/4), the reported boundary (displacement, inward slope) compliance is

$$
D^{-1}\begin{pmatrix}1/(2a^3)&-1/(2a^2)\\-1/(2a^2)&1/a\end{pmatrix}.
$$

The matrix is bilateral and assumes the signed inward slope convention; contact is a different minimization. The exponent depends on loading channel and domain, so the moment-dominated near-ceiling K^-1/3 law is not universal.

## Stage 46 — finite circular footprint and exact periodic aliases

Let the observation be an average over a disk of radius a, with adjoint a uniform traction over the disk. Its Fourier multiplier in the full plane is F_a(r)=2J_1(ar)/(ar). This is a specified idealized transfer model, not a drilled-hole or nonlinear bearing model. The disk must fit inside the facet; edge-truncated footprints have a different kernel.

### Small-footprint self-compliance

For a single facet the singular free-space membrane fundamental solution is

$$
G_m(r)=-c_m\log(r/\ell_0)I+d_m nn^T+(d_m/2)I,
$$
$$
c_m=(\alpha+\beta)/(4\pi)=\frac{(1+\nu)(3-\nu)}{4\pi Et},
\quad d_m=(\alpha-\beta)/(4\pi)=\frac{(1+\nu)^2}{4\pi Et}.
$$

A constant matrix in this fundamental solution is a gauge; the bounded regular part in a finite domain compensates the convention. The bending fundamental solution is r² log(r/ell_0)/(8pi D), and the slope/slope singular response is

$$
G_\theta=-\frac{\log(r/\ell_0)I+I/2+nn^T}{4\pi D}.
$$

If X,Y are independent uniform points on the unit disk, the moments used in double averages are

$$
E\log|X-Y|=-1/4,\quad E(nn^T)=I/2,\quad
E|X-Y|^2=1,\quad E(|X-Y|^2\log|X-Y|)=1/6 .
$$

Thus, in the specified fundamental-solution convention, the disk average of the membrane singular part is [c_m log(ell_0/a)+c_m/4+d_m] I; the slope part is [log(ell_0/a)-3/4] I/(4pi D); the normal part is a²[log(a/ell_0)+1/6]/(8pi D). Odd mixed self-terms vanish on an isotropic centered disk. These singular pieces are not the entire compliance in a finite strip.

For a general fixed shape, geometric constants E log distance and E nn^T enter the finite term, while the leading log coefficient is shape-independent. For a uniformly filled annular footprint with inner/outer ratio eta, the reported logarithmic moment is

$$
L_A=\frac{-1+4\eta^2-3\eta^4+4\eta^4\log\eta}{4(1-\eta^2)^2}
$$

with limit -1/4 at eta=0 and 0 as eta->1. It describes a distributed observation, not a free-hole boundary value problem.

For parallel independent facets with eccentricity, the relative tangential log coefficient is c_t=sum[c_m,i+e_i²/(4pi D_i)]. For identical facets and e_i=±t/2,

$$
c_t=(3+\nu-2\nu^2)/(\pi Et).
$$

Historical evaluation at E=200000 MPa, t=1.5 mm, nu=.3: c_t=3.310422816e-6 mm/N versus 1.862112834e-6 mm/N with no eccentricity (77.78% increase).

### Exact full-plane periodic disk alias at kappa=0

Take h as pitch, delta=a/h<1/2, period h and delete the entire zero longitudinal Fourier harmonic. Introduce scalar periodic inverse-Laplacian and biharmonic kernels

$$
L_h=-\log|2\sin(\pi(x+iy)/h)|/(2\pi)+|y|/(2h),
$$
$$
B_h=\frac1h\sum_{m\ne0}\frac{(1+Q_m|y|)e^{-Q_m|y|}e^{iq_mx}}{4Q_m^3},
\quad q_m=2\pi m/h,\quad Q_m=|q_m|.
$$

Then Delta B_h=-L_h, B_h(0)=H_I h² (H_I=zeta(3)/(16pi³)). Split L_h=L_0+|y|/(2h)+L_reg, L_0=-log(r/h)/(2pi), and B_h=B_0-|y|³/(12h)+B_reg, B_0=r²(log(r/h)-1)/(8pi). L_reg is harmonic and B_reg biharmonic within the nearest periodic singularity. At the origin:

$$
L_{\rm reg}(0)=-\log(2\pi)/(2\pi),\quad
\nabla^2 L_{\rm reg}(0)=\frac{\pi}{6h^2}\operatorname{diag}(1,-1),
$$
$$
\nabla^2B_{\rm reg}(0)=\frac{\log(2\pi)}{4\pi}I+
\frac1{8\pi}\operatorname{diag}(-1,1).
$$

The double disk mean of a biharmonic regular function is g(0)+a² Delta g(0)/4 (apply the disk mean formula twice); 2a<h ensures the domain of regularity includes the difference disk. Unit disk projected differences have M_1=E|Y_y-X_y|=256/(45pi²), M_3=E|Y_y-X_y|³=8192/(1575pi²).

Define A_0=sum alpha_i, A_1=sum(alpha_i-beta_i-e_i²/D_i), c_t=(2A_0-A_1)/(4pi), d_t=A_1/(4pi), J=diag(1,-1), P_y=diag(0,1). In line-stiffness normalization the retained exact formula is

$$
R_{tt}=h\left[
c_t\left(\log\frac1{2\pi\delta}+\frac14\right)I-\frac{d_t}{2}J
+\frac{M_1\delta}{2}(A_0I-A_1P_y)-\frac{\pi A_1\delta^2}{24}J
\right],
$$
$$
R_{nn}=h^3\sum_i D_i^{-1}\mathcal B(\delta),\quad
\mathcal B(\delta)=H_I+\frac{\delta^2}{8\pi}\left(\log(2\pi\delta)-\frac56\right)
-\frac{M_3}{12}\delta^3 .
$$

The cross block is zero at kappa=0 by parity. These expressions are for full-plane principal operators and the specified disks, not the finite-strip near-free-edge problem. Prestress changes lower terms unless explicitly included. The archived derivation used double averaging of fundamental solutions and Bessel-integral comparisons; those original scripts are unavailable. At delta=.1,.25,.4 the historical values of B were .001862620410,.000787478920,.000174186924. At h=50 mm and connector tangential stiffness k_t=10000 N/mm (line stiffness k_t/h), the reported R_x at a=5,2.5,.5 mm was .000157524,.000259425,.000515722 in the line compliance units; R_y=.000139021,.000236607,.000489125. Corresponding x-channel stiffness ratios were about 96.95%,95.07%,90.65%. These are numerical examples from the conversation, not regression tests of the current repository.

For delta->0 shear alias behaves as h c_t log(h/a)+O(h), normal as h³. For fixed delta the shear order is h and normal h³. Hence set Gamma_h=h log(h/a). With fixed positive line stiffness Lambda_t, as h->0 and a/h->0 the shear effective stiffness has the limiting regimes

$$
\Lambda_{\rm eff,t}\to
\begin{cases}
\Lambda_t&\Gamma_h\to0,\\
(\Lambda_t^{-1}+c_t\ell_c I)^{-1}&\Gamma_h\to\ell_c\in(0,\infty),\\
0&\Gamma_h\to\infty .
\end{cases}
$$

This is an explicit noncommuting count/footprint limit. It assumes the scalar isotropic log coefficient, fixed observation units, fixed bounded prestress in the principal approximation and the periodic alias model.

### Fixed finite connectors: spectral small-footprint law

For block stiffness K with K_tt positive definite complete the spring square. Set K_n^rel=K_nn-K_nt K_tt^-1 K_tn, and effective tangent observation L_a=C_t,a+K_tt^-1 K_tn C_n,a. The limiting base operator uses normal point observation with K_n^rel, while finite tangent observations have large complementary compliance. For isolated base load sigma_0 and a G-normalized sufficiently regular mode with limiting tangent mismatch g_0, assume

$$
R_{F,a}=H\log(\ell_0/a)+R_{\rm fin}+o(1),\quad H>0.
$$

Complement elimination gives the reported asymptotic

$$
\sigma_{\rm cr}(a)=\sigma_0+
\frac{g_0^*H^{-1}g_0}{\log(\ell_0/a)}+
o(1/\log(\ell_0/a)).
$$

For a critical cluster the correction is the eigenvalue matrix G_E^*H^-1 G_E/log(ell_0/a), where columns of G_E are mismatches of G-orthonormal modes. Normal averaging error is o(1/log) under the usual H² Hölder trace estimate; convergence of the tangent mismatch, full complementary log expansion and fixed gap must be established. No uniform claim for moving points, shrinking separation or vanishing stiffness is made.

### Nonparallel plates in a common frame

For two independent local patches with normals n_i and isotropic positive log coefficients c_i, the summed tangential projector contribution in three physical displacement coordinates is

$$
H_e=c_1(I-n_1n_1^T)+c_2(I-n_2n_2^T).
$$

For angle theta between normals its eigenvalues are c_1+c_2 and

$$
\frac{c_1+c_2\pm\sqrt{(c_1-c_2)^2+4c_1c_2\cos^2\theta}}2.
$$

This follows by restricting to the span of the two normals and its orthogonal complement. For identical c they are 2c,c(1±|cos theta|). Parallel normals give rank two; distinct nonparallel normals give rank three, weak eigenvalue ~c theta²/2 near parallel. Thus theta² log(ell_0/a) can control the transition of a nearly unregularized direction. Assumes independent local patches and objective transport of their physical observations to a common point; it is not a claim that arbitrary intersecting finite sheets admit coincident interior disks or that actual hardware has this exact compliance.

## Remaining work and scope of recovery

The capacity argument and principal symbol are distinguishable from finite-footprint constant evaluations, global optimality and physical validation. The periodic disk formulas need independent regression including small delta cancellation, boundary proximity, finite prestress and vector sign conventions. The following stages 47–48 are represented only by the topology and analytical Green-function summaries already in THEORY.md and the later TWO_MECHANISMS.md and GREEN_FUNCTION.md. The original detailed stage texts were not recovered; do not insert speculative derivations under those numbers. Stage 49 onwards remains in the existing theory and contact files.

The centered disk alias formulas have now been cross-checked against the independent Bessel-integral series of FOOTPRINT_TRANSITION in a nonoverlap case. The latter is valid for all positive mathematical footprint/pitch ratios (including overlapping distributed observations), and gives the two endpoint scalings explicitly. Global moving-radius optimization and physical spacing constraints remain separate. The nonparallel fixed-radius tangent rank result in FOOTPRINT_TRANSITION §6 complements the earlier logarithmic-capacity rank calculation.

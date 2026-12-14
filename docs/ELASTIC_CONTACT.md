# Elastic bearing, lift-off and a tensioned shank

[Related plate model, §2.3](../manuscripts/paper-1-journal/article.md#23-when-shear-transfer-enters-the-stability-problem) · [Component notation B1–B17](BOLT_CELL.md) · [Checks](../verification/analytical_validation/elastic_contact_certificate.py)

**Scope.** Replace the radial fibres of B3 by the plane-stress equations on a finite clamped annulus. This removes the effective radial deformation length from that problem. The actual support radius now matters. The rigid pin is smooth. The normal gap is linearized on the reference circle. No contact arc is assumed. Separate three-dimensional and beam calculations below resolve a sliding annular seat and the effect of a prescribed tensile force on shank rotation. These are component boundary-value problems. They do not constitute a three-dimensional solution of an entire preloaded lap joint.

## 1. Exact radial response of a finite elastic hole

The sheet has modulus $E$, Poisson ratio $-1<\nu<1/2$, thickness $t$, bore radius $a$ and fixed circular outer boundary $b>a$. Set $\beta=b/a$ (this symbol here denotes the support ratio, not the washer ratio in B13). For radial pressure $p$, put $m=ap/E$ and let $Sm$ be the outward radial displacement at $a$ with zero tangential traction there. Both $m$ and $Sm$ have units of length. Use the unnormalized angular pairing $\langle f,g\rangle=\int_{-\pi}^{\pi}fg\,d\theta$. The doubled physical work is $Et\langle m,Sm\rangle$.

Rotations and reflection diagonalize $S$ on sines and cosines, with the same positive multiplier $s_n$ for both phases. For the uniform mode $u_r=A r+B/r$, clamping gives $B=-Ab^2$ and the radial traction gives

$$
 s_0=\frac{(1-\nu^2)(\beta^2-1)}{1+\nu+(1-\nu)\beta^2}. \tag{E1}
$$

For $n\ge1$ use $u_r=U\cos n\theta$, $u_\theta=V\sin n\theta$. Write $P,Q$ for the amplitudes of $r\sigma_{rr}/E,r\sigma_{r\theta}/E$. A dot denotes differentiation in $y=\log(r/a)$. The hoop amplitude is $U+nV+\nu P$. The strain relations and the two equilibrium equations give

$$
 \dot X=A_n X,\quad X=(U,V,P,Q)^T,\qquad
 A_n=\begin{pmatrix}
 -\nu&-n\nu&1-\nu^2&0\\
 n&1&0&2(1+\nu)\\
 1&n&\nu&-n\\
 n&n^2&n\nu&-1
 \end{pmatrix}.
$$

Let $l=\log\beta$. Direct multiplication gives $(A_n^2-(n-1)^2I)(A_n^2-(n+1)^2 I)=0$. Thus the following elementary transfer includes the repeated zero exponent at $n=1$,

$$
 H=\sum_{(p,q)=(n-1,n+1),(n+1,n-1)}
 \left[\cosh(pl) I+\frac{\sinh(pl)}{p}A_n\right]
 \frac{A_n^2-q^2 I}{p^2-q^2},\qquad
 \boxed{s_n=\frac{H_{13}H_{22}-H_{12}H_{23}}
 {H_{11}H_{22}-H_{12}H_{21}}}. \tag{E2}
$$

Use $l$ for $\sinh(pl)/p$ at zero. Indeed the first two entries of $H(s_n,V(0),-1,0)^T$ vanish. A homogeneous solution with zero inner traction and zero outer displacement has zero strain and vanishes, so the determinant is nonzero. The same transfer at intermediate radii reconstructs the vector field, including circumferential motion.

### Short waves and the part controlled by the support

For $n\ge2$,

$$
 0<s_n<s_n^{\rm ext}=\frac{2n+1-\nu}{n^2-1},\qquad
 s_n^{\rm ext}-s_n=O_\beta(n^k e^{-\delta_\beta n})
 \quad\text{for some } k,\delta_\beta>0 .\tag{E3}
$$

To verify the exterior coefficient use an Airy function $Ea[A x^{2-n}+B x^{-n}]\cos n\theta$ with $x=r/a$, $A=1/[2(n-1)]$, $B=-1/[2(n+1)]$. A power $x^j$ gives radial, shear and hoop stress factors $j-n^2,n(j-1),j(j-1)$ times $E x^{j-2}/a$. The two inner factors sum with these coefficients to $-1,0$ in the radial and shear channels. Integration of $\partial_r u_r=(\sigma_{rr}-\nu\sigma_{\theta\theta})/E$ gives (E3). Extension by zero of the clamped trial fields gives the upper bound by the elastic maximum-work principle. Conversely cut the exterior displacement off smoothly between $\sqrt\beta$ and $\beta$ in $x$. Its loss of maximal work is the squared energy norm of the discarded displacement, exponentially small since both displacement components are linear combinations of $x^{1-n},x^{-1-n}$ with polynomially bounded coefficients. The hoop strain gives the second component directly. This proves (E3) and in particular $s_n=2/n+O(n^{-2})$.

For each harmonic, moving the clamp outward strictly increases compliance. The variational spaces are nested by zero extension. Equality would make the extended optimum an elastic solution zero on an open ring, impossible by the radial equations. Also $s_1\to\infty$ as $\beta\to\infty$. A unit rigid translation multiplied by $1-\log(r/a)/l$ has energy $O(1/l)$ and unchanged first radial trace. This explains why defining a translational stiffness in two dimensions requires a support convention.

## 2. Frictionless unilateral pressure without an assumed contact arc

Let $s\ge0$ be pin motion along the first axis and $c$ the signed radial clearance. Put $d=s\cos\theta-c$. The kinematic constraint is $u_r(a,\theta)\ge d$. The normalized stored energy $W$ (physical energy divided by $Et$) satisfies

$$
 W=\min_{u\ge d}\tfrac12\langle u,S^{-1}u\rangle
 =\max_{m\ge0}\left(\langle m,d\rangle-\tfrac12\langle m,Sm\rangle\right),
 \qquad F=Et\int\cos\theta\,dm .\tag{E4}
$$

Here $u$ is the radial trace after minimizing over other components. Densities are identified with angular measures. By E1–E3 the primal norm is equivalent to $H^{1/2}$ and the dual norm to $H^{-1/2}$. The two closed convex problems have unique solutions. For instance, the first variation of the primal gives $m=S^{-1}u\ge0$ by nonnegative increments and $\langle m,u-d\rangle=0$ by testing $d$ and $2u-d$. Conversely these conditions imply equality. Positive distributions are measures. Pairings with traces use the energy-space representative. Reflection makes the solution even. Differentiation with respect to $s$ follows by the two optimizing inequalities and continuity of projection in the dual norm.

For $c<0$ put $i=-c$. Until first separation the pressure and the shear resultant are exactly

$$
 p=\frac E a\left(\frac i{s_0}+\frac{s}{s_1}\cos\theta\right),\qquad
 F=\frac{\pi Et}{s_1}s,\qquad
 0\le s\le s_{\rm sep}=i s_1/s_0 . \tag{E5}
$$

The last inequality is precisely nonnegativity at the rear. For $c>0$, $s\le c$ gives zero pressure. Radial interference and axial bolt preload are distinct.

### An exact convergent representation for all partial-contact states

Write $M_n=\int\cos(n\theta)\,dm$, and let $M_{-n}=M_n$. For order $N\ge1$ set

$$
 Q_N=\tfrac12 s_0 M_0^2+\sum_{n=1}^N s_n M_n^2,\quad
 U_N=\max_{(M_{j-k})_{j,k=0}^N\succeq0}
 \left(s M_1-c M_0-\frac{Q_N}{2\pi}\right).
$$

This is a finite convex quadratic minimization after changing sign. The matrix constraint is necessary by integration of a squared polynomial. For the converse, realize the Toeplitz matrix as a Gram matrix of $v_0,\ldots,v_N$. The shift $v_j\mapsto v_{j+1}$ between the two spans is an isometry by the Gram identities. Extend it to a unitary on the full finite span. Its spectral measure at $v_0$, symmetrized by reflection, realizes the data, including rank-deficient cases. Each finite value is algebraic over the coefficients by real quantifier elimination.

For a maximizing vector of moments at this order, choose $w_j=\sqrt{2/(N+2)}\sin((j+1)\pi/(N+2))$, $0\le j\le N$. Convolve the realizing measure with $|\sum w_j e^{ij\theta}|^2/(2\pi)$. This gives an explicit nonnegative pressure polynomial with moments $b_n M_n$ where $b_n=\sum_{j=0}^{N-n}w_jw_{j+n}$. In particular $b_0=1$, $b_1=\cos(\pi/(N+2))$ by the sine recurrence, $|b_n|\le1$ and all higher moments above $N$ vanish. Denote its dual value by $L_N$. The penalty only decreases. An optimizer has $M_1\ge0$ by a half-turn if $s>0$. Comparing with zero bounds $M_0\le4\pi(s+|c|)/s_0$. Hence

$$
 0\le W-L_N\le U_N-L_N\le
 \frac{4\pi s(s+|c|)}{s_0}\left[1-\cos\frac{\pi}{N+2}\right]. \tag{E6}
$$

The upper bound uses the discarded positive work in the full Fourier series. Strong concavity gives $\|m-m_N\|_S^2\le2(U_N-L_N)$ for the reconstructed density $m_N$, hence an absolute resultant error at most $Et\sqrt{2\pi(U_N-L_N)/s_1}$. This is a convergent representation with an error bound, not a finite elementary pressure formula in partial contact.

## 3. Zero clearance and an exact support transition

At $c=0$, homogeneity gives a linear resultant in every direction, although the pressure is unilateral. Minimize the full $Q_\infty$ over nonnegative even measures with $M_1=1$ and call the minimum $q$. Optimization over the magnitude of the measure in E4 yields

$$
 \boxed{k_{\rm br}=\pi Et/q,\qquad q=\min_{m\ge0,\ M_1=1} Q_\infty.} \tag{E7}
$$

Evenness is understood. Opposite orientations give the same tangent by rotational symmetry. For finite moments the corresponding minimum $q_N$ obeys $q_N\le q\le q_N/\cos^2(\pi/(N+2))$ by E6's convolution and renormalization. The multiplier of the first harmonic alone would miss the additional strictly positive penalty $s_0 M_0^2/2$.

For direct closed bounds let $h=(\cos\theta)_+=h_0+\sum h_n\cos n\theta$, with $h_0=1/\pi$, $h_1=1/2$, $h_{2j}=2(-1)^{j-1}/[\pi(4j^2-1)]$ and remaining odd coefficients zero. Taking the feasible displacement $h$ and the feasible unit-resultant pressure $2h/\pi$ on opposite sides gives

$$
 \boxed{\left(\frac{2h_0^2}{s_0}+\sum_{n\ge1}\frac{h_n^2}{s_n}\right)^{-1}
 \le q\le 8s_0 h_0^2+4\sum_{n\ge1}s_n h_n^2.} \tag{E8}
$$

The two trial functions need not solve the contact problem. For the numerical certificates below, $\nu=0.3$, $\beta\ge1.7$, truncate at even $N=64$. At $n>N$, $|h_n|\le1/n^2$ and $s_n\le3/n$. A trial with $U=(1-ny)_+$, $V=0$ has unit radial trace and normalized stiffness

$$
 \frac{1}{1-\nu^2}\int_0^{1/n}
 \left(\dot U^2+U^2+2\nu U\dot U+\tfrac{1-\nu}{2}n^2 U^2\right)dy
 \le1.3n .
$$

Thus $1/s_n\le1.3n$. Add $13/(20N^2)$ to the lower bound's denominator and $3/N^4$ to the upper sum including its factor four. These tails follow by integration of decreasing powers.

### Existence and uniqueness of the change in diameter count

For two identical, independent annuli in series, $C_{\rm br}=2q/(\pi Et)$. In B13 replace the radial-foundation coefficient by

$$
 \boxed{C(\beta)=2 E_b q(\beta)/(Et).} \tag{E9}
$$

No radial fit length remains. This substitution uses a homothetic ring, so that $\beta$ stays fixed as $d_b=2a$ varies. The external port is a relative translation of the pin and the clamped ring in a common frame. Use a separate component or remove this local work from a matched outer model. The calculation below uses prescribed ports, not an extra annulus superposed on an already resolved bearing field.

The function $q$ is strictly increasing since increasing $\beta$ raises every coefficient and the fixed first coefficient contributes at least the change in $s_1$. It is continuous by the finite-moment bounds, uniform on compact radius intervals by E8. As $\beta\downarrow1$ each fixed $s_n$ vanishes by E1–E2 and a fixed feasible polynomial density, for example $(1+\cos\theta)/\pi$, gives $q\to0$. As $\beta\uparrow\infty$ we have $q\ge s_1\to\infty$. This is also a non-identifiability result. The same hole, material and thickness permit any positive bearing stiffness as the prescribed support changes.

In the notation of B14 take $m>0$, $r_0>0$ and $a_1=r_0 D+mB-N_c$. For $a_1<0$ and $a_1^2>4mD r_0 B$ the limiting quadratic at $C=0$ has a negative minimum. Otherwise no positive $C$ has a negative or zero minimum. In the first case the strict minimum test and E9 give a **unique** $\beta_*$ at which the two positive diameter roots merge. There are two below it and none above it. This counts mathematical roots before any diameter or layout restrictions. The minimum at $C>0$ increases strictly while the stationary point is positive since $\partial_C\mathcal P=(r_0+mz)z^2>0$ there. It tends to $r_0 B$ at large $C$. The critical value $C_*$ is algebraic over the carrier data by B16. The inverse $\beta_*$ is controlled by E7–E8.

For the B13 example with $E_b=E$, $t=1.5$ mm, use the archived modes, a fixed 4 mm square port and the same **bilateral** rotational-seat law. The symbol $\beta$ in this table refers only to $b/a$.

| $b/a$ | Enclosure for $C$ (mm$^{-1}$) | Aligned roots at 20 mm overlap |
|---:|---:|---:|
| 1.7000 | [1.3805090, 1.3815776] | 2 |
| 1.8000 | [1.5268905, 1.5283988] | 2 |
| 1.8439 | [1.5878413, 1.5895713] | 2 |
| 1.8460 | [1.5907085, 1.5924495] | 0 |
| 2.0000 | [1.7896131, 1.7922850] | 0 |

For **each** normal port (point or average), the corresponding threshold satisfies

$$
 \boxed{1.8439<\beta_*<1.8460.}\tag{E10}
$$

The thresholds need not be equal. At the three lower sample ratios a negative value at $z=3.78$ mm² and positivity at zero and $25$ mm² put both roots inside $0<d_b<5$ mm. At the last two ratios the minimum is positive even at the lower compliance bound. At 40 mm overlap $r_0>12/13=N_c/D$, excluding every diameter for all $\beta$. The certificate checks the tilt and mixed-term inequalities for $0<d_b\le5$ mm, using $0<r\le12/13$. Within those screens the absence of an aligned root also excludes an alternative four-site cancellation. The statement compares initial slopes with ratios held fixed, not loads for a catalogue of fixed bolts. For a fixed physical support radius the ratio $2b/d_b$ changes with diameter and the cubic classification does not follow.

## 4. Positive clearance gives logarithmic engagement

Here $c>0$ is fixed, $s=c+\delta$, $\delta\downarrow0$. The small-displacement reference-circle law of §1 is retained. Write $M=\int dm$ and

$$
 K(x)=s_0/2+\sum_{n\ge1}s_n\cos(nx)
 =-2\log(2|\sin(x/2)|)+R(x),\quad
 \kappa_b=R(0)=s_0/2+\sum_{n\ge1}(s_n-2/n).
$$

The remainder is continuous by E3. The series for $\kappa_b$ is absolutely convergent. With this normalization $Sm=K*m/\pi$ using unnormalized convolution. The total force is not quite $EtM$ because the normals change direction. The following results account for that distinction,

$$
 \boxed{\begin{aligned}
 \delta&=\frac{F}{\pi Et}
 \left[\log\frac{\pi Et c}{F}+\kappa_b+1+o(1)\right],\\
 F&=\frac{\pi Et\,\delta}
 {\log(c/\delta)+\log\log(c/\delta)+\kappa_b+1+o(1)} .
 \end{aligned}}\tag{E11}
$$

In particular the initial tangent is zero. The $3/2$ exponent in B5 describes independent radial fibres. It does not carry over to this elastic boundary operator.

**Proof and limiting pressure.** For positive $\delta$ a small smooth nonnegative trial on $d>0$ gives $M>0$. Complementarity and the uniform mode give $s_0 M^2/(2\pi)\le\delta M$, hence $M\to0$. Normalize the pressure to a probability and change variables by

$$
 \epsilon^2=M/(\pi s),\qquad x=\theta/\epsilon,\qquad
 \mu_\epsilon=(\theta\mapsto\theta/\epsilon)_\#(m/M).
$$

At fixed $M$ this probability minimizes
$\tfrac12\iint K_\epsilon(x-y)\,d\mu(x)d\mu(y)+\int V_\epsilon\,d\mu$
on $[-\pi/\epsilon,\pi/\epsilon]$, where
$K_\epsilon(z)=K(\epsilon z)+2\log\epsilon-\kappa_b$ and
$V_\epsilon(x)=(1-\cos(\epsilon x))/\epsilon^2$.
First variation including variation of $M$ gives, on the pressure almost everywhere,

$$
 K_\epsilon*\mu_\epsilon+V_\epsilon=
 \pi\delta/M+2\log\epsilon-\kappa_b=:l_\epsilon .
$$

Indeed admissible multiplicative variations by bounded functions of either sign give this equality. They have finite logarithmic energy because the positive measure has finite energy and the kernel is bounded below. The logarithmic integral represents the Fourier energy by Abel regularization, using $|1-r e^{ix}|^2=(1-r)^2+4r\sin^2(x/2)$ and monotone convergence of the nonnegative Fourier energy coefficients.

We give localization details to justify the constant term. A uniform trial on $[-1,1]$ has bounded scaled energy. We have $K_\epsilon(x-y)\ge-2\log|x-y|-C$ and $V_\epsilon\ge2x^2/\pi^2$ on the scaled interval. Absorb the two logarithms of $1+|x|$ and $1+|y|$ into the quadratic to bound the second moment uniformly. Integration of the equality gives an upper bound on $l_\epsilon$ by twice the trial energy. The same lower estimates now give $2x^2/\pi^2-2\log(1+|x|)-C'\le l_\epsilon$ almost everywhere for the pressure. Thus all scaled supports lie in a fixed compact set.

There $K_\epsilon(z)+2\log|z|\to0$ uniformly after removal of the common singularity, and $V_\epsilon\to x^2/2$ uniformly. Truncating the logarithm from above proves the lower limit under weak convergence. Testing the limiting minimizer proves the upper limit. The limiting probability is

$$
 d\mu_*(x)=\frac{\sqrt{(4-x^2)_+}}{2\pi}\,dx,
 \qquad -2\int\log|x-y|\,d\mu_*(y)+x^2/2=1
 \quad (|x|\le2). \tag{E12}
$$

For verification, $y=2\cos v$ in the Cauchy transform gives $(z-\sqrt{z^2-4})/2$ choosing the branch for which the transform is asymptotic to $1/z$. This follows by integrating $\sin^2 v/(z-2\cos v)$ via $u=\tan(v/2)$. The real boundary value is $x/2$ in the interval and the total potential increases outward on either side. At zero the constant is 1 by $y=2\sin v$ and the cosine series for $\log(2\sin v)$. Strict convexity on probabilities follows from the positive energy of a nonzero signed zero-mass difference $\sigma$. For instance regularize the kernel by $-\log(x^2+h^2)$, whose quadratic form on such differences is $2\int_0^\infty e^{-hk}|\widehat\sigma(k)|^2\,dk/k$, by the elementary damped cosine integral. The limit is positive unless $\sigma=0$.

Consequently the whole sequence converges weakly to E12 and $l_\epsilon\to1$ by convergence of the minimum and the external work. The outermost scaled support approaches $[-2,2]$ in Hausdorff distance. Indeed every interval meeting its interior carries limiting mass, while a sequence of pressure equality points tending outside would violate the strict limiting potential inequality by the same truncated-kernel lower bound. This statement does not assume that the finite contact set is a single interval. The outer contact half-angle is asymptotic to $2\sqrt{F/(\pi Et c)}$. Finally $F=EtM(1+O(\epsilon^2))$ by localization. Substitution in $l_\epsilon$ gives the first formula of E11. Setting $Y=\pi Et\delta/F$ gives $Y=\log(c/\delta)+\log Y+\kappa_b+1+o(1)$ and hence the second formula. The pressure profile in E12 is a weak limit, without a pointwise edge estimate.

For several collinear pickups in series carrying the same positive force after taking up centred slack, sum E11 over the positive clearances and add $C_{\rm reg}F+o(F)$ from the regular branches. For example two identical positive clearances replace $\delta$ by the total excess motion and double the first expression for it, before adding shank flexibility. The dimensional argument of each logarithm uses its own $E,t,c$. The limit $c\downarrow0$ is not uniform and E7 applies at zero clearance.

## 5. First loss of bore contact under radial interference

For $i=-c>0$ let $s$ increase just above E5. Put $A=s/s_1$, $\eta=1-s_{\rm sep}/s$ and $x=\theta-\pi$ modulo $2\pi$. Denote the bilateral continuation by $W_{\rm full}=\langle d,S^{-1}d\rangle/2$. With $\mathcal T=S^{-1}$ the energy released is exactly

$$
 W_{\rm full}-W=\max_{g\ge0}
 \left\{\langle A(\cos x-1+\eta),g\rangle
 -\tfrac12\langle g,\mathcal T g\rangle\right\},
$$

where $g=u-d$ is the gap on the circle. A closed leading term is

$$
 \boxed{W_{\rm full}-W=\frac{2\pi}{3} A^2\eta^3+O(A^2\eta^{7/2}),\qquad
 \frac{\pi Et}{s_1}s-F\sim
 \frac{2\pi Et}{s_1^2}(s-s_{\rm sep})^2.}\tag{E13}
$$

**Proof.** E3 implies $\mathcal T=|D|/2+R_0$ with $|D|$ the periodic multiplier $|n|$ and $R_0$ bounded on $L^2$. Moreover $\mathcal T\ge c_0 I$ for some $c_0>0$. Write $f=A(\cos x-1+\eta)$ and trial gap $g_0=A(4\eta-x^2)_+^{3/2}/3$ on $[-\pi,\pi]$. On the real line,

$$
 \tfrac12 |D|_{\mathbb R}g_0=
 A\left(\eta-x^2/2+\tfrac12|x|\sqrt{(x^2-4\eta)_+}\right).
$$

This follows by the Hilbert transform of $g_0'$ and the scaled semicircle integral of E12. The periodic images change this by $O(\|g_0\|_1)=O(A\eta^2)$ uniformly on the period, by summing the inverse-square kernels for the translated compact supports. For $|x|\le K\sqrt\eta$ the positive residual $(f-|D|g_0/2)_+$ is therefore $O_K(A\eta^2)$ by Taylor expansion, with the absolute residual of the same order on the support. Outside that interval $f\le-cA x^2$ and $\big||D|g_0\big|\le C A\eta^2/x^2$ for a sufficiently large fixed $K$, so the positive residual vanishes there. Since $\|g_0\|_2=O(A\eta^{7/4})$, the full residual $e=f-\mathcal T g_0$ satisfies $\|e_+\|_2+\|e\,1_{\{g_0>0\}}\|_2=O(A\eta^{7/4})$.

For any feasible $g$, the gain over the trial is at most
$\langle e,g-g_0\rangle-c_0\|g-g_0\|_2^2/2$. On the complement of the support the increment is nonnegative. Completing the square bounds the gain by $O(A^2\eta^{7/2})$. The trial value equals $\langle f,g_0\rangle/2+O(A^2\eta^{7/2})$. Integrating $(\eta-x^2/2)(4\eta-x^2)^{3/2}$ gives $4\pi\eta^3$, proving the energy law. The released energy is convex in $s$ as a supremum of affine functions. Bound its derivative between secants at increments $(1\pm h)(s-s_{\rm sep})$, take the small-increment limit and then $h\downarrow0$. This proves the force law without differentiating an uncontrolled remainder.

## 6. Axial preload and lift of a sliding annular seat in three dimensions

This separate problem has an exact full-contact solution **without** a fibre hypothesis. A homogeneous isotropic annular cylinder $r_i<r<r_o$, $0<z<h$ is compressed between smooth rigid planes. Its cylindrical sides are traction free. Prescribe approach $u+\varphi x$ on top and zero normal displacement at the base. Keep small-displacement reference normals. Let $E_w,\nu_w$ be its constants. A compatible displacement field is

$$
 \begin{aligned}
 h w_z&=-(u+\varphi x)z,\\
 h w_x&=\nu_w[ux+\varphi(x^2-y^2)/2]+\varphi z^2/2,\\
 h w_y&=\nu_w(u+\varphi x)y .
 \end{aligned}
$$

Differentiation leaves only $\sigma_{zz}=-E_w(u+\varphi x)/h$ as a nonzero stress. This solves equilibrium and all tangential and side conditions. Uniqueness of stress follows by the elastic energy identity after removing tangential rigid motions. For $A_w=\pi(r_o^2-r_i^2)$ and $I_w=\pi(r_o^4-r_i^4)/4$ it gives

$$
 \boxed{\begin{aligned}
 p_w(x)&=P/A_w+Mx/I_w, &
 k_w&=E_w A_w/h, & k_{\rm rock}&=E_w I_w/h,\\
 |M|&\le P\frac{I_w}{A_w r_o}
 = P\frac{r_o^2+r_i^2}{4r_o}, && P\ge0 .
 \end{aligned}}\tag{E14}
$$

Here $M$ is conjugate to $\varphi$ and $P$ is the **current** compressive resultant. Rotate axes for a vector tilt. The inequality is necessary and sufficient for the full-contact solution to satisfy unilateral contact. Equality marks zero pressure at the outermost point for a nonzero moment. Thus the axial and rocking terms of B1 are exact for this particular sliding insert with actual thickness and modulus. They do not represent a washer bonded to the sheet or a plate with nonuniform support. With $P=0$ an unbonded free seat cannot carry a pure couple on this branch.

### Bounds after the seat starts to lift

For imposed approach $d_w=u+\varphi x$ with unilateral contact at both smooth planes, let $\mathcal E$ be the minimized three-dimensional energy. Then

$$
 \frac{E_w}{2h}\int (d_w)_+^2\,dA\le\mathcal E
 \le\frac{E_w}{2h}\int d_w^2\,dA . \tag{E15}
$$

The top and bottom nonpenetration constraints imply shortening at least $d_w$ on each vertical line. Minimizing the elastic density over other strains gives $E_w\epsilon_{zz}^2/2$ and Jensen gives the lower bound. The bilateral displacement above is a feasible upper trial even if its traction changes sign. For complete detachment $u\le-|\varphi| r_o$ the zero field gives zero energy. For partial contact the lower integral is elementary. Rotate so $\varphi>0$, set $\xi_R=\arccos(\max(-1,\min(1,-u/(\varphi R))))$, and subtract the inner disk value from the outer disk value of

$$
 2R^2\left[
 u^2(\xi_R/2-\sin(2\xi_R)/4)
 +2u\varphi R\sin^3(\xi_R)/3
 +\varphi^2R^2(\xi_R/8-\sin(4\xi_R)/32)\right].
$$

This is integration over vertical strips $x=R\cos v$. The positive part of E14 alone is generally not the post-lift pressure. It would ignore three-dimensional strain compatibility.

## 7. Closed rotation and shear of a tensioned shank

Take a symmetric span $-L/2<z<L/2$ (here $L=l_s$, not the plate period), flexural rigidity $B=E_b I_b$, shear rigidity $S_b=\kappa G_b A_b$, and a prescribed tensile preforce $T>0$ with fixed load axis. Specify the second variation by the doubled work

$$
 \int\left[B\phi'^2+S_b(w'-\phi)^2+T w'^2\right]dz .
$$

Here $w$ is lateral displacement and $\phi$ cross-section rotation. This is a conservative beam-column model with a specified initial-stress term. Follower forces and an unmodeled preload return path are excluded. Let $\Delta$ denote the chord displacement of the outer pickups before bearing slip, $\alpha$ their mean imposed rotation, $\theta$ the rotation difference. Use positive linearized bearing compliance $C_{\rm br}$ in series and rotational compliance $j$ at each seat. Write $\psi,\xi$ for mean and difference of beam end rotations, and $F$ for constant lateral force. Set

$$
 q_b=\frac{S_b}{S_b+T},\quad
 \lambda=\sqrt{Tq_b/B},\quad x=\lambda L/2,\quad
 g=\frac{2q_b}{\lambda}\tanh x,\quad
 c_b=\frac{L-g}{T},\quad k_d=\frac{B\lambda}{2}\coth x .
$$

Stationarity gives $w'=(F+S_b\phi)/(S_b+T)$ and $-B\phi''+Tq_b\phi=q_b F$. Hence

$$
 \boxed{\phi(z)=F/T+(\psi-F/T)\frac{\cosh(\lambda z)}{\cosh x}
 +\frac{\xi}{2}\frac{\sinh(\lambda z)}{\sinh x}.}\tag{E16}
$$

Integrating $w'$ gives $\Delta-C_{\rm br}F=c_bF+g\psi$. The two end moment combinations $B(\phi'_+-\phi'_-)$ and $B(\phi'_++\phi'_-)/2$ equal $Tg\psi-gF$ and $k_d\xi$. This proves the reduced doubled work including the seats,

$$
 \frac{(\Delta-g\psi)^2}{c_b+C_{\rm br}}+Tg\psi^2+k_d\xi^2
 +K(\psi-\alpha)^2+(\xi-\theta)^2/(2j),\qquad K=2/j .
$$

Eliminate $\psi,\xi$ by completing squares. With $\widehat g=Kg/(K+Tg)$, $\widehat c=c_b+C_{\rm br}+g^2/(K+Tg)$ and $\widehat k=(1/k_d+2j)^{-1}$ one obtains

$$
 \boxed{2\mathcal E_{\rm shank+seats}=
 \frac{(\Delta-\widehat g\alpha)^2}{\widehat c}
 +T\widehat g\alpha^2+\widehat k\theta^2,\qquad
 F=\frac{\Delta-\widehat g\alpha}{\widehat c}.}\tag{E17}
$$

The rotations in E16 use $\psi=(K\alpha+gF)/(K+Tg)$ and $\xi=\widehat k\theta/k_d$. Identical smooth inserts of E14 at the pickups remain fully seated only while both moment magnitudes obey

$$
 \boxed{\max_\pm\left|\frac{\widehat g}{2}(F-T\alpha)
 \pm\widehat k\theta\right|
 \le P\frac{r_o^2+r_i^2}{4r_o}.}\tag{E18}
$$

Indeed the two spring moments follow from $(\psi-\alpha)/j$ and $(\xi-\theta)/(2j)$. In a single plane the maximum is the sum of the two absolute terms. For $\alpha=\theta=0$ the full-contact threshold is $|F|\le P(r_o^2+r_i^2)/(2r_o\widehat g)$. Set $P=T$ only when the load path supplies that compression on each seat. Axial unloading must update $P$. If shear and moment stations are distinct, transport moments as in B6 before applying E14. The smooth insert transmits no frictional shear. Hole bearing provides the separate lateral path.

As $T\downarrow0$, $g\to L$, $c_b\to L/S_b+L^3/(12B)$ and $k_d\to B/L$. Thus $\widehat c\to C_{\rm br}+L/S_b+L^3/(12B)+L^2j/2$ and $\widehat k\to(L/B+2j)^{-1}$. With $s_p=\Delta-L\alpha$ this recovers B7 algebraically for a maintained linear seat. E14 shows why that limit need not be a realizable dry joint at zero preload. With $T>0$ the common rotation term survives. Substituting two changed scalars into B10 alone would omit work. One must model the balancing preload and rederive the member tangent and contact constraints.

## 8. Elastic pin surface and a change in the number of roots

Allow the pin surface itself to deform in plane stress over the same contact thickness. Use a separate elastic sleeve with constants $E_p,\nu_p$ and inner radius $a/\beta_p$ bonded to a translating rigid core, $\beta_p>1$. The nominal contact radius on both bodies is $a$. An initial mismatch enters through $c$ in the linearized gap only. The translation is that of the core relative to the clamped sheet. This sleeve must be distinct from any bending or local work already included in the shank. It does not describe a solid, unsupported free disk under nonzero resultant.

Use the signed transfer $s_n(\beta,\nu)$ of E1–E2 also for $0<\beta<1$. Define

$$
 \boxed{\displaystyle
 s_n^p=-s_n(1/\beta_p,\nu_p),\quad
 \widetilde s_n=s_n(\beta,\nu)+(E/E_p)s_n^p,\quad
 H=1+E/E_p .}\tag{E19}
$$

At the outer radius of the sleeve $\sigma_{rr}=-p$ again, but closure is relieved by the **negative** radial displacement relative to the core. Integrating the state towards negative log radius and reversing the displacement gives E19. Positivity follows by elastic work. For $n\ge2$ the full-disk limit is $(2n-1+\nu_p)/(n^2-1)$. Indeed take the regular Airy powers $x^{n+2},x^n$ with coefficients $-1/[2(n+1)],1/[2(n-1)]$ in the normalization of E3. They give unit compressive traction and zero shear at $x=1$. Cutting off towards the core gives the same exponential estimate as E3. If $E_p=E,\nu_p=\nu$, the two unbounded-domain high-order coefficients sum to $4n/(n^2-1)$, cancelling the term of order $1/n^2$.

E4–E7 hold with the summed multipliers. For E8 use their actual tails. For E11 normalize the operator by $H$, replacing $E$ by $E/H$ and $s_n$ by $\widetilde s_n/H$ everywhere in that calculation, including the constant $\kappa_b$. Equivalently, at fixed measured resultant the leading logarithmic compliance is the sum of the two half-space contributions. For the E13 release in physical energy use the same normalization. No change of pressure phase or guessed arc is required.

At zero clearance write $\widetilde q$ for the new minimum. For every unit-resultant measure the additional first harmonic is fixed, and all higher terms and the constant term add nonnegative energy. Thus

$$
 \widetilde q\ge q+(E/E_p)s_1^p .\tag{E20}
$$

In general one should not sum two independently optimized unilateral compliances. The pressure must be the same on both bodies. For fixed $\beta_p$ the limiting $\widetilde q$ at $\beta\downarrow1$ is $(E/E_p)q_p$ where $q_p$ is the sleeve-only minimum. The lower bound follows by discarding the sheet. For the upper limit take a finite polynomial approximation to the sleeve optimum by E6 and then let the sheet coefficients vanish. Strict increase in $\beta$ survives, so a support transition exists only if this floor lies below the critical compliance converted to $q$ units.

**Certified comparison.** Keep the 20 mm overlap, $\beta=1.8$ and all B13 constants of §3. The rigid pin gives two roots. Set $\beta_p=5/4$, $E_p=E$, $\nu_p=\nu=0.3$. E2 and E19 give $0.18785259\le s_1^p\le0.18785260$. By E20 the new $C$ exceeds $1.77736$ mm$^{-1}$. The minimum of B14 is strictly positive already at the certified lower bound. Thus this sleeve eliminates both roots for **each** normal observation, without solving for its full pressure. This is a component counterexample to treating the rigid-pin count as insensitive to local pin compliance. It is conditional on keeping the other ports and their work unchanged.

## 9. Reproduction, references and boundaries

From the repository root run with Python 3.10+ and assertions enabled.

~~~sh
python3 verification/analytical_validation/elastic_contact_certificate.py
~~~

The [script](../verification/analytical_validation/elastic_contact_certificate.py) uses exact rational projectors for $n\ge2$ and a positive series for $2\operatorname{atanh}((\beta-1)/(\beta+1))$ with a geometric tail for $n=1$. It bounds both E8 tails and tests the cubic, mixed term and tilt conditions using the same [free-mode interval](../verification/analytical_validation/slip_count_certificate.py) as B14. It verifies the elastic-sleeve exclusion in E20 and checks seat resultants and unreduced versus condensed beam work. The free-spectrum enclosure is inherited. These arithmetic tests do not certify the analytic limit arguments or identify a physical joint.

The frictionless pin literature includes [Ciavarella and Decuzzi, Part I (2001)](https://doi.org/10.1016/S0020-7683(00)00289-4) on elastic similarity and [Iyer (2001)](https://doi.org/10.1016/S0020-7683(01)00054-3) on pinned connections. The present transfer specifies a finite clamped outer circle and a rigid pin. The proofs and intervals here refer to that boundary condition. No priority claim or validation against those papers is implied.

The three problems use different boundaries. E10 uses the elastic bore with the B13 bilateral seats and zero shank preforce. E14–E18 describe a different prestressed branch. The pressure of a partially lifted three-dimensional insert, finite-thickness bore contact with bolt flexure across the thickness, friction and the prestressed folded member remain outside these solutions. A support radius must come from an actual boundary or a matched subproblem. It cannot be inferred solely from nominal bolt diameter.

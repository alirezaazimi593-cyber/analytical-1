# From a bolt cell to the initial buckling slope

[Related plate model, §2.3](../manuscripts/paper-1-journal/article.md#23-when-shear-transfer-enters-the-stability-problem) · [Face-slip notation](SLIP_AND_COUNT.md) · [Reproduction](../verification/analytical_validation/bolt_cell_certificate.py)

**Question.** Can the cancellation in V6 actually be reached by changing a diameter? This requires more than the slip stiffness of a bolt. A head that transmits moments also restrains relative rotation. Even for identical sheets this changes the cancellation condition. For one family of cells there can be two diameters, a double root or none.

This is an exact reduction **within the component model specified here**. It predicts incremental work. It does not identify a joint from nominal dimensions alone. The force path, bearing state, effective lengths, elastic moduli, support radii and interface definitions are inputs. A fixed bolt has a fixed stiffness, whereas the count theorem varies total stiffness at fixed ratios. These are different design questions.

## 1. Ports and choice of state

Use local axes with the transfer plane at $z=0$. The generalized extensions are normal opening $g_p$, slip $s_p$ at that plane, and relative tilt $\theta_p$ of the sheet normals. The generalized forces are tension $P$, shear $F$ and the couple $M$ about the same plane. Work is $P g_p+F\cdot s_p+M\cdot\theta_p$. Tilt components are slopes of the normal in the two tangent directions, with the corresponding work-conjugate bending moments. One bending plane is written at a time. All compliances are incremental. A symbol $C$ for translation has units mm/N, a rotational compliance has units 1/(N mm).

Adopt a small-displacement, frictionless, concentric cell. Use a linear elastic tensile chain and linear rotational seats with no local lifting in that idealization. A bilateral seat can represent a bonded elastic insert or an incremental law on a branch with full seating. A dry uncompressed washer that can lift requires a different seat law. No finite clamping pressure is applied to the global contact problem of V1. A preloaded assembly needs a separate prestate and contact linearization. In particular the following series compliance of the tensile path is not the tangent of the entire clamped joint before separation.

The outer ports connect to the plate fields. Use only **unresolved** deformation in the cell. A local annulus, a bearing zone or a length of sheet already resolved in the outer work must not be added again. The optional annulus below can be a distinct flexible washer. Using it for a portion of the sheet requires replacing that portion or an energy-consistent matching calculation. The numerical example uses no flexural annulus.

## 2. Normal path and rotational seats

Let segment $j$ in the tensile path have length $l_j$, modulus $E_j$ and area $A_j$ (use a specified effective tensile area in a threaded segment). For an elastic annular layer at seat $i$ use inner diameter $d_{h,i}$, outer diameter $d_{w,i}>d_{h,i}$, effective thickness $a_i$ and normal modulus $E_{n,i}$. In this idealization the layer consists of independent axial fibres. Let

$$
 A_{w,i}=\frac{\pi}{4}(d_{w,i}^2-d_{h,i}^2),\qquad
 I_{w,i}=\frac{\pi}{64}(d_{w,i}^4-d_{h,i}^4).
$$

An axial shift $u$ and tilt $\varphi$ impose fibre extensions $u+x\varphi$. Integrating their squares gives $A_w u^2+I_w\varphi^2$ by symmetry. With optional extra flexural compliances $c_{0i},c_{1i}$ from below, the result is

$$
 \boxed{\displaystyle
 C_n=\sum_j\frac{l_j}{E_j A_j}+
 \sum_i\left(\frac{a_i}{E_{n,i}A_{w,i}}+c_{0i}\right),\quad
 k_n=C_n^{-1},\quad
 j_i=\frac{a_i}{E_{n,i}I_{w,i}}+c_{1i}.}
 \tag{B1}
$$

Series addition follows by summing complementary energies under a common force or couple. A circular smooth shank of diameter $d_b$ has $A_b=\pi d_b^2/4$ and $I_b=\pi d_b^4/64$.

### Optional closed flexural correction

Take a separate isotropic Kirchhoff annulus of outer radius $b$, inner radius $\lambda b$, $0<\lambda<1$, and rigidity $D_w=E_w t_w^3/[12(1-\nu_w^2)]$. Clamp the outer edge and bond the inner edge to a rigid translating and tilting boss. Write $l=\log(1/\lambda)$ and $p=1-\lambda^2$. The two compliances are

$$
 \boxed{\displaystyle
 c_0=\frac{b^2(p^2-4\lambda^2 l^2)}{16\pi D_w p},\qquad
 c_1=\frac{(1+\lambda^2)l-p}{4\pi D_w(1+\lambda^2)}.}
 \tag{B2}
$$

**Derivation.** In radius $x=r/b$ write $w=u h_0(x)+b\varphi h_1(x)\cos\alpha$. Orthogonality decouples the harmonics. Put $v=x^2-1$ and take

$$
 \begin{aligned}
 h_0&=a(v-2\log x)+c\,v\log x,\\
 h_1&=m\,v^2/x+n(x\log x-v/(2x)).
 \end{aligned}
$$

They solve the unloaded biharmonic equation and have zero value and slope at 1. Enforce $(h_0,h_0')=(1,0)$ and $(h_1,h_1')=(\lambda,1)$ at $\lambda$. This gives $c=2p/(p^2-4\lambda^2l^2)$, $a=-c(2\lambda^2 l+p)/(2p)$, $m=1/[2((1+\lambda^2)l-p)]$ and $n=-2(1+\lambda^2)m$. With $L_j h=h''+h'/x-j^2 h/x^2$, integration by parts of the bending work gives stiffnesses $2\pi D_w\lambda(L_0 h_0)'/b^2=8\pi D_w c/b^2$ and $\pi D_w[-\lambda h_1''+\lambda^2(L_1 h_1)']=-4\pi D_w n$, evaluated at $\lambda$. Indeed at the inner circle the gradient agrees with the rigid motion, so the Hessian has only its normal-normal component. The boundary terms are the normal bending moment times normal slope and the negative outward derivative of the Laplacian times displacement. The inward radial normal of the annulus fixes the signs. Inverting yields (B2). Positivity follows from $\sinh l>l>\tanh l$ for $l>0$.

## 3. Hole bearing, clearance and the change of tangent

Specify a circular radial foundation at each shear pickup. Its radius is $R_i$, sheet thickness $t_i$, effective radial deformation length $b_i>0$ and effective modulus $E_{r,i}$. Put $H_i=R_i t_i E_{r,i}/b_i$. Take the initial radial clearance $c_i=(d_{h,i}-d_b)/2\ge0$. The following is a projected-gap law on the reference circle, with fixed radial normals. It is not the finite-motion geometry of two contacting cylinders. For relative centre displacement $u$ the stored energy is

$$
 W_i(u)=\frac{H_i}{2}\int_{-\pi}^{\pi}(u\cdot n(\alpha)-c_i)_+^2\,d\alpha,
 \qquad n=(\cos\alpha,\sin\alpha).
$$

For $s=|u|\le c_i$ the resultant vanishes. For $s>c_i$ set $\omega=\arccos(c_i/s)$. Integrating over the active arc $(-\omega,\omega)$ in axes along and across $u$ gives

$$
 \begin{aligned}
 |F|&=H_i s(\omega-\sin\omega\cos\omega),\\
 k_\parallel&=H_i(\omega+\sin\omega\cos\omega),\\
 k_\perp&=H_i(\omega-\sin\omega\cos\omega).
 \end{aligned}\tag{B3}
$$

The force is parallel to $u$. Differentiate the radial force for $k_\parallel$ and divide it by $s$ for $k_\perp$. Equivalently integrate $H_i nn^T$ over the active arc. Its moving endpoints have zero pressure. At zero clearance the energy is quadratic even at the origin, so both tangents are $\pi H_i/2$. The series bearing compliance is then

$$
 C_{\rm br}=\sum_i\frac{2b_i}{\pi R_i t_i E_{r,i}}. \tag{B4}
$$

At positive clearance a centred, unengaged hole has **zero** tangent. For monotone collinear motion through two pickups in series with no other shear path, the slack extends to $s_0=\sum_i c_i$. In a symmetric cell with prescribed zero relative tilt, close to engagement the total imposed slip satisfies

$$
 |F|\sim\left(\frac{|s_p|-s_0}
 {\displaystyle\sum_{c_i>0}\left(\frac{3\sqrt{c_i}}{4\sqrt2 H_i}\right)^{2/3}}\right)^{3/2},
 \qquad |s_p|\downarrow s_0,\quad |s_p|>s_0 .
 \tag{B5}
$$

Indeed $\omega-\sin\omega\cos\omega\sim2\omega^3/3$ and $\omega^2\sim2(s-c_i)/c_i$. Invert each force law, sum the excess displacements and use $O(|F|)=o(|F|^{2/3})$ for all regular compliances. At least one $c_i>0$ is needed. This exponent belongs to the radial foundation. A frictional bypass, initial offset or a different contact model can change it. Beyond seating use (B3) in the actual loading directions. A finite seated force may also require revising the outer prestress.

## 4. Bending, shear and moment transfer in the shank

Let $z_-<0<z_+$ locate the two shear resultants. The distance between them need not equal the tensile length. Use a Timoshenko beam with positive $EI(z)$ and $\kappa GA(z)$, constant shear $F$, and no intermediate loads. At $z_i$ a seat transfers a moment through the rotational compliance $j_i$ referred to that pickup. Its lateral bearing displacement is independent of this moment. If the actual seat and bearing stations differ, transport their loads and add any intervening flexible segment before using this representation.

For end displacement $u$ and beam tilt $\varphi$, the transfer-plane displacement is $u-z\varphi$. Its derivative is $(u'-\varphi)-z\varphi'$. Thus the force conjugate to shear strain is $F$ and the one conjugate to curvature is $M-zF$. The same lever applies to an end rotation jump. Summing twice the complementary energy gives

$$
 C_{\rm br} F^2+
 \int_{z_-}^{z_+}\left(\frac{F^2}{\kappa GA}+\frac{(M-zF)^2}{EI}\right)dz
 +\sum_{i=\pm}j_i(M-z_i F)^2 .
$$

Define $J_m=\int z^m/(EI)\,dz+\sum_i j_i z_i^m$ for $m=0,1,2$, and $C_t=C_{\rm br}+\int 1/(\kappa GA)\,dz+J_2$. On any uniform segment $[a,b]$ each moment integral is $(b^{m+1}-a^{m+1})/[(m+1)EI]$. Differentiation and inversion give

$$
 \begin{pmatrix}s_p\\\theta_p\end{pmatrix}=
 \begin{pmatrix} C_t&-J_1\\-J_1&J_0\end{pmatrix}
 \begin{pmatrix} F\\M\end{pmatrix},
 \qquad
 \boxed{\displaystyle
 2W_{t\theta}=\frac{|s_p+(J_1/J_0)\theta_p|^2}{C_t-J_1^2/J_0}
             +\frac{|\theta_p|^2}{J_0}.}\tag{B6}
$$

Cauchy–Schwarz gives $J_1^2\le J_0J_2$, and the shear term makes the denominator strictly positive. Translating the reference plane by $a$ changes $s_p$ to $s_p+a\theta_p$ and $J_1$ to $J_1-aJ_0$, preserving the work. At zero couple the measured shear stiffness is $1/C_t$. At zero relative tilt it is $1/(C_t-J_1^2/J_0)$. A single scalar cannot describe both tests in a general asymmetric joint. For a general bearing tangent, replace the scalar bearing compliance by the sum of the two transformed inverse tangent matrices in common axes, on a positive definite branch.

For a reflection-symmetric cell $J_1=0$. For a uniform span $l_s$ and identical seat compliances $j$ this reduces to

$$
 \boxed{\displaystyle
 k_t=\left(C_{\rm br}+\frac{l_s}{\kappa G_b A_b}
 +\frac{l_s^3}{12E_b I_b}+\frac{l_s^2 j}{2}\right)^{-1},
 \qquad k_\theta=\left(\frac{l_s}{E_b I_b}+2j\right)^{-1}.}
 \tag{B7}
$$

Here $G_b=E_b/[2(1+\nu_b)]$ for isotropic material. A free **external** rotational release can eliminate the last channel by minimizing over the released tilt. Simply making the seats soft also changes $k_t$ through the lever terms. The two operations are different.

## 5. What changes in the plate theorem

Use the pressure-free periodic problem and hypotheses of [V1–V5](SLIP_AND_COUNT.md), including isolation of the carrier, with a symmetric uncoupled cell, a common fixed interior averaging window $\mathcal A$ and $g_p=P_{\rm obs}g$ (point or average). Use $s_p=\mathcal A s$ and $\theta_p=-\mathcal A\nabla g$. The sign of tilt is immaterial here. Let $r_x,r_y>0$ be the two shear stiffnesses divided by $k_n$ in plate axes and $\Lambda=k_\theta/k_n\ge0$ in length squared. Physical examples below use $r_x=r_y=r$. A site of normal weight $k$ has doubled work

$$
 k\left\{(P_{\rm obs}g)^2+r_x|\mathcal A s_x|^2+
 r_y|\mathcal A s_y|^2+\Lambda|\mathcal A\nabla g|^2\right\}. \tag{B8}
$$

These averages are bounded on the plate energy space. There is no point sampling of a slope. This law prescribes the port mapping, including its area independently of the internal layer radii. It is not a derivation of the footprint from the washer. The formula for an asymmetric cell is (B6), for which the following symmetry argument is not asserted.

With $H,T,\rho,f,S,X,Y,U,V,e$ from V2 define $P_1=U/e$, $Q_1=V/e$, $P_2=X/e$, $Q_2=Y/e$. Put

$$
 \begin{aligned}
 a_x&=r_x X^2+\Lambda P_1^2,&
 a_y&=f^2+r_y Y^2+\Lambda Q_1^2,\\
 b_x&=r_x U^2+\Lambda P_2^2,&
 b_y&=S^2+r_y V^2+\Lambda Q_2^2,\\
 c_x&=r_x XU+\Lambda P_1P_2,&
 c_y&=fS+r_y YV+\Lambda Q_1Q_2,\\
 A_*&=H^2+(a_x+a_y)/2,& B_*&=(b_x+b_y)/2,\\
 D_*&=a_y-a_x,& C_*&=c_y-c_x .
 \end{aligned}\tag{B9}
$$

### Initial-slope theorem, including the exceptional mixed term

Write $d=\sigma_\star-\sigma_0$. The objective remains total normal stiffness with the ratios held fixed as it is scaled. Assume $\rho^2 T^2\ge A_*$. Then as $d\downarrow0$,

$$
 K_\infty^\star=\frac{Ld}{A_*}+O(d^2),\qquad
 K_{4,\rm aligned}=\frac{Ld}{H^2+\min(a_x,a_y)}+O(d^2). \tag{B10}
$$

For this initial-slope result the tilt bound suffices without $B_*>A_*$. Equal uniform rows at the cuts attain the continuous slope. The exact least number of sites attaining that slope, allowing arbitrary locations and weights, is

| Condition | Minimum | Example on the two cuts, all weights equal |
|---|---:|---|
| $D_*\ne0$ and $C_*\ne0$ | 6 | Two regular triples |
| $D_*=0$ and $C_*\ne0$ | 4 | Aligned antipodal pairs |
| $D_*\ne0$ and $C_*=0$ | 4 | Antipodal pairs whose diameters are perpendicular |
| $D_*=C_*=0$ | 4 | Antipodal pairs at any relative phase |

The last two rows are conditional algebraic cases. We do not presume they occur for the two benchmarks. Antipodes are separated by $L/2$ along the period. Perpendicular diameters refer to a shift of $L/4$ in the angular variable converted to length.

**Proof.** Use the amplitudes $a,b$, row sign $j$, unit vectors $n,n_\perp$, and affine gap $\ell$ of V4. Up to overall signs, the two added observations are

$$
 (jP_1 a+P_2 b)\cdot n_\perp,\qquad
 \partial_y\ell+(Q_1 a+jQ_2 b)\cdot n .
$$

They follow by differentiating $F a+\Sigma b$ before averaging. On the orbit $|a|=1$, $b=0$, $\ell=H$, $p=0$, contact is admissible on the entire overlap. The phase-averaged work profile is V5 with the two directional weights, plus $\Lambda(q^2\bar F^2+(\bar F')^2)/2$. The positive hyperbolic expansion makes the maximum strict at the two cuts, with value $A_*$. Testing all phases gives $K\ge Ld/A_*$. On the uniform pair the free work is bounded below by $A_*|a|^2+(B_*+\rho^2 T^2)|b|^2$ by the endpoint bound of V4. The additional affine tilt square is nonnegative and decoupled from the waves. This proves attainment to first order on the free space.

For necessity, take a weak limit of normalized designs approaching the lower slope, allowing zero weights. Free tests pass to the limit, so the strict profile forces support on the cuts and equality for every phase. In the notation of V6 the stationarity tests on the two constant slips give $m_+=m_-=0$ because $r_x X,r_y Y>0$. Equality for all phases gives $D_*(R_++R_-)=0$. Vary $b$ in either direction and interpolate the two endpoint amplitudes as in V6. This is feasible locally by strict endpoint slopes. The derivative of the extra constant $\partial_y\ell$ multiplies a first moment and vanishes. The mixed test therefore becomes

$$
 [\rho HT+(c_x+c_y)/2](p_+-p_-)I_2+C_*(R_+-R_-)=0 .
$$

The trace forces equal masses. When both coefficients are nonzero, each second moment vanishes, so the Gram matrix of $1,\exp(iqx),\exp(2iqx)$ on each row has rank three. Otherwise two sites per row are still necessary and must be equal antipodes at count four. Their traceless second moments are equal for aligned diameters and opposite for perpendicular diameters. This gives the listed alternatives.

Conversely, the indicated moments make the $a$ block isotropic and the mixed block zero. The remaining wave work in $b$ is nonnegative. The endpoint tilt bound supplies at least $A_*|b|^2$. Regular triples integrate all these quadratics exactly. For aligned antipodes at arbitrary detuning the $a$ block instead has eigenvalues $H^2+a_x,H^2+a_y$, with the smaller attained by a pure $a$ and constant gap. This proves the free identities.

For clarity about the remainder, for each fixed attaining prescription of total weight $k$, normalize $G=L$. Its two rows control the affine gap and constant slips after the common rigid motions are removed. A free trial gives stable energy $O(k)$ and bounded kernel coordinates. Deleting the stable part of energy norm $s$ requires only a constant gap repair $O(s)$ by the plate embedding. The observations are bounded, so the change of normalized row work is $O(s)$ and the change of $G$ is $O(s^2)$ by spectral orthogonality. The stable gap absorbs the error using $c s^2-Cks\ge -C^2k^2/(4c)$. Thus the critical stress increment lies between $kA_{\rm free}/L-O(k^2)$ and $kA_{\rm free}/L$ for the corresponding positive free minimum. Inverting these bounds proves (B10). This argument does not assert exact optimality at fixed positive load, nor a large-count coefficient for the added rotational channel.

### Cancellation, tolerance and uncertainty

For $r_x=r_y=r$ and $\Delta=X^2-Y^2>0$ define $r_0=f^2/\Delta$ and $\gamma=(Q_1^2-P_1^2)/\Delta$. The aligned solution and its relative excess are

$$
 \boxed{\displaystyle r_{\rm align}=r_0+\gamma\Lambda,\qquad
 \eta=\frac{|D_*|}{2A_*-|D_*|}.} \tag{B11}
$$

Only positive admissible ratios apply. For anisotropic cells use $r_x X^2-r_y Y^2=f^2+\Lambda(Q_1^2-P_1^2)$ directly. At $\Delta=0$ use the undivided identity. At $\Lambda=0$ (B11) recovers V6–V7. For an allowed relative excess $\tau\ge0$, the test is $|D_*|\le2\tau A_* /(1+\tau)$. Both sides after splitting the absolute value give affine inequalities in $(r_x,r_y,\Lambda)$. For fixed external coefficients one can test every vertex of a convex uncertainty polytope, including the tilt screen. For fixed signs the nonvanishing mixed term can likewise be checked by strict inequalities. Alternatively multiply by $k_n>0$ to obtain linear tests in the raw stiffnesses. A projected uncertain ratio box may overestimate the true uncertainty.

The same test can be used in reverse. For a symmetric cell with given $C_n,J_0$ and nonbearing tangential compliance $C_s=C_t-C_{\rm br}$, an exact aligned design requires

$$
 C_{\rm br}^{\rm req}=\frac{C_n}{r_0+\gamma C_n/J_0}-C_s . \tag{B12}
$$

For a positive denominator, negativity rules out every passive series bearing, zero requires the rigid-bearing limit, and a positive value prescribes the sum in (B4). For two identical pickups this fixes $b_i=\pi R_i t_i E_{r,i} C_{\rm br}^{\rm req}/4$. It does not determine a unique material or a unique pair of holes.

## 6. Exact diameter inversion and loss of solutions

Take a smooth circular shank, zero clearance, two identical seats, $d_h=d_b$, $d_w=\beta d_b$ with $\beta>1$, and $R_i=d_b/2$, $b_i=\alpha d_b$ with $\alpha>0$. Keep the tensile length $l_n$, shear span $l_s$, seat thickness $a$, sheet thickness $t$, moduli and external observation window fixed. Omit (B2). With $z=d_b^2$ define

$$
 \begin{aligned}
 N_c &=4l_n+8aE_b/[E_n(\beta^2-1)],&
 j_c &=64a E_b/[E_n(\beta^4-1)],\\
 J_c &=64l_s+2j_c,& C&=8\alpha E_b/(t E_r),\\
 D &=4l_s E_b/(\kappa G_b),&
 B &=64l_s^3/12+l_s^2 j_c/2 .
 \end{aligned}
$$

Here $D,B$ denote local coefficients only. Direct substitution in (B1), (B4) and (B7) gives

$$
 \begin{aligned}
 \pi E_b C_n&=N_c/z,& \pi E_b J_0&=J_c/z^2,&
 \pi E_b C_t&=C+D/z+B/z^2,\\
 \boxed{r(z)}&=\frac{N_c z}{Cz^2+Dz+B},&
 \boxed{\Lambda(z)}&=\frac{N_c}{J_c}z .
 \end{aligned}\tag{B13}
$$

Thus $r$ peaks at $z=\sqrt{B/C}$ with $r_{\max}=N_c/(D+2\sqrt{BC})$. Neither a steadily increasing ratio nor a unique inverse should be assumed. In contrast, all **absolute** stiffnesses $k_n,k_t,k_\theta$ increase strictly with $z$. On a fixed unperforated outer domain with the same ports and prestate, increasing these stiffnesses adds nonnegative work on every trial field. Critical stress for any fixed layout therefore cannot decrease. Minimizing the relative loss of four sites is a different objective from maximizing load with four purchased bolts. Hole weakening, pitch constraints and changing footprints invalidate this monotonicity argument if they change the outer problem.

Set $m=\gamma N_c/J_c$. For $\Delta>0$ and $\gamma\ge0$ the aligned condition is

$$
 \boxed{\mathcal P(z)=(r_0+m z)(Cz^2+Dz+B)-N_c z=0,\qquad z>0.}
 \tag{B14}
$$

**Complete root test.** Write $\mathcal P(z)=a_3z^3+a_2z^2+a_1z+a_0$. Then $a_3=mC$, $a_2=r_0 C+mD$, $a_1=r_0D+mB-N_c$ and $a_0=r_0 B$. The second derivative is positive on the positive axis and both ends are positive. If $a_1\ge0$ there is no root. Otherwise the minimum occurs at

$$
 z_c=\frac{-a_1}{a_2+\sqrt{a_2^2-3a_3a_1}} .
$$

A positive, zero or negative $\mathcal P(z_c)$ gives respectively zero, one double or two simple positive roots. At $m=0$ the two roots are $(-a_1\pm\sqrt{a_1^2-4a_2a_0})/(2a_2)$ when real and positive. For $m>0$ with two positive roots, the third is negative. With $Q=a_2^2-3a_3 a_1$ and $\xi=(9a_3a_2a_1-2a_2^3-27a_3^2a_0)/(2Q^{3/2})$, retain the positive entries of

$$
 z_j=\frac{2\sqrt Q\cos((\arccos\xi+2\pi j)/3)-a_2}{3a_3},
 \qquad j=0,1,2,\qquad d_{b,j}=\sqrt{z_j}\quad(z_j>0).
 \tag{B15}
$$

This follows by translating $z$ by $-a_2/(3a_3)$ and applying the triple-angle identity. Intersect with the admissible diameter range and the screens in §5. For $\gamma<0$ equation (B14) still applies, but the convexity classification need not. If the footprint varies with diameter, the carrier coefficients must also be recomputed.

**Critical bearing compliance.** With $a_1<0$ independent of $C$, the minimum is strictly increasing in $C>0$ since its derivative is $(r_0+m z_c)z_c^2>0$. As $C$ tends to infinity it tends to $a_0$. If it is negative at some $C$, there is exactly one larger value $C_*$ at which the roots merge. For $m>0$ the boundary can also be found by solving

$$
 (Dz+2B)(r_0+mz)^2-N_c z(r_0+2mz)=0,\qquad
 C_*=\frac{N_c}{z(r_0+m z)}-\frac D z-\frac B{z^2}.
 \tag{B16}
$$

Indeed differentiate the second expression with respect to $z$ and retain the positive stationary point giving $C_*>0$. It is unique by strict convexity at a double root and monotonicity in $C$. Near this boundary Taylor expansion gives

$$
 z_\pm=z_* \pm
 \sqrt{\frac{2(r_0+m z_*)z_*^2}{6m C_*z_*+2(r_0 C_*+mD)}}\,\sqrt{C_*-C}
 +O(C_*-C).
$$

The root sensitivity consequently diverges at coalescence. The reciprocal formula for $C_*$ evaluated at arbitrary $z$ is also an inverse design for $C$ without solving a cubic.

**Tolerance over a catalogue.** Write $R=Cz^2+Dz+B$, $u_x=P_1^2 N_c/J_c$ and $u_y=Q_1^2 N_c/J_c$. The two positive directional work factors multiplied by $R$ are

$$
 T_x=(H^2+u_x z)R+X^2 N_c z,\qquad
 T_y=(H^2+f^2+u_y z)R+Y^2 N_c z .
$$

The exact allowable diameter set for the aligned prescription at onset is specified, within the screens, by two polynomial inequalities of degree at most three,

$$
 T_x\le(1+2\tau)T_y,\qquad T_y\le(1+2\tau)T_x . \tag{B17}
$$

This is because $\eta=|T_y-T_x|/(2\min(T_x,T_y))$. It is enough to sort the positive real zeros of the differences and test each intervening interval and each endpoint. Intersecting sets across several overlaps gives a common-family test. For actual unscaled equal cells, the free trial additionally gives the necessary bound $Ld\le4 k_n\min(T_x,T_y)/R$ for those four sites. This one-sided rejection test cannot certify adequacy at a prescribed finite load.

## 7. Two reference overlaps and a counterexample to dropping tilt

Use the archived plate inputs of V2, $e=0.75$ mm and a $4$ mm by $4$ mm averaging window for slip and relative tilt. The window is a prescribed observation on the outer fields. It is not a circular pressure area. For the cell take millimetres and newtons, $E_b=E_n=E_r=200000$ N/mm², $\nu_b=0.3$, $\kappa=0.9$, $t=l_s=a=1.5$, $l_n=3$, $\beta=2$. These are **illustrative component assumptions**, with equivalent rotational seats referred to the shear pickups. They give $N_c=16$, $J_c=108.8$, $D=52/3$, $B=25.2$, $C=16\alpha/3$. No fits to measured stiffness or failure data enter these calculations.

| Overlap / clearance to edge (mm) | Opening | $r_0$ | $\gamma$ (mm$^{-2}$) | Aligned diameters for $\alpha=1/4$ (mm) | Excess at $d_b=2$ mm |
|---|---|---:|---:|---|---:|
| 20 / 5 | Point | 0.521555 | 0.020866 | 1.654139, 2.473950 | 0.3532% |
| 20 / 5 | Average | 0.521574 | 0.020866 | 1.654316, 2.473695 | 0.3528% |
| 40 / 10 | Point | 1.474867 | 0.014757 | None | 7.1723% |
| 40 / 10 | Average | 1.474921 | 0.014757 | None | 7.1727% |

For example, $d_b=2$ mm and $\alpha=1/4$ give $k_n\simeq157080$ N/mm, $k_t\simeq86764$ N/mm, $k_\theta\simeq92400$ N mm, $r\simeq0.55236$ and $\Lambda\simeq0.58824$ mm². These are cell properties. The last column compares initial normal stiffness **budgets** after scaling all channels together at fixed ratios. It is not the percentage change of the load of a member fitted with four such bolts.

* At 20 mm, point opening, the two roots lie in $[1.654138660,1.654138661]$ and $[2.473950290,2.473950291]$ mm. The critical $\alpha$ lies in $[0.298121406,0.298121407]$. For averaged opening its bracket is $[0.298068061,0.298068062]$.
* At $\alpha=0.30$ the peak shear ratio still exceeds $r_0$ for 20 mm. Dropping the rotational channel at unchanged shear stiffness therefore predicts two roots. Including it gives a positive minimum of (B14), so there is **no** aligned root. The check also locates both roots of the reduced law within the screened diameter interval.
* At 40 mm even $N_c/D=12/13$ is below $r_0$ for either opening, ruling out exact alignment for any $\alpha>0$ in this family. For $\alpha\ge1/4$ we also have $r<0.554$ while the zero-tilt lower threshold for 5% is above 0.8. Adding tilt only raises that threshold since $Q_1^2-P_1^2>(Q_1^2+P_1^2)/21$. Hence **no diameter meets the 5% test** for this prescribed layout in the screened family.
* The tilt and mixed-term screens hold throughout $0<d_b\le5$ mm, $\alpha\ge1/4$, using the rectangular enclosure $0\le r\le0.554$, $0\le\Lambda\le3.68$ mm². The actual radial law has $r>0$ for every finite $\alpha$ in this range. Within it, failure of exact alignment implies six sites are required for exact recovery of the slope. Failure of a 5% test for aligned sites does not exclude every other four-site prescription.

### Reproduction and limits

Run from the repository root with Python 3.10 or newer, assertions enabled.

~~~sh
python3 verification/analytical_validation/bolt_cell_certificate.py
~~~

The script reuses the [free-mode interval calculation](../verification/analytical_validation/slip_count_certificate.py). It checks the stepped-shank energy under reference shifts, inner boundary values and stiffness identities for three annuli, the uniform component reduction, spectral screens, diameter brackets, double-root brackets and illustrative comparisons. The bounds use rational outward arithmetic, including the tail of the series for $\log 2$. Bisection is used only to **enclose** algebraically characterized roots. The test is conditional on the archived free eigenvalue enclosure. It does not independently validate a continuum joint, the assumed seat and bearing dimensions, or the analytic estimates in the plate proof.

A mechanical application must specify the tangent state and measure or justify the effective layer dimensions, radial law, moment transfer and footprint. Compare independent opening, shear and rotation tests at matching reference planes. A shear-only measurement cannot identify the normal and rotational channels. Check the outer load path, perforation, pitch, edge distances, changes in contact, and failure modes separately. Nominal thread sizes, strength, preload and ultimate capacity are not inferred here.

For context on beam/plate representations with an equivalent pressure region see [Naruse, Kawasaki and Hattori (2009)](https://doi.org/10.1299/jcst.3.22). For a different preloaded force path see [NASA-STD-5020A, Appendix A.4.1](https://www.nasa.gov/wp-content/uploads/2018/01/nasa-std-5020a_w-chg_1_nasa_fastener_standards.pdf). Neither reference supplies the component parameters or validates the cancellation predictions here.

## 8. Elastic alternatives to the radial foundation

[Elastic contact, E1–E20](ELASTIC_CONTACT.md) replaces B3–B5 by a finite annular plane-stress problem. The logarithmic engagement law and the support-dependent B14 transition refer to that boundary condition. E14 identifies a full-contact three-dimensional realization of the B1 sliding layers and its first-lift limit. E17 reduces to B7 at zero shank preforce for a maintained linear seat. E20 gives a separate counterexample with an elastic pin sleeve.

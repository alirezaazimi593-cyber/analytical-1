# Fixed-disk principal symbol with translational membrane prestress

## 1. Correction and scope

The unloaded constants in RECTANGULAR_MIXED §2 and FOOTPRINT_TRANSITION remain correct for an unloaded membrane symbol (or an initial-stress model where geometric work acts only on bending). They are NOT the exact leading membrane constants if the model includes -sigma*t*|partial_x(u,v)|². Earlier MECHANICAL_REALIZATION used that full translational initial-stress form in its transfer but used the unloaded membrane principal constants for the asymptotic coefficient. This section corrects that mismatch. Fixed bending translational prestress is lower order; fixed rotary bending prestress or anisotropic prestress would require its own principal calculation. The correction does not change powers, positivity, parity or earlier exact carrier transfers.

For one homogeneous isotropic strip use C=Et/(1-nu²), mu=Et/[2(1+nu)], D=Et³/[12(1-nu²)], S=sigma*t>=0. The membrane plane Fourier matrix at (q,eta) is
$$
 (\mu |k|^2-Sq^2)P_\perp(k)+(C|k|^2-Sq^2)P_\parallel(k).
$$
For 0<=S<min(mu,C) it is positive at every nonzero wavevector with q nonzero. Its inverse is the sum of reciprocal coefficients times the corresponding orthogonal projectors. The disk multiplier squared has constant leading part 4/(pi a³ |k|³) and oscillatory part of that order as in RECTANGULAR_MIXED. Let Q=|q|, eta=Qv, then z=v/sqrt(1+v²) in [-1,1]. The measure factor dv/(1+v²)^(3/2)=dz. For an axial face port u-e w_x and transverse face port v-e w_y, the diagonal principal integrals are
$$
 \begin{aligned}
 J_x(S,e)&=\int_{-1}^1\left[
 \frac{z^2(1-z^2)}{\mu-S(1-z^2)}
 +\frac{(1-z^2)^2}{C-S(1-z^2)}+\frac{e^2}{D}(1-z^2)^2\right]dz,\\
 J_y(S,e)&=\int_{-1}^1\left[
 \frac{(1-z^2)^2}{\mu-S(1-z^2)}
 +\frac{z^2(1-z^2)}{C-S(1-z^2)}+\frac{e^2}{D}z^2(1-z^2)\right]dz.
 \end{aligned}                                                       \tag{1}
$$
Odd transverse cross terms vanish. Mixed slope-normal sign-odd terms and normal bending term are unchanged, since the bending inverse principal symbol is unchanged. With multiple independent parallel sheets sum J_x,J_y and the appropriate signed e/D and 1/D contributions. The full physical compliance principal matrix has factor 2/(pi² a³), with tangent diagonal J_x Q^-4,J_y Q^-4, mixed axial-normal -i sign(q)16 e/(15D) Q^-5, and normal 16/(15D) Q^-6 (sum over sheets). The scaled matrix remains SPD by integrating the positive membrane and bending energies in Fourier variables. The oscillatory part tends to zero by the same integrable change of variable proof; bounded S separated from mu,C gives uniformity by dominated convergence and compactness. Periodic normalization divides by L. The paired zeta aliases are
$$
 V_t=\frac{L^3}{360\pi^2a^3}\operatorname{diag}(\sum J_x,\sum J_y),\qquad
 V_n=\frac{L^5}{14175\pi^2a^3}\sum 1/D .                \tag{2}
$$
At S=0, J_x=4/(15mu)+16/(15C)+16e²/(15D), J_y=16/(15mu)+4/(15C)+4e²/(15D), exactly the older formula. For S>0 the membrane parts increase, not decrease.

## 2. Elementary closed evaluation

For 0<S<M put I_k(M,S)=int_{-1}^1 z^{2k}/(M-S+Sz²) dz. Then
$$
 I_0=2\arctan\sqrt{S/(M-S)}/\sqrt{S(M-S)},\qquad
 I_k=\frac{2}{(2k-1)S}-\frac{M-S}{S}I_{k-1}.
$$
For S=0 use I_k=2/[(2k+1)M]. Equivalently the positive convergent series in S/M or the integral avoids cancellation for very small S. Thus
$$
 J_x=I_1(\mu)-I_2(\mu)+I_0(C)-2I_1(C)+I_2(C)+16e²/(15D),
$$
$$
 J_y=I_0(\mu)-2I_1(\mu)+I_2(\mu)+I_1(C)-I_2(C)+4e²/(15D).
$$
These are closed formulas, not an approximation in the stress. The new inverse-model regression compares the axial expression against independent quadrature.

## 3. Interior finite-strip transfer under small fixed membrane stress

For the free/clamped homogeneous finite strip the scaled membrane characteristic roots are ±sqrt(1-S/mu), ±sqrt(1-S/C), in the coordinate Qy. This follows by substituting imaginary transverse frequency in the determinant of the two-projector symbol. At S=0 use confluent polynomial-exponential bases. For fixed S in a compact low-stress interval satisfying a uniform membrane coercivity bound on a half-line, the homogeneous boundary correction at fully interior footprints has the same exponentially small property as in RECTANGULAR_MIXED §6. To justify the boundary inverse: in scaled coordinates the coefficients and boundary operators are fixed; half-line decaying homogeneous solutions satisfying zero free traction or clamped data must vanish by the energy identity and half-line coercivity. Hence the finite half-line endpoint matching matrix is invertible. The opposite-boundary block is exponentially small in Qb, so its perturbation inverse is bounded in scaled coordinates (with a polynomial factor for confluent roots). Interior correction to the full-plane principal integral is exponentially small up to polynomial factors, because the footprints are a fixed positive distance from the edges. This argument does NOT infer free-edge positivity merely from the full-plane symbol: the half-line condition is separate.

In the two numerical models here the condition is verified by the membrane inequality of SPECTRAL_CERTIFICATES: subdivide the scaled half-line into intervals of unit length, use the local H1 estimate with bracket 1+1+6/5+12=15.2, and sum (no interior boundary restriction is needed for this energy bound). The stress resultant S is far below min(C(1-nu),mu)/18.2. The bending coercivity and boundary proof are unchanged for translational prestress, and a bounded normal bed is lower order. Distinct transverse rows have vanishing scaled cross terms by the same oscillating integral argument; distinct independent strip copies coupled only through a bounded mass-like normal bed have identical restrained/unrestrained leading constants, so orthogonal component decomposition also gives vanishing cross-row leading terms. For other folded geometry, surface instabilities, or different stress work, verify the corresponding bounds; do not automatically use the unloaded endpoint inverse.

## 4. Corrected numerical reference from MECHANICAL_REALIZATION

At d=10^-9 MPa, sigma=sigma0+d, the corrected V_t diagonal entries (mm/N) are (.3902773197487583,.7073830157504294) at e=0 and (1.073257150226739,.8781279733699245) at e=.75 mm. V_n remains 28909.1991736711. The exact continuous budgets and C6 in the older table are unchanged. At e=.75 the corrected C4=9.2839623678722994e-8 N/mm (old unloaded coefficient 9.283935278629252e-8). Sequential onset coefficient C4/d² is approximately 9.283962136617315e10 with the corresponding units. The relative correction to C4 is about 2.92e-6, small but nonzero. The earlier tests and numerical ledger are updated; historical unloaded-model results are distinguished from prestressed ones. No new interval or FE certificate is claimed.

For the shrinking footprint grid series of FOOTPRINT_TRANSITION, use the prestressed membrane inverse in the integrand if that work is retained. Its unloaded closed constants and numerical checks are not thereby prestressed formulas. The bending and fixed-radius powers, paired sign structure and count-dilation theorem are unaffected. No general moving-radius optimum is asserted.

## Second stationary-phase term for the hybrid scalar ports

INNER_DETUNING §2 gives the uniform scalar slow-strip term d_s |m|^-9/2 cos(4pi a|m|/L-5pi/4), with remainder O(|m|^-5), using the stressed membrane symbol and fixed disk. The normal bed changes slow/fast compliance by O(|m|^-8)/O(|m|^-10), respectively, for the identical independent strip-copy construction. Its shifted carrier aliases retain cos(4pi a j/L). These quantitative terms are not asserted for general folded mixed ports or variable footprints.

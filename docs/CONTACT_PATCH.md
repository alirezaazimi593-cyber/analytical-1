# Edge pressure, contact width and surface admissibility (stages 55–58)

The [global-minimum continuation](CONTACT_AFFINE.md) verifies confinement, leading masses and patch shrinkage for the fixed two-row surface problem under its strict geometry inequality. Its affine force balances also cover unequal finite-load patch masses. The later matching formulas here use the specified symmetric branch.

## Hypotheses on the symmetric branch

Use the two identical periodic plates, internal connector rows and zero-preload contact of [stages 53–54](CONTACT.md). Fix the longitudinal phase and one patch. Let $p\ge0$ be its pressure measure, $M=\int dp=m_1d+o(d)$, $m_1=L\Delta_0/\mathfrak b$; let $W$ be its support diameter and $x_c$ its midpoint. Assume the shrinking branch of stage 54, $W^2/M\to0,\ W/M\to0$, and the local gap representation $g=h+\mathscr G*p$ with $g\ge0,\ g|_{\operatorname{supp}p}=0$. Require $g\in C^1$, $h^{(4)}$ bounded and $\operatorname{osc} h''=o(M)$ on the patch. These are statements about the outer solution and reduced resolvent. They do not follow from plate energy alone.

## Green symbol, connected support and equilibrium pressure

For one contact trace the load is on a free edge of one plate and in the interior of the other. With $D_s$ the rigidity of **one** plate, their compliances add:
$$
 A_F=D_s^{-1}\{2/[(1-\nu)(3+\nu)]+1/4\},\qquad \kappa=A_F/\pi .
$$
The free moment fixes the decaying unloaded edge field to $w(0)[1+(1-\nu)|k|y/2]e^{-|k|y}$. The interior term follows by integrating $1/[D_s(\eta^2+k^2)^2]$ over transverse frequency with measure $d\eta/(2\pi)$. In the scaled transverse problem the prestress parameter is $N_x/(D_s k^2)$. Analytic inversion around the coercive unloaded half-space and whole-space problems gives the first correction $B_F|k|^{-5}$; boundaries a fixed positive distance away give exponentially small reflected terms for the uniform strip. For a periodic reduced convolution kernel assume the resulting expansion with $O(|k|^{-7})$ uniform remainder and bounded reduced low modes. With $k_n=2\pi n/L$, differentiation of the Fourier sine-log identity gives, off the source,
$$
 \mathscr G^{(4)}(x)=-\kappa/x^2+O(1+|\log(|x|/L)|),\quad
 \beta=\kappa\log(2\pi)-\frac2L\sum_{n\ge1} k_n^2(\widehat{\mathscr G}_n-A_F/k_n^3).
$$
Here $\beta$ is the finite part of $\mathscr G''-\kappa\log(|x|/L)$. For a load-dependent kernel the remainder estimates must be uniform and the finite part must tend to the reference value. Loss of a low-mode gap requires a separate projection at the pole.

In an open hole $(a,b)$ inside the pressure-support hull,
$g^{(4)}\le \sup |h^{(4)}|-\kappa M/(2W^2)<0$.
Nonpenetration gives $g=g'=0$ at both endpoints. For an interior $x$, subtract $c(t-a)^2(t-b)^2$ with $c=g(x)/[(x-a)^2(x-b)^2]$. Rolle's theorem applied successively (using the two endpoint slopes) gives $24c=g^{(4)}(\xi)<0$, contradicting $g(x)\ge0$. Thus the support is an interval.

Set $X=(x-x_c)/W$ on $[-1/2,1/2]$ and push forward $p/M$ to $\mu$. Twice differentiating the zero gap in distributions gives, for Lebesgue-a.e. $X$,
$$
 U_\mu(X)=\int\log|X-S|\,d\mu(S)
 =-h''(x_c)/(\kappa M)-\log(W/L)-\beta/\kappa+o(1).
$$
The error is uniformly bounded in essential supremum by the scaled oscillation of $h''$ and the supremum of the Green remainder at distances at most $W$. For $d\omega=dX/[\pi\sqrt{1/4-X^2}]$, substituting $2X=\cos\theta$ in the Fourier series of the log gives $U_\omega=-\log4$ and
$\int\log|X-S|T_n(2X)d\omega=-T_n(2S)/n$ for $n\ge1$. These identities extend to endpoint sources by integrability. Since the log kernel is nonpositive on this interval, its absolute integral against $\omega\otimes\mu$ is $\log4$; hence the exchange of integration also holds for bounded Chebyshev tests. Polynomial density proves $\mu\rightharpoonup\omega$. Integrating the constant test gives
$$
 W=4L\exp[-h''(x_c)/(\kappa M)-\beta/\kappa]\,[1+o(1)] .
$$
In particular the *force* carried by the middle half tends to $1/3$ and each outer quarter to $1/3$. A pointwise pressure asymptotic at finite $d$ requires stronger estimates.

## Outer matching, forces and critical-harmonic cancellation

A unit rigid relative opening makes bending and geometric work vanish. Testing equilibrium gives exactly $M=L\Lambda\bar g$, with $\bar g$ the mean opening on the two internal rows and equal patch masses. If $\Lambda=\lambda_1d+\lambda_2d^2+o(d^2)$ and $\bar g=\Delta_0+\bar g_1d+o(d)$, then $m_2=L(\lambda_2\Delta_0+\lambda_1\bar g_1)$. With $h''(x_c)=a_0+a_1d+o(d)$, $a_0=\Delta_0q^2,\ q=2\pi/L$, one obtains $W=LC_0 e^{-C/d}[1+o(1)]$, where
$$
 C=a_0/(\kappa m_1),\qquad C_0=4\exp[-\beta/\kappa-a_1/(\kappa m_1)+a_0m_2/(\kappa m_1^2)].
$$
Thus the prefactor in terms of $d$ additionally assumes a second-order mass expansion. Set $\mathcal R_1=a_1+m_1\beta$, the finite curvature of the first outer gap at the fixed symmetric patch center. Using $\lambda_2/\lambda_1=\mathcal J/L$ gives $\log(C_0/4)=C(\mathcal J/L+\bar g_1/\Delta_0-\mathcal R_1/a_0)$.

For $g_1(x,0)=g_{10}(0)+\sum c_n\cos(nqx)$, contact fixes $g_{10}(0)=-\sum c_n$. In the mean-opening minus curvature combination a harmonic has weight $(n^2-1)/\Delta_0$. Hence $c_1$ cancels. For $n\ge2$, if $H_n$ denotes the free strip compliance at the reference load, reciprocity and half-period translation give $c_n=(2m_1/L)[H_n(0,0)+H_n(o,o)+2(-1)^nH_n(0,o)]$. Put $C_s=m_1\kappa/q^2$. The explicit combination is
$$
 \frac{\bar g_1}{\Delta_0}-\frac{\mathcal R_1}{a_0}
 =-\frac{\lambda_1}{D_s}(o\epsilon^2-4\epsilon^3/3)
 +\frac1{\Delta_0}\sum_{n\ge2}(n^2-1)(c_n-C_s/n^3)
 -\frac{C_s}{\Delta_0}[\zeta(3)+\log(2\pi)] .
$$
The zero-mode term is the virtual work of two equal and opposite plate loads: the unit moment diagram rises as $y$ to $\epsilon$, remains at $\epsilon$ to $o-\epsilon$, and falls as $o-y$. The integral of its square gives the polynomial above. The subtracted $n^{-3}$ sequence is regularized starting at $n=1$; the residual tail after $N$ terms is $O(N^{-2})$. Adding a multiple of the base mode shifts both normalized observations equally and preserves $C_0$.

### Finite-width compliance used in the series

For $k=nq$ use the companion matrix $A$ with first three rows advancing $(w,w',w'',w''')$ and last row $(N_0 k^2/D_s-k^4,0,2k^2,0)$. Write $E(y)=\exp(Ay)$,
$$
 B_k=\begin{pmatrix}-\nu k^2&0&1&0\\0&-(2-\nu)k^2&0&1\end{pmatrix},
 \qquad S=\begin{pmatrix}B_k\\B_kE(b)\end{pmatrix}.
$$
For an interior source $\xi$, the unit shear jump and the four free-edge equations give
$$
 H_n(y,\xi)=D_s^{-1}e_1^T\left[
 {\bf1}_{y\ge\xi}E(y-\xi)e_4-
 E(y)S^{-1}\binom{0_{2\times1}}{B_kE(b-\xi)e_4}\right].
$$
Take limits from inside the strip for endpoint sources. This analytical representation requires invertible $S$; the critical harmonic was eliminated before using it. The series therefore needs no numerical transverse modes. Large growing exponentials in a transfer representation may lose floating-point precision; the regression evaluator uses decays from both free edges.

## Why the line solution is admissible in the overlap

For the first even branch at $0<\nu<1/2$, the Rayleigh bounds give $\sqrt{1-\nu^2}\le\eta=\sqrt{N_0/(D_sq^2)}<1$; the constant trial cannot attain equality at the upper end because its free moment is nonzero. Write $\phi=\sum_{j=\pm} A_j\cosh(r_js)$, $r_j=q\sqrt{1\pm\eta}$. The free shear makes both coefficients positive after common sign choice, since $\eta>1-\nu$. For width $b$, overlap $0<o<b$ and $F(y)=\phi(y+b/2-o)-\phi(y-b/2)$, the exact lower slope is
$$
 \min F'(y)=\gamma=2\sum_{j=\pm}A_j r_j\sinh[r_j(b-o)/2]>0 .
$$
The minimum is at $o/2$. The base gap is $g_0=\Delta_0+F(y)\cos(qx)$. If $\|g_d-g_0\|_\infty<\Delta_0/2$ and $\|\partial_y(g_d-g_0)\|_\infty<\gamma/2$, then for $|\cos(qx)|\ge1/2$ the transverse gap has strict sign of slope and its minimum is at the appropriate edge. Else the base gap exceeds $\Delta_0/2$. Thus $g_d>0$ in the interior. On a branch with converging low modes, uniformly $O(d)$ row loads and patch masses, the transverse derivative tail is bounded by $O(d)\sum |k_n|^{-2}$. The two-line pressure measure is consequently admissible for surface contact on this branch. Equality of global minima additionally requires that the selected line solution minimize its Rayleigh quotient. The slope margin degenerates as $o\to b$.

**Later scope.** CONTACT_AFFINE and FIVE_STEPS prove the global-minimum selection, confinement, exact interchange symmetry and second mass/regular-curvature expansion under their two strict onset inequalities. CONTACT_DISCRETENESS proves the sharp discrete budget at fixed positive clearance; it does not require a pointwise arcsine density at finite load. For different geometries the hypotheses at the start of this file remain necessary.

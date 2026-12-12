# A universal planar constant for positive point quadrature

This note evaluates the dimensionless constant in the [sharp area law](SHARP_AREA_DISCRETENESS.md) by a convergent series with two-sided finite bounds. Sections 1–6 use no lattice optimality theorem. Sections 7–10 use a cited Gaussian minorant theorem to obtain the exact special value, a weight penalty and local rigidity.

## 1. Two local problems

For a probability measure $\nu=\sum_{i=1}^j a_i\delta_{z_i}$ on the unit square torus, $a_i\ge0$, define
$$
 E(\nu)=\sum_{k\in\mathbb Z^2\setminus\{0\}}
 \frac{|\sum_i a_i e^{-2\pi i k\cdot z_i}|^2}{(2\pi |k|)^4},\qquad
 \mathcal Q_2=\inf_{j\ge1,\nu} j^2 E(\nu). \tag{P1}
$$
The infimum permits arbitrary real locations, unequal masses and repeated sites. By Fourier duality $E$ is the squared error for testing $\nu-dz$ on periodic functions with $\int|D^2v|^2\le1$. Constants do not affect it. A pattern repeated $m$ times along each axis, dividing each weight by $m^2$, has squared error $m^{-4}E$. Thus the infimum is also the large-count limit of count squared times best error (tile any fixed pattern with $m=\lfloor\sqrt{n/j}\rfloor$).

On the open unit square $B$, define
$$
 A_j=\inf_{\#\operatorname{supp}\omega\le j,\ \omega\ge0}
 \|\omega-dz\|_{-2,0;B}^2,\qquad
 \|\ell\|_{-2,0;B}=\sup_{v\in H^2_0(B),\,\|D^2v\|_2\le1}|\ell(v)|.
$$
Here the weights need not sum to one. Both value and normal derivative vanish on the test boundary. Boundary sites are invisible. On a square of side $l$ with constant area density $r$, the best squared error is $r^2 l^6 A_j$, by $v(x)=l V(x/l)$. We prove
$$
 \boxed{\lim_{j\to\infty} j^2 A_j=\mathcal Q_2.} \tag{P2}
$$
The free masses and the change of boundary conditions matter for localization.

## 2. Explicit analytic bracket

The periodic heat kernel at time $s$ is the sum of the Gaussians $(4\pi s)^{-1}\exp(-|x-m|^2/(4s))$ over integer translates (integrate its Fourier coefficients). Positivity of all terms and $\sum a_i^2\ge1/j$ give
$$
 \sum_{k\ne0}e^{-4\pi^2s|k|^2}|\widehat\nu_k|^2
 \ge (1/(4\pi sj)-1)_+ .
$$
Multiply by $s$ and integrate. There is a stronger lower bound by retaining the positive Fourier tail. Rescale time to $x=4\pi j s$, so that $16\pi^2 j^2 E$ is the integral of $x$ times the nonconstant heat sum $F(x)$, and $F(x)\ge 1/x-1$. Every Fourier exponential $e^{-xy}$ with $y>0$ satisfies
$$
 \int_r^\infty x e^{-xy}\,dx
 \ \ge\ 2e^{3/2}r^2 e^{-5ry/2}.
$$
Indeed the ratio after dividing by $r^2 e^{-5ry/2}$ is $(1+z)e^{3z/2}/z^2$ with $z=ry$, minimized at $z=1$ by differentiation. Integrate the diagonal bound to $r$ and use the exponential comparison on the tail at $5r/2$. With $B_*=2e^{3/2}$ this gives
$$
 16\pi^2 j^2 E\ge r-r^2/2+B_* r^2(2/(5r)-1).
$$
Here $e$ in the exponent is Euler's number. Choose $r=(1+2B_*/5)/(1+2B_*)$ in $(0,2/5)$.

For the upper bound approximate a determinant-one triangular reciprocal lattice by integer matrices $M_n$ obtained by rounding $n$ times its basis matrix. The uniform torus subgroup annihilated by $M_n^T$ has $|\det M_n|$ elements and Fourier support $M_n\mathbb Z^2$. The subgroup assertion follows by a fundamental parallelogram or integer diagonal reduction; the sum of a nontrivial character is zero. After normalization, dominated convergence applies since the scaled least singular values stay positive. The norm squared on the normalized triangular lattice is $2(m^2+mn+n^2)/\sqrt3$. Therefore
$$
 \boxed{\frac{(1+2B_*/5)^2}{32\pi^2(1+2B_*)}\ \le\ \mathcal Q_2\
 \le\ \frac3{64\pi^4}
 \sum_{(m,n)\ne(0,0)}\frac1{(m^2+mn+n^2)^2}.} \tag{P3}
$$
In particular $0.003517<\mathcal Q_2<0.003712$ by the rational checks below. The upper sum converges absolutely and needs no special-function identity. In real space the comparison patterns can be taken asymptotically triangular. No conclusion about a unique microscopic pattern follows.

## 3. Local quadrature and screening the boundary

We use a simple estimate. A positive $L^2$ density $r$ on the unit square can be replaced by at most $m^2$ atoms, one at the mass centroid of each nonempty regular grid square, preserving constant and linear moments there. The error in either dual norm is at most
$$
 C m^{-2}\|r\|_2 . \tag{P4}
$$
Indeed on a square of side $h$ one can subtract an affine function with sup error at most $C h\|D^2v\|_{2,\mathrm{square}}$ by scaling the unit-square Sobolev and second-order Poincaré inequalities. Cell mass is at most $h\|r\|_{2,\mathrm{square}}$. Sum by Cauchy–Schwarz. This estimate handles highly nonuniform positive weights.

Periodic tests contain the periodically extended clamped tests. Repetition in P1 thus gives $\limsup j^2 A_j\le\mathcal Q_2$. For the reverse inequality take nearly minimizing clamped layouts $\omega_j$ along a subsequence attaining the lower limit, with
$$
 u_j=j(\omega_j-dz)\rightharpoonup u\quad\text{in }(H^2_0(B))'.
$$
The sequence is bounded by the upper estimate. No bound on unobserved boundary mass is needed. Let $\chi$ be a fixed smooth cutoff compact in $B$, $0\le\chi\le1$, equal to one except in a thin boundary strip. For mean-zero periodic tests use $\|\cdot\|_{-2,\mathrm{per}}$ with the same Hessian normalization, ignoring the mean of a functional. Then
$$
 \limsup\|\chi(u_j-u)\|_{-2,\mathrm{per}}\le
 \limsup\|u_j\|_{-2,0;B}. \tag{P5}
$$
For proof take maximizing periodic tests with unit Hessian norm, pass to a weak $H^2$ limit and subtract it. The fixed limit contributes $o(1)$. The remaining tests have Hessian norm at most $1+o(1)$ by Hilbert splitting and vanish strongly in $H^1$. Derivatives of $\chi$ therefore cost $o(1)$, and the leading coefficient $\chi$ is at most one. The fixed $u$ also tests these remainders to $o(1)$. This step removes a possible macroscopic bias instead of assuming that near optimizers have none.

Fix small $\eta>0$. Approximate $\chi u$ by a smooth real periodic density $p$ to within $\eta$ in the mean-free dual norm (truncate Fourier series). Here the cutoff was chosen with $\|1-\chi\|_2\le\eta^2$ before approximating the functional. Keep $(1-\eta^2)\chi\omega_j$ and add the density
$$
 r_j=1-(1-\eta^2)\chi-(1-\eta^2)p/j .
$$
For fixed choices it is positive eventually, with $L^2$ norm at most $\eta^2+\|1-\chi\|_2+o(1)$. This sum has mass $1+O(1/j)$ because $\chi$ is a fixed clamped test. Replace $r_j$ by P4 with $m=\lfloor\sqrt{\eta j}\rfloor$ and normalize the total mass to one. The count is at most $(1+\eta)j$. On mean-free tests normalization multiplies the error by $1+O(1/j)$. By P1 and P5,
$$
 \sqrt{\mathcal Q_2}\le (1+\eta)
 \left[\limsup\|u_j\|_{-2,0;B}+\eta+
 C(\eta^2+\|1-\chi\|_2)/\eta\right]
$$
where the last error is $O(\eta)$. All cutoffs and density corrections are fixed before taking $j\to\infty$. Sending $\eta$ to zero proves P2.

## 4. Convergent lower certificates without minimization over continuous layouts

For an integer $m\ge1$ set
$$
 L_m=\min_{0\le j<3m/2}\frac{m^2 A_j}{3-2j/m}.
$$
Then
$$
 L_m\le\mathcal Q_2,\qquad \lim_{m\to\infty}L_m=\mathcal Q_2 . \tag{P6}
$$
To see the first claim repeat any fixed periodic $n$-site rule $r$ times per side and partition its torus into $k^2$ equal squares with $k$ nearest to $r\sqrt{n/m}$. Independent clamped tests on the squares are periodic after zero extension, and squared errors add in their direct sum. Thus $r^{-4}E\ge k^{-6}\sum_B A_{j_B}$. Assign sites on boundaries once. The affine lower bound $A_j\ge (L_m/m^2)(3-2j/m)$ holds also when the right side is nonpositive. Multiply by $(nr^2)^2$ and use $nr^2/k^2\to m$ to obtain $n^2E\ge L_m$. For the second claim each fixed $A_j>0$ by placing a smooth bump in one of $j+1$ disjoint open disks avoiding all sites. For growing $j$ use P2 and $x^2(3-2x)\le1$ for $0\le x\le3/2$. The choice $j=m$ gives the other direction.

Here is an explicit finite lower approximation to each $A_j$. Put $p(x,y)=x^2(1-x)^2y^2(1-y)^2$ and use nested test spans of $p$ times all monomials of degree at most $r$. For basis $\phi_a=p q_a$ form
$$
 G_{ab}=\int_B D^2\phi_a:D^2\phi_b,\qquad
 h_a=\sum_{i=1}^j v_i q_a(z_i)-\int_B\phi_a,\qquad
 P_r=h^T G^{-1}h .
$$
All entries are rational polynomials or rational numbers. The variables are effective masses $v_i=p(z_i)\omega_i$ and positions in the closed square. Allow $0\le v_i\le C_0$, where $C_0=2+\int p+\int|D^2p|^2$ suffices: the zero rule has error norm at most one by Poincaré, and testing $p$ bounds their sum. Zero masses pad smaller rules. The minimum of $P_r$ on this compact box increases to $A_j$. Indeed take a convergent subsequence of minimizers; every fixed polynomial test remains bounded in the limit. Effective masses at $x=0$ must vanish by testing $p(1-x)^s$ as $s\to\infty$: its Hessian norm and its integral tend to zero by direct polynomial integration, whereas a positive boundary mass would persist. The three other edges use the corresponding powers. Interior masses can now be divided by $p(z_i)>0$. The spans are dense in $H^2_0$ by first approximating with smooth compactly supported functions, dividing by $p$ and approximating in $C^2$ by polynomials. This proves the limit, including when atoms escape to a boundary.

Finite lower numbers need only rational arithmetic. Map the compact box to a unit cube, expand $P_r=\sum_\alpha c_\alpha X^\alpha$ and take the minimum on a grid of step $1/k$ minus $\sum |c_\alpha||\alpha|_1/k$, clipped below by zero. This bounds the true minimum by the derivative estimate and converges as $k\to\infty$. Running maxima give monotone bounds. Substitute these lower numbers into P6.

## 5. A scalar series with a certified remainder

Enumerate rational periodic sites and rational probability weights. Truncating P1 to $|k|_\infty\le R$ costs at most $4j^2/[(2\pi)^4 R^2]$ in $j^2 E$ by the $8s$ points of shell $s$ and integral comparison. Add this tail to each finite value and round upwards using converging rational enclosures of the trigonometric values and $\pi$ (Taylor series suffice). Continuity by absolute convergence and rational density give upper bounds decreasing to $\mathcal Q_2$ under exhaustive enumeration. A starting upper bound of one follows from the one-point rule and the same shell estimate.

At stage $r$ run all lower and upper calculations with positive integer indices, grid denominators and enumeration indices at most $r$, increasing enclosure precision with $r$. Retain the greatest lower bound $l_r$ (start at zero) and the least upper bound $u_r$. P6 and the upper construction give $l_r\uparrow\mathcal Q_2$, $u_r\downarrow\mathcal Q_2$. Define $r_s$ as the first stage with $u_r-l_r\le2^{-s}$. Then
$$
 \boxed{\mathcal Q_2=l_{r_1}+\sum_{s\ge1}(l_{r_{s+1}}-l_{r_s}),
 \qquad 0\le\mathcal Q_2-l_{r_s}\le2^{-s}.} \tag{P7}
$$
Each stage search terminates by the proved squeeze. The series is an exact analytical specification with finite operations per accepted term. It may be extremely expensive. The error bound counts accepted terms, not arithmetic operations. Neither P3 nor P7 proves a closed evaluation in familiar special constants.

## 6. Reproducible rational enclosure

The following checks P3. The lower expression increases with $B_*$ for $B_*>3/2$, so a positive partial exponential series suffices. For the upper sum, shell $s$ has $8s$ sites and $m^2+mn+n^2\ge s^2/2$, hence the omitted sum is at most $16/R^2$. The decimal print is only a display; the assertions compare rational numbers.

~~~python
from fractions import Fraction as F
from math import factorial
# Machin identity, bounding each arctangent by consecutive partial sums
def atan_bounds(k):
    a=sum(F((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(16))
    return a,a+F(1,33*k**33)
a,b=atan_bounds(5)
c,d=atan_bounds(239)
pl,pu=16*a-4*d,16*b-4*c
B=2*sum(F(3,2)**j/factorial(j) for j in range(16))
assert B>2 and (1+2*B/5)**2/(32*pu**2*(1+2*B))>F(3517,10**6)
R=256
scale=10**21
def ceil_term(x,y):
    v=(x*x+x*y+y*y)**2
    return (scale+v-1)//v
partial=sum(ceil_term(x,y) for x in range(-R,R+1)
            for y in range(-R,R+1) if x or y)
upper=F(3,64)*(F(partial,scale)+F(16,R*R))/pl**4
print(float(upper))
assert upper < F(3712,10**6)
# 1-x^2(3-2x)=(1-x)^2(1+2x)
assert [1, -2+2, 1-4, 2]==[1,0,-3,2]
assert F(3712,3517)<F(1056,1000)
print("Rational enclosures passed.")
~~~

## 7. Exact weighted planar minimum

The following evaluation uses one external mathematical result. Sections 1–6 remain an independent route to bounds if that input is set aside.

**Input G.** Use [OpenAI, *An atomic certificate for triangular-lattice universal optimality*, 26 September 2026, Theorem 1.2](https://github.com/openai/math/tree/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026) (see also [formal statement inventory](https://github.com/openai/math/blob/main/lean/docs/090.md)). In the Fourier convention $e^{-2\pi i x\cdot\xi}$, for every Gaussian $K(x)=c e^{-\pi\alpha |x|^2}$ with $c,\alpha>0$ and triangular lattice $A$ of covolume one there exists a real Schwartz function $h$ satisfying
$$
 h\le K,\quad \widehat h\ge0,\quad
 h=K\text{ on }A\setminus\{0\},\qquad
 \widehat h=0\text{ on }A^*\setminus\{0\}.
$$
The same assertions hold for $\sqrt v A$ and its dual for any $v>0$, by applying G to $K(\sqrt v\,\cdot)$ and dilating back. We use the minorant theorem. A minimum over unweighted point sets alone would leave a gap for unequal spring weights.

**Weighted theorem.** Let $\Lambda$ be any planar period lattice of area $V$, with sites $x_i$ and nonnegative weights $w_i$ of sum $V$. Retain self terms. Define
$$
 v=\frac{\sum w_i^2}{V},\qquad
 H_s=\frac1V\sum_{i,k}w_iw_k\sum_{\lambda\in\Lambda}
 K_s(x_i-x_k+\lambda),\qquad K_s(x)=\frac{e^{-|x|^2/(4s)}}{4\pi s}.
$$
Then, for every $s>0$,
$$
 H_s\ge v\sum_{a\in\sqrt v A}K_s(a)
 =\sum_{\xi\in A^*} e^{-4\pi^2s|\xi|^2/v}. \tag{P8}
$$
Indeed replacing $K_s$ by its scaled minorant retains at least $v(K_s(0)-h(0))$ as diagonal surplus. All other differences are nonnegative, including for repeated sites. Poisson summation gives the minorant contribution
$$
 \sum_{\xi\in\Lambda^*}\widehat h(\xi)
 \left|V^{-1}\sum_i w_i e^{-2\pi i x_i\cdot\xi}\right|^2\ge\widehat h(0).
$$
Poisson summation on $\sqrt v A$ gives $\widehat h(0)=v\sum_{a\in\sqrt v A}h(a)$. Add the surplus and use contact away from zero. This proves P8. Choosing the comparison area to equal the second weight moment is essential.

Subtract one on both sides. Poisson summation for $K_s$ makes both remainders nonnegative. Multiply by $s$ and integrate over $(0,\infty)$ by Tonelli. Since $\int_0^\infty s e^{-us}ds=u^{-2}$, the result is
$$
 \sum_{0\ne\xi\in\Lambda^*}
 \frac{|V^{-1}\sum_i w_i e^{-2\pi i x_i\cdot\xi}|^2}{(2\pi|\xi|)^4}
 \ge v^2 Q_\triangle,\qquad
 Q_\triangle=\sum_{0\ne\xi\in A^*}(2\pi|\xi|)^{-4}.
$$
In P1 take $V=1$, $w_i=a_i$. The upper construction in §2 approaches $Q_\triangle$. Consequently
$$
 \boxed{\mathcal Q_2=Q_\triangle,\qquad
 j^2 E(\nu)\ge\mathcal Q_2
 \left(1+\frac1j\sum_i(ja_i-1)^2\right)^2.} \tag{P9}
$$
Equivalently $E\ge\mathcal Q_2/N_{\rm eff}^2$ with $N_{\rm eff}=1/\sum a_i^2$. This is a finite periodic bound. It must not be applied to a whole nonuniform plate by substituting all physical spring stiffnesses for probability weights. The triangular period cell with one site attains the normalized constant. In a **square** cell equality is impossible for finite $j$: it would force equal weights and equality of the continuous heat sums for every $s$. The first nonzero squared reciprocal frequency on the right is $2j/\sqrt3$, whereas the left has only integer squared frequencies. Compare exponential decay at infinity. Compactness and continuity then give a strict gap at each fixed $j$.

## 8. Special value and rational enclosure

The unit-area triangular dual is congruent to the original lattice. Thus P3's upper sum is exact. For the real character $\chi$ modulo three taking values $0,1,-1$ on residues $0,1,2$,
$$
 \boxed{\mathcal Q_2=\frac{3}{64\pi^2}L(2,\chi)
 =\frac{\psi_1(1/3)-\psi_1(2/3)}{192\pi^2}
 =0.0037107414964353046\ldots .} \tag{P10}
$$
Here $\psi_1(z)=\sum_{n\ge0}(n+z)^{-2}$ is trigamma, unrelated to the exposure. To verify the factor, write $m^2+mn+n^2=|m-n\omega|^2$, $\omega=e^{2\pi i/3}$. The Eisenstein ring is Euclidean by rounding the two coordinates of a quotient (squared error at most $3/4$). Its six units supply a factor six. Modulo a rational prime the quotient ring is obtained by reducing $X^2+X+1$. At 3 there is a double root and $3$ is associate to $(1-\omega)^2$. At $p\equiv1\bmod3$ there are two distinct roots by cyclicity of the multiplicative group, giving two prime ideals of index $p$, both principal. At $p\equiv2\bmod3$ the quotient is a field of size $p^2$. Thus the norm series divided by six has Euler factors $(1-3^{-s})^{-1},(1-p^{-s})^{-2},(1-p^{-2s})^{-1}$ respectively. This is $\zeta(s)L(s,\chi)$ for $s>1$. Insert $\zeta(2)=\pi^2/6$ and split the residue sums to obtain P10.

For a short rational check expand $(3n+1)^{-2}-(3n+2)^{-2}$ about $3(n+1/2)$, or use the following faster positive series. Integrating $(-\log x)/(1+x+x^2)$ from zero to one gives $L(2,\chi)$ by the geometric series for $(1-x)/(1-x^3)$. Expand instead in $(2-x-x^2)/3\in[0,2/3]$. The integrated remainder after $m$ terms is at most $(2/3)^m$ since $\int_0^1-\log x\,dx=1$.

~~~python
from fractions import Fraction as F
def atan_bounds(k):
    a=sum(F((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(16))
    return a,a+F(1,33*k**33)
a,b=atan_bounds(5)
c,d=atan_bounds(239)
pl,pu=16*a-4*d,16*b-4*c
poly=[1]
lo=F(0)
m=120
for n in range(m):
    lo+=sum(F(u,(i+1)**2) for i,u in enumerate(poly))/3**(n+1)
    nxt=[0]*(len(poly)+2)
    for i,u in enumerate(poly):
        nxt[i]+=2*u
        nxt[i+1]-=u
        nxt[i+2]-=u
    poly=nxt
hi=lo+F(2,3)**m
lower,upper=3*lo/(64*pu**2),3*hi/(64*pl**2)
assert F(37107414964353046,10**19)<lower<upper<F(37107414964353047,10**19)
print("P10 enclosure passed.")
~~~

## 9. Rigidity of asymptotically optimal periodic rules

Here and below a typical site means a uniform random **index**, without weighting by stiffness. Suppose $j^2E\to\mathcal Q_2$ on the square torus. Dilate lengths by $\sqrt j$, put $w_i=ja_i$, and periodically extend the points. Then
$$
 \boxed{\frac1j\sum_i(w_i-1)^2\to0,\qquad
 \text{a typical rooted neighborhood converges locally to }A
 \text{ up to rotation}.} \tag{P11}
$$
The second assertion means that for any fixed radius avoiding lattice shells and any positive tolerance, all but $o(j)$ roots have a bijection inside that disk with a rotated lattice patch centered at the root, within that tolerance. Multiplicities count. The rotation may depend on the root.

**Shell measures.** The first assertion is P9. Form the positive measure $\Gamma_j$ putting mass $w_iw_k/j$ at each squared distance $|x_i-x_k+\lambda|^2$ in the dilated cell, including the diagonal and summing all periods. Its heat transform $(4\pi s)^{-1}\int e^{-t/(4s)}d\Gamma_j(t)$ is $H_s$. By P8 and $v\ge1$ this dominates the triangular heat sum at unit area. The difference has integral against $s\,ds$ equal to $j^2 E-\mathcal Q_2\to0$. On each compact subinterval of positive times these heat sums are uniformly bounded and equicontinuous: the reciprocal series is decreasing, its excess over one has bounded integral against $s\,ds$, and differentiation is bounded by a constant times the series at half the time. Hence convergence is locally uniform. It follows that $\Gamma_j$ converges vaguely to $\sum_{a\in A}\delta_{|a|^2}$. Indeed, weight by $e^{-t}$ and push forward by $e^{-t}$ to $[0,1]$. All polynomial moments including the mass converge by the heat limits, and polynomials are dense. This proves convergence on bounded continuity intervals, including intervals starting at zero.

**Removing exceptional sites.** Write $d=\sqrt{2/\sqrt3}$. The total ordered off-diagonal weight at distances below $d-\epsilon$ is $o(j)$ for every fixed $0<\epsilon<d$, since the diagonal alone contributes $j(1+o(1))$. Choose $\epsilon_j\downarrow0$ slowly so this still holds and the annulus $d\pm\epsilon_j$ has ordered weight $(6+o(1))j$ by shell convergence. Also require that weight between $d-\epsilon_j$ and $d+\epsilon_j$ uses a consistent endpoint convention, choosing radii avoiding the finite pair distances at each step. Discard sites with $|w_i-1|>\delta_j$ for suitably slow $\delta_j\downarrow0$ and both endpoints of remaining pairs closer than $d-\epsilon_j$. This discards $o(j)$ indices with sum of squared weights $o(j)$ by P9.

For clarity, the discarded indices cannot carry a positive fraction of the annulus weight. Partition the torus into squares of diameter below $d/2$ with side bounded away from zero. The sum of squared discarded masses per square is $o(j)$ by the diagonal and close-pair estimates. The corresponding sum for all masses is $O(j)$. Every square has boundedly many neighbors at any fixed range. Cauchy–Schwarz bounds the discarded pair contribution there by $o(j)$. Thus the separated remaining set has average annulus degree tending to six. The cosine rule gives consecutive angular separations at least $\pi/3-o(1)$, hence degree at most six eventually. All but $o(j)$ sites have six neighbors with angular gaps $\pi/3+o(1)$.

**From one ring to a patch.** Within any fixed distance of a remaining site there are boundedly many remaining sites by separation. Thus only $o(j)$ remaining roots see a discarded site or a deficient remaining site in a fixed enlarged disk. In any subsequential local limit around good roots, every interior point of that disk has a regular six-star. Rotate the central star to fix its direction. Each shared edge fixes the next star, so induction generates every lattice point reachable in the disk by lattice steps. For radius $R$ enlarge to $4(R+d)$: a lattice point within $R+d$ has a path along two basis directions of length at most $4(R+d)/\sqrt3$ by inversion of the triangular basis. No extra point within $R$ is possible since the lattice covering radius $d/\sqrt3$ is strictly smaller than $d$. Compactness of bounded separated patches now proves P11 by contradiction. This argument allows grain boundaries of vanishing count fraction.

## 10. Transfer to clamped tests with free mass

Let $\omega_j$ be any positive rule listed with $j$ indices in the closed unit square and $j^2\|\omega_j-dz\|_{-2,0;B}^2\to\mathcal Q_2$. Then the patch assertion of P11 holds on the actual square at scale $\sqrt j$, and
$$
 j\,\omega_{j,i}\to1\quad\text{in probability over indices}. \tag{P12}
$$
Here weights refer to listed indices, even if coincident. There is no global second-moment claim for invisible boundary weights.

Apply §3 along any subsequence, extracting the weak bias there. Choose cutoffs equal to one on increasing inner squares exhausting $B$ and let $\eta\downarrow0$ by a slow diagonal choice. P5 and the following construction yield normalized periodic lists of length $m=j+o(j)$ with $m^2 E\to\mathcal Q_2$. Keep zero entries in the list. Each original weight on a fixed inner square has been multiplied by a common factor tending to one. For fixed cutoff the mass normalization tends to one, so the diagonal can enforce this as well. The periodic probabilities converge weakly to uniform area by P1. P9 and Cauchy–Schwarz imply the same for their unweighted counts divided by $m$. Only $o(j)$ entries were added. Consequently the original counts are asymptotically uniform, and on each fixed inner square P11 transfers the weight conclusion. Exhaustion gives P12.

Deleting the added entries affects only $o(j)$ good roots at fixed range by the separated-set argument of §9. Original sites are retained at their exact positions, even those assigned zero weight. Ignore a thin boundary strip and then let its width decrease to zero. This removes periodic images, and $\sqrt{m/j}\to1$ preserves the patch assertion at continuity radii. Every subsequence has this further subsequence, as required.


## 11. Pinned external input statement audit

The Gaussian-minorant input G used in P8 was matched to the actual source theorem at [OpenAI Math commit 0a7d702](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). The solution entry point [Main.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/Analysis/Triangular/Main.lean), theorem sharp_gaussian_minorants_atomic in namespace OAI.AtomicTriangular, asserts for every positive Gaussian parameter the existence of a radial Schwartz minorant, real nonnegative Fourier transform, equality at nonzero triangular lattice sites, and Fourier zeros at nonzero dual sites. This is exactly the form needed in P8, after positive multiplication and the dilation of the covolume-one lattice. The proof body refers to the constructed Gaussian pair and proves those properties. [GaussianMinorants.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/Analysis/Triangular/GaussianMinorants.lean) gives the related theorem with the construction.

The separate ComparatorChallenges files contain statement placeholders (sorry), not the solution proofs. The [AtomicGaussian comparator metadata](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/AtomicGaussian.json) identifies the actual solution module and its permitted axioms. This metadata and the inspected proof entry point do not amount to a fresh successful Lean build or an independent audit of the imported proof chain. The external finite checker documentation also distinguishes finite arithmetic verification from the analytic propagation/energy-transfer proof. No external checker or Lean compilation was executed here.

Accordingly the source statement and applicability of G are confirmed, while independent external-proof verification is outstanding. P8's positive-weight diagonal-surplus/Poisson argument and the rest of its conditional consequences are retained, and P3/P7 remain independent scalar enclosures if G is not invoked. In particular D10's triangular upper recovery does not need G; the matching sharp lower equality uses it.

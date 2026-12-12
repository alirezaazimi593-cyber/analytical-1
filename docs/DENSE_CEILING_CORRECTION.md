# The dense end of the finite-ratio law: a sharp zeta correction

Use the fixed-positive-clearance assumptions, dimensionless variables and both pattern classes of [M1–M4](FINITE_RATIO_CAPACITY.md). Let
$$
 H=\frac{\zeta(3)}{16\pi^3},\quad c=(3/4)^{1/3},\quad
 a=6^{1/3},\quad A=a/4,\quad B_*=\frac{600\cdot64}{A^3}=409600 .
$$
The large explicit constant is a conservative cutoff estimate. It is not fitted. For either $C=C_P$ or $C_R$, put $s=w^{-1}$ and
$$
 t_-(s)=\frac{s-H(B_*-1)+\sqrt{(s-H(B_*-1))^2+4sHB_*}}2 .
$$
For all $w>0$,
$$
 \boxed{c\, t_-(s)^{1/3}\le C(w)\le c\,(s+H)^{1/3}.} \tag{Z1}
$$
There is also the independent positive lower bound M2. At the dense end $w\downarrow0$,
$$
 \boxed{\frac{C(w)^3}{c^3}=w^{-1}+H+O(w),\qquad
 C(w)=c\,w^{-1/3}\left(1+\frac{H}{3}w+O(w^2)\right).} \tag{Z2}
$$
The term $H$ agrees with the full interior compliance constant in [manuscript (7)](../manuscripts/optimal-connector-placement.md). The proof is by a bounded interpolating field for arbitrary site projections. No minimum separation, equal weights or optimality of one periodic pattern is assumed.

## 1. A uniformly bounded interpolation at all projected points

Take a period $T$ with $1\le n\le T$ distinct projected sites $X_j$ and $z_j=\exp(2\pi i X_j/T)$. For $u>0$ set $r=\exp(-u/(2T))$ and
$$
 B_u(z)=\prod_{j=1}^n\frac{z-r z_j}{1-r\bar z_j z},
 \quad F_u(z)=1-\frac{B_u(rz)}{B_u(0)},\quad
 F(z)=\frac{1}{2\zeta(3)}\int_0^\infty
 \frac{u^2 F_u(z)}{e^u-1}\,du .
$$
The real part $q(X)=\Re F(\exp(2\pi i X/T))$ has mean zero and equals one at every projected site. Indeed $F_u(0)=0$, $F_u(z_j)=1$ and the weight integrates to one. Since $|B_u|\le1$ on the unit disk and $|B_u(0)|^{-1}=e^{un/(2T)}\le e^{u/2}$,
$$
 \|q\|_\infty\le 8,\qquad \|q'\|_\infty\le \pi^3/\zeta(3).
$$
For the first estimate integrate $1+e^{u/2}$ against the probability weight, using $\sum_{j\ge0}(j+1/2)^{-3}=7\zeta(3)$. For the second use Cauchy's estimate on $F_u-1$ in disks of radius $r^{-1}-1\ge u/(2T)$ about the unit circle, and $\int_0^\infty u e^{u/2}/(e^u-1)\,du=\pi^2/2$. The bounds justify evaluation and differentiation of the integral on the circle.

If $F_u(z)=\sum_{k\ge1} f_k(u)z^k$ and $F(z)=\sum_{k\ge1} f_k z^k$, inner-function Parseval gives
$$
 \sum_{k\ge1} e^{ku/T}|f_k(u)|^2=e^{un/T}-1\le e^u-1.
$$
This follows by evaluating $F_u$ on the circle of radius $1/r$ and subtracting the constant term of $B_u/B_u(0)$. By weighted Cauchy–Schwarz and $\int_0^\infty u^2 e^{-ku/T}du=2T^3/k^3$,
$$
 \sum_{k\ge1}k^3|f_k|^2
 \le\frac{2T^3}{(2\zeta(3))^2}
 \int_0^\infty\frac{u^2}{(e^u-1)^2}
       \sum_{k\ge1} e^{ku/T}|f_k(u)|^2\,du
 \le \frac{T^3}{\zeta(3)} .
$$
Consequently the continuum Hessian energy per length of the two-sided extension $E q$ with Fourier multipliers $(1+|\xi Y|)e^{-|\xi Y|}$, $\xi=2\pi k/T$, satisfies
$$
 T^{-1}\int |D^2 E q|^2
 =2(2\pi/T)^3\sum_{k\ge1} k^3|f_k|^2\le 1/H. \tag{Z3}
$$
The factor two uses the real part and both frequency signs with the $4|\xi|^3$ energy of M2. In particular the projection count enters through a norm bound on a **primal** interpolant. This is complementary to the dual moment inequality in manuscript (11).

## 2. Height cutoff and explicit energy reserve

The extension kernel is the periodization of $2y^3/[\pi(x^2+y^2)^2]$ at $y=|Y|>0$, a positive unit-mass kernel obtained by applying $1-y\partial_y$ to the Poisson kernel. Its normal derivative has integral zero and is bounded in absolute value by $3/y$ times the kernel. Since its first absolute moment is $2y/\pi$, one obtains
$$
 \|E q\|_\infty\le8,\qquad
 \|\partial_Y E q\|_\infty\le 6\pi^2/\zeta(3)=:M .
$$
For any $R>0$ multiply by an even cutoff $\chi(Y/R)$ equal to one for $|Y|\le AR$, zero past $2AR$, using $1-3x^2+2x^3$ on the normalized transition $x=(|Y|/R-A)/A$. The field $q_R=\chi E q$ is in $H^2$, has zero longitudinal mean at every height and
$$
 \|q_R\|_\infty\le8,\qquad
 \|\partial_Y q_R\|_\infty\le M+16/(AR),\qquad
 T^{-1}\int |D^2 q_R|^2\le H^{-1}+B_*/R^3. \tag{Z4}
$$
For the last inequality set $z=|\xi|R$, $s_0=|Y|/R$, $f=(1+zs_0)e^{-zs_0}$. On $A\le s_0\le2A$,
$$
 |f|\le1,\quad |f'|\le1/A,\quad z|f|\le2/A,\quad
 |f''|\le4/A^2,\quad z|f'|\le2/A^2,\quad z^2|f|\le4/A^2 .
$$
These follow by maximizing powers times the exponential. Since $|\chi'|\le2/A$, $|\chi''|\le6/A^2$, the three quantities $|(\chi f)''|$, $z|(\chi f)'|$, $z^2|\chi f|$ are bounded by $(14,6,4)/A^2$. Both transition intervals contribute at most $2(14^2+2\cdot6^2+4^2)/A^3<600/A^3$ per unit squared Fourier amplitude in scaled coordinates. Multiply by $R^{-3}$ and use Parseval with $\|q\|_\infty^2\le64$. The unchanged part is covered by Z3.

## 3. A trial shielding even off-cut sites

Write $H_R=(H^{-1}+B_*/R^3)^{-1}$. Choose $R$ by $R^3=s+H_R$. The unique positive solution is $R^3=t_-(s)$ for $s>0$. In particular $0<H_R<H$. Let $U$ denote the **correction**, at unit rigid curvature,
$$
 U(Y)=
 \begin{cases}
 R^2/a-c R Y,&Y<0,\\
 R^2(a-Y/R)_+^3/(6a),&Y\ge0 .
 \end{cases}
$$
This joins in value and derivative at zero. Put $V_0=R^2/a$, $b=V_0 H_R/R^3$ and use the M4 trial $v=U-b q_R$. The following two inequalities are essential:
$$
 Q+v\ge0\ \text{everywhere},\qquad
 0\le v(X_j,Y)\le V_0-b\quad(Y\ge0). \tag{Z5}
$$
First, $b/V_0=1/(B_*+R^3/H)\le1/B_*$. On the whole support of $q_R$, $U\ge V_0/8$, giving positivity. At each projection $v(X_j,0)=V_0-b$. For $0<Y<aR/2$, $-U'\ge aR/8$ whereas
$$
 \frac{b}{R}\|\partial_Y q_R\|_\infty
 \le\frac{M R+16/A}{a(B_*+R^3/H)}<a/8.
$$
For instance use $M<60$, $A>1/4$, $a>1$, $B_*=409600$ and $H<1/100$. For $R\le100$ bound the denominator below by $B_*$, and for $R>100$ use $100R^3$. Beyond $aR/2$ the unperturbed profile is nonincreasing and the cutoff vanishes. This proves Z5 without moving any actual transverse site.

In M4 the cross term with $U$ and the mean slope of $q_R$ vanish by zero longitudinal mean. By Z4–Z5 the extra curvature and the full spring cost per length are at most
$$
 b^2/H_R+w(V_0-b)^2=V_0^2/R^3 .
$$
This is exactly the line penalty for the scaled FZ9 profile $U$. The release is therefore at least $cR$ for **every** pattern. Together with the unit-grid upper bound in M2 this proves Z1. As $s\to\infty$, $0\le s+H-t_-(s)\le B_*H^2/s$ by the defining equation. This proves Z2 with a one-sided explicit bound on the cubed error.

## 4. Inverse design and order of limits

Put $t=(\lambda/c)^3$ and suppose $t>H$. M3 and Z1 bracket the required scaled budget by
$$
 \boxed{\frac1{t-(H^{-1}+B_*/t)^{-1}}
 \ \le\ C^{-1}(\lambda)\ \le\ \frac1{t-H}.} \tag{Z6}
$$
For $\lambda\to\infty$ after the finite-ratio limit this yields
$$
 C^{-1}(\lambda)=t^{-1}+H t^{-2}+O(t^{-3}).
$$
Thus the relative excess is $H/t+O(t^{-2})$ over the continuum scaled value $1/t$. In physical units the corresponding exact **iterated** statement is
$$
 \boxed{\lim_{\lambda\to\infty}
 \lim_{\substack{N\to\infty\\\Delta=2LS\lambda/N}}
 \frac{D N^3\,(K_N^\star-K_\infty^\star)}
 {4L^2(K_\infty^\star)^2}=H .} \tag{Z7}
$$
Indeed $d^3 K_\infty^\star/(2LD)\to1/t$ by FZ2 and $d=2L/N$, so the inner limit is $t^2(C^{-1}(\lambda)-1/t)$. The same conclusion holds with both budgets restricted to the extreme pair. The positivity proof in Z5 is why the zeta term survives arbitrary transverse placement and unilateral contact in this regime. The order of limits is essential. Z7 does not assert an error estimate for a single arbitrary moving target or a fixed intermediate stress.

## 5. Exponential refinement and all algebraic orders

The elementary bracket Z1 already identifies the leading correction. A frequency-dependent estimate replaces the algebraic error by an exponentially small one. In this section put
$$
 B=\frac{\pi}{16}s^{1/3},\qquad
 Z_B=\int_0^B\frac{u^2}{e^u-1}\,du,\qquad
 H_B=\frac{Z_B}{32\pi^3}.
$$
For $B\ge4$ we claim the sharper bracket
$$
 \boxed{s+H_B\le (C(w)/c)^3 < s+H.} \tag{Z8}
$$
No dependence on the unknown pattern enters the bound. In particular
$$
 0<H-H_B=
 \frac{1}{32\pi^3}\sum_{j\ge1}e^{-jB}
 \left(\frac{B^2}{j}+\frac{2B}{j^2}+\frac{2}{j^3}\right)
 \le \frac{(B^2+2B+2)e^{-B}}{32\pi^3(1-e^{-B})}.
$$
Thus $H_B$ has an absolutely convergent expression and $Z_B\ge\zeta(3)$ for $B\ge4$.

**Truncated interpolant.** Integrate $F_u$ in §1 only up to $B$, normalizing by $Z_B$ instead of $2\zeta(3)$. The new interpolant still equals one at every projection with zero mean, and the amplitude and derivative bounds of §1 increase by at most a factor two. Use its coefficients $f_k$ and set
$$
 L_k=\int_0^B u^2 e^{-ku/T}\,du
 =\frac{2T^3}{k^3}P(kB/T),\qquad
 P(x)=1-e^{-x}(1+x+x^2/2).
$$
Weighted Cauchy–Schwarz as before gives $\sum_{k\ge1}|f_k|^2/L_k\le1/Z_B$. The point of the truncation is that low frequencies receive a larger reciprocal weight, which pays for the height cutoff.

**Mode estimate.** Set $R=(s+H_B)^{1/3}$, $z=2\pi k R/T$, $p=B/(2\pi R)\le1/32$. In the scaled transverse coordinate $s_0=|Y|/R$ the energy of the cutoff extension of one Fourier mode is at most
$$
 4z^3+\frac{6016}{A^3} e^{-Az}
 \ \le\ \frac{4z^3}{P(pz)} .
$$
To verify the first inequality retain the full uncut energy and bound the added transition integrals. On $A\le s_0\le2A$, after factoring out $e^{-zs_0/2}$ the bounds on $|f|,|f'|,z|f|,|f''|,z|f'|,z^2|f|$ for $f=(1+zs_0)e^{-zs_0}$ are $2,3/A,4/A,16/A^2,16/A^2,16/A^2$. These follow by maximizing $t^j e^{-t/2}$ for $j=0,1,2,3$ (or directly the corresponding sums). The cutoff product bounds for $|(\chi f)''|,z|(\chi f)'|,z^2|\chi f|$ are then $(40,24,16)e^{-Az/2}/A^2$. The two transition intervals give $2(40^2+2\cdot24^2+16^2)=6016$. For the second inequality use $P(x)\le x^3/6$, $1-P(x)\ge e^{-x}$, so $4z^3(1/P(pz)-1)\ge24p^{-3}e^{-pz}$. Here $A>1/4$ and $24\cdot32^3>6016\cdot4^3$.

Restoring $R^{-3}$ and taking real parts, the full energy per length of this truncated $q_R$ is bounded by
$$
 2(2\pi/T)^3\sum_{k\ge1}\frac{k^3|f_k|^2}{P(kB/T)}
 =32\pi^3\sum_{k\ge1}\frac{|f_k|^2}{L_k}
 \le 1/H_B .
$$
Use §3 with $H_B$ in place of $H_R$. The doubled sup and derivative bounds preserve Z5: $R\ge64/\pi>20$, $b/V_0=H_B/R^3<1/(100R^3)$ and $(b/R)(2M+32/(AR))<a/8$. This proves the lower estimate of Z8.

**Strict upper comparison.** At any finite $w>0$ the one-site unit grid has an attained M4 maximum. Equality in its upper comparison in M2 would force the mean on the central side to be the nonzero FZ9 profile at the effective stiffness, extended by zero. Indeed the FZ9 residual and the discarded mean tail energy must vanish and both traces at the far end are zero. Nonnegativity forces every oscillating component to vanish beyond that end. But equality in the nonzero-mode comparison requires the decaying two-sided biharmonic extensions, which cannot vanish on an open tail unless all cut amplitudes vanish. The quadratic spring minimization requires a nonzero sampled correction since the mean cut value is positive. This contradiction proves strictness for the grid, hence also for either infimum. The same argument works in the rigid limit. In particular $s+H$ is not an exact all-density formula.

**Inversion.** In the notation of Z6 set $B_0=\pi(t-H)^{1/3}/16$. For $B_0\ge4$, Z8 gives
$$
 \frac1{t-H_{B_0}}\le C^{-1}(\lambda)<\frac1{t-H}.
$$
Indeed at the root $s>t-H$, so $H_B\ge H_{B_0}$. Hence for **each fixed** integer $m\ge0$,
$$
 \boxed{C^{-1}(\lambda)=\sum_{j=0}^m H^j t^{-j-1}
       +O(t^{-m-2})\quad(\lambda\to\infty).} \tag{Z9}
$$
More precisely the difference from $1/(t-H)$ is bounded above in absolute value by $(H-H_{B_0})/[(t-H)(t-H_{B_0})]$. The equal cut grid lies between the same bounds, so its loss against optimal free placement at this scale is beyond every algebraic order. This concerns the limiting cell function after M1; it does not provide an all-orders expansion in $N$ for the original plates.

# Target reachability, optimal cost and the rigid limit for many components

This extends [Theory §§1–4, 9](THEORY.md). The same observation family is used in the direct problem, the inverse problem and the limit. A change of footprint, permitted set or prestress can change the ceiling. [A plate application](GRAPH_PLATE_DESIGN.md) gives a finite graph formula and a sharp count limit.

Sections 9–10 treat design-dependent prestress, folded walls, normal contact and elastic slip. The prescribed-stress results below apply only where their original assumptions hold.

## 1. Model and strict reachability

Let $V$ be a real separable Hilbert space of full component fields modulo common gauges. Let $B\ge0$ be bounded, coercive off its finite dimensional kernel, and let $G\ge0$ be compact symmetric in this metric. Use a weakly closed cone $H$ (possibly $V$), a nonempty compact metric dictionary $P$, and operator-norm continuous maps $C_p:V\to\mathbb R^k$. Varying block sizes can be zero padded. A unit of cost purchases $|C_pu|^2$, including any fixed channel matrix square root and inverse square root of the price. For nonnegative finite measures write
$$
 S_\mu[u]=\int_P |C_pu|^2\,d\mu,\quad Q_s=B-sG,\quad
 X=\bigcap_p\ker C_p,\quad
 d=\inf_{u\in H\cap X,\,G[u]=1}B[u].
$$
Empty infima are infinite. Assume $H\cap X\cap\ker B=\{0\}$ after gauges. Retain relative affine fields. In a bilateral problem a common nullspace of $B,G,C$ can instead be factored for testing forms and restored as zero-work coordinates. No factor $1/2$ is used. With displacements in mm, normal stiffness cost in N/mm gives work in N mm, and $sG$ has the same units. For heterogeneous prices use one common cost unit. The spectral statements require prescribed prestress. These hypotheses cover bounded point openings on two-dimensional $H^2$ plates and norm-continuous finite footprint averages. They exclude unregularized point slopes and point $H^1$ slips. Unilateral constraints here are homogeneous and independent of design.

Define $K(s)$ by minimizing mass subject to $Q_s+S_\mu\ge0$ on $H$, and $K_N$ by allowing at most $N$ atoms. For nonnegative targets,
$$
 \boxed{s<d\ \Rightarrow\ \text{some finite layout is strictly coercive on }H,\qquad
 s>d\ \Rightarrow\ K(s)=\infty.} \tag{G1}
$$
At finite $d$ the constrained infimum is attained if finite: $B$ controls the norm on $H\cap X$ by the kernel assumption and the gap off $\ker B$, and $G$ is weakly continuous on bounded sets. For strict reachability take a dense list of ports and put strength $n$ on each of the first $n$. If the infimum on the unit cone never becomes positive, choose unit tests with energy $\le1/n$. A weak limit belongs to $H\cap X$ and satisfies $Q_s\le0$ by lower semicontinuity. It must be zero. Then $G[u_n]\to0$ and $B[u_n]\to0$, impossible by the finite kernel and its complementary gap. The second implication is a direct test. Thus $d$ is the supremal attainable load with arbitrarily many finite connectors. G1 alone makes no endpoint assertion.

## 2. Exact general dual and a closed limit for finite counts

For a finite list $U=(u_i)$ in $H$ put $b_U=\sum_i B[u_i]$, $g_U=\sum_i G[u_i]$, $h_U(p)=\sum_i |C_pu_i|^2$. Then even at a pole or at the ceiling,
$$
 \boxed{K(s)=\sup_{U:\,\max_P h_U\le1}(s g_U-b_U).} \tag{G2}
$$
Include the zero list. To prove the converse to weak duality, fix $0\le t<K(s)$. In the compact set of measures of mass at most $t$, the closed test constraints have empty intersection. A finite subfamily already has empty intersection. Its attainable vector of spring works is compact convex and disjoint from the translated positive orthant of demands. Strict separation gives nonnegative multipliers, absorbed as square roots into the fields, with $t\max h_U<s g_U-b_U$. Normalize or scale without bound if the maximum vanishes. This also proves the infinite case. Compactness gives a minimizing measure whenever the cost is finite. No finite dual attainment or uniqueness is presumed.

In particular $K$ is convex and nondecreasing. The maximum stable stress at budget $t$, when there are positive-work tests, is
$$
 \inf_{U:g_U>0}\frac{b_U+t\max_P h_U}{g_U}.
$$
This follows by homogeneity and compactness, also for lists invisible at every port. At $d<\infty$, $K(d)=\lim_{s\uparrow d}K(s)$ for $d>0$ by G2. For a cone with no linear modal decomposition the same formula gives the exact rate envelope
$$
 K(d-\delta)=\sup_{r\ge0}\{F(r)-\delta r\},\quad
 F(r)=\sup_{\max h_U\le1,\ g_U\le r}(d g_U-b_U).
$$
One inequality uses $g_U\le r$, the other takes $r=g_U$. For example if $F(r)\sim c r^\alpha$, $0<\alpha<1$, $c>0$, maximizing upper and lower power bounds beyond a fixed cutoff gives $K\sim(1-\alpha)c^{1/(1-\alpha)}(\alpha/\delta)^{\alpha/(1-\alpha)}$. This does not assume a universal rate.

**Ordered finite formula.** For fixed $N$ restrict the dictionary to any list of $N$ sites, apply G2 there and minimize over lists. The order matters. A direct alternative using only finite comparisons follows. Take dense unit cone tests $v_i$ and dense site lists and nonnegative rational weights with sum at most integer $T\ge1$. For the first $m$ tests evaluate
$$
 a_{N,T,m}=\lim_{j\to\infty}\min_{\text{first }j\text{ layouts}}
 \left\{\sum k_i +m\max_{i\le m}[-Q_s[v_i]-S[v_i]]_+\right\}.
$$
The limit equals the compact minimum by continuity. As $m$ increases, the minima increase to the exact capped cost: a bounded subsequence has a compact limit satisfying every test, and the mass is continuous. Thus $K_N=\inf_{T\ge1}\lim_m a_{N,T,m}$, including infeasibility. For unrestricted measures G2 has the analogous countable supremum over dense finite lists using the ratio $(s g_U-b_U)_+/\max h_U$ with $0/0=0$ and the positive-over-zero convention. The maxima are limits of finite dense maxima. These are closed limits given the input evaluations, without a general effective stopping time.

For $s<d$, $K_N\downarrow K$: mix an optimizer with an arbitrarily small proportion of a strictly coercive layout, then approximate the measure by atoms in operator norm using continuity of $C_p^*C_p$. More quantitatively, let the strict layout have $n_0$ sites, mass $T_0$ and margin $a>0$. If $m$ representatives cover the dictionary in operator distance $\|C_p^*C_p-C_q^*C_q\|\le h$, moving the optimum costs at most $Kh$ in form norm. Mixing the moved measure with fraction $Kh/(a+Kh)$ of the strict layout gives
$$
 0\le K_{m+n_0}-K\le(T_0-K)\frac{Kh}{a+Kh}. \tag{G3}
$$
At the endpoint strict mixing can fail. For example on $V=\mathbb R\oplus\ell^2$ take $C_n=y_n/n$, $C_\infty=0$, $B[x,y]=\|y\|^2+(x+\langle b,y\rangle)^2$, $G=x^2$, $b_n=2^{-n}$. Here the compact port space is the one-point compactification of the positive integers, $d=1$ and the cross term forbids even a continuous finite endpoint budget. A finite continuous endpoint with no finite atomic optimizer is provided in §5.

## 3. Necessary critical mixtures and an exact sparsification criterion

Suppose $0<K<\infty$ and a strict layout exists. For an optimizer $\mu$ write $A=Q_s+S_\mu$. The unit zero set $Z=\{u\in H:\|u\|=1,A[u]=0\}$ is nonempty and compact in norm. Indeed unit almost-zero fields have a weak limit and the compact parts ($S_\mu$ is norm approximable by finite rank) converge. Lower semicontinuity and feasibility force equality in the $B$ limit, hence strong convergence by the gap and finite kernel. A positive margin would permit reducing mass.

There is a probability $\pi$ on $Z$ and a number $M>0$ with
$$
 \psi(p)=\int_Z |C_pu|^2d\pi(u)\le M,\qquad
 \psi=M\quad\mu\text{-a.e.},\qquad
 KM=\int_Z S_\mu[u]d\pi. \tag{G4}
$$
Indeed no layout of mass $K$ can have strictly greater work than $\mu$ on all of $Z$. Otherwise a small convex step gives a strict margin by compactness of almost-zero tests and bounded perturbation on their complement. Finite-dimensional separation on finite nets, followed by compactness of probabilities on $Z$, gives a mixture with $\int_Z(K|C_pu|^2-S_\mu[u])d\pi\le0$ for every $p$. Explicitly for finitely many ports the convex hull of their difference vectors over $Z$ must intersect the nonpositive orthant, or a positive combination would improve every zero test. Integrate in $\mu$ to obtain equality. The **average** is positive because zero average in the inequalities would make $\pi$-almost every field invisible on a countable dense port set, contradicting strictness. Individual positivity is not required. Conversely G4 and feasibility imply optimality by testing competitors. For $H=V$ the kernel is finite dimensional by the gap and compact perturbation, so the mixture covariance on the kernel has a spectral decomposition giving at most $\dim\ker A$ fields.

For any feasible competitor of excess $\epsilon$, integration gives $0\le\int_Z (Q_s+S_{\tilde\mu})[u]d\pi\le M\epsilon$. On the bilateral space the positive form Cauchy inequality implies for every $v$
$$
 \int_Z |(S_{\tilde\mu}-S_\mu)(u,v)|^2d\pi
 \le M\epsilon\,(Q_s+S_{\tilde\mu})[v]. \tag{G5}
$$
At equality every mixture mode in the support has the same full reaction functional for all optimizers. In particular any optimizer with $N$ sites must reproduce those reactions by those $N$ blocks, not just their modal work. To characterize exact finite realization, use a full-rank mixture on its own span $W$, restrict sites to $\{\psi=M\}$, impose mass $K$ and the reaction identities on $W$, and test positivity on $W^\perp$. These are necessary and sufficient: the identities kill the diagonal and cross blocks on $W$. For a cone use G4 for optimality only.

## 4. Exact bilateral test at any target, including poles

For a fixed finite dictionary stack its maps into $C:V\to Z_0=\operatorname{ran}C$ with the induced Euclidean metric. Let $X=\ker C$, $J$ a bounded right inverse, $P_i$ the coordinate block restrictions on $Z_0$, $H_i=P_i^*P_i$, so $\sum H_i=I$. Recompute $X$ for the chosen dictionary. Use $H=V$. If $Q_s|_X$ has a negative direction no budget suffices. Otherwise let $E=\ker(Q_s|_X)$, $F=X\ominus E$, and $T=Q_s|_F$. The gap on $F$ follows by the same compactness argument as for G4. If $Q_s(E,JZ_0)\ne0$, scaling the null coordinate with either sign rules out every finite design. Otherwise put
$$
 Lz=Q_s(Jz,\cdot)|_F,\quad
 M_s=J^*Q_sJ-L^*T^{-1}L,\qquad
 \boxed{\sum_i k_i H_i+M_s\succeq0,\quad k_i\ge0.} \tag{G6}
$$
This test is necessary and sufficient. Complete the square in $f$ for $u=e+f+Jz$. The residual is $T[f+T^{-1}Lz]$. Hence the condensed form is independent of the lift and all critical fields are $e+Jz-T^{-1}Lz$ with $z$ in the matrix kernel. The nullity adds to $\dim E$; discard zero geometric work when counting physical loads. No inverse of the full target pencil is needed. If $aI\le T\le bI$, use $T^{-1}=b^{-1}\sum_{j\ge0}(I-T/b)^j$ with operator error $\le(1-a/b)^{m+1}/a$ after degree $m$ in a fixed Hilbert metric.

For symmetric $D$ on $Z_0$ define
$$
 \Phi(D)=\min_{k_i\ge0}\{\sum k_i:\sum k_iH_i\succeq D\}
 =\max_{W\succeq0,\ \operatorname{tr}(H_iW)\le1}\operatorname{tr}(DW).
$$
This follows from G2 applied to the finite quadratic demand $D$ (factor $W$ as a sum of outer products), or separation. The maximum is compact since $\operatorname{tr}W\le m$ for $m$ blocks. Thus $K=\Phi(-M_s)$ and $\Phi$ is $m$-Lipschitz in operator norm. If arbitrary coupled PSD purchase is allowed at trace price, the value becomes $\operatorname{tr}(-M_s)_+$ by projection onto the positive demand space and purchase of its positive part. For prescribed ratios $p_i$ summing to one with $H_p=\sum p_iH_i>0$ the exact price is $\max(0,\lambda_{\max}(-H_p^{-1/2}M_sH_p^{-1/2}))$. Minimize over positive rational ratios in a dense sequence, retaining running minima. This converges to the optimal price since one may add arbitrarily small uniform positive stiffness to an optimum and then perturb within the strict margin. Zero-dimensional observation spaces require only the original $X$ test.

## 5. Ceiling classification for a compact continuum of bilateral ports

Assume $H=V$, $0<d<\infty$ and the hypotheses of §1. Choose a $G$-orthonormal basis $U=(u_1,\ldots,u_r)$ of the first rigid eigenspace in $X$. This is possible since $B$ is coercive on $X$ and $G$ compact. Set
$$
 Y=\{v:G(U,v)=0\},\qquad Rv=Q_d(U,v)\in\mathbb R^r .
$$
The entries are full weak reaction functionals with one fixed sign. The basis rotation is immaterial. On $X\cap Y$ there is a positive gap at $d$. Applying the strict argument of G1 on $Y$ gives a finite layout $\tau$ with $Q_d+S_\tau$ coercive there. For $s=d-\delta$, $\delta>0$, completing the square in $a$ for $Ua+v$ gives exactly
$$
 \delta |a+\delta^{-1}Rv|^2+
 (Q_d+\delta G+S_\mu)[v]-\delta^{-1}|Rv|^2.
$$
Define the reaction price
$$
 \Gamma=\min_{\eta\ge0}\{\eta(P): S_\eta[v]\ge|Rv|^2\ (v\in Y)\}.
$$
An infeasible minimum means infinity. Then
$$
 \boxed{K(d)<\infty\ \Longleftrightarrow\ R=0,\qquad
 \lim_{\delta\downarrow0}\delta K(d-\delta)=\Gamma.} \tag{G7}
$$
Indeed at $\delta=0$ the cross term must vanish and $\tau$ then suffices. For finite $\Gamma$, $\mu=\eta/\delta+\tau$ is feasible and $\delta K\le\Gamma+\delta\tau(P)$. Conversely take any bounded subsequence of rescaled optimal measures $\delta\mu_\delta$. Weak compactness and the square identity give the reaction inequality in the limit for every fixed $v$. This proves G7 including divergence to infinity. When finite, all limit points are reaction-price optimizers. In particular one has exactly three possibilities: finite endpoint, inverse first power with positive coefficient, or growth faster than the inverse first power. No universal power in the last case follows. In the first case an optimum at $d$ need not have finite support even though some finite layout works.

**Example at the endpoint.** On $\mathbb R\oplus H^1(0,1)$ use $B=x^2+\int(y'^2+y^2)$, $G=x^2+2\int y^2$, $C_p=y(p)$ for $p\in[0,1]$. Here $d=1$, $R=0$. Testing $y=1$ forces mass at least one and Lebesgue measure attains it. Equality makes this test a null vector, so polarization against all $H^1$ functions forces exactly Lebesgue measure. No finite atomic optimum exists.

**Closed reaction formula.** In the following $W:\mathbb R^r\to Y$ has arbitrary columns, $\|\cdot\|_F$ is Frobenius norm, and $A$ is a real $r\times r$ matrix. Then
$$
 \boxed{
 \sqrt\Gamma=\sup_{\sup_p\|C_pW\|_F\le1}\|RW\|_F
 =\sup_{\|A\|_F=1}\min_{\int C_p^*\,d\Lambda(p)=R^*A}
 \|\Lambda\|_{\rm TV,F}.} \tag{G8}
$$
The equality of functionals is on $Y$ and $\Lambda$ is a $k\times r$ matrix measure with Frobenius variation. Apply the separation proof of G2 to demand $|Rv|^2$. Arbitrarily many test columns can be reduced to at most $r$ by right projection onto the row space of $RW$ followed by an isometry onto that space. The numerator is unchanged and every observation norm can only decrease. Dualize the Frobenius norm with $A$. For each fixed $A$, the functional $\langle A,RW\rangle_F$ on $p\mapsto C_pW$ is well-defined since $R$ vanishes on $X\cap Y$. If bounded, extend it with the same norm by Hahn–Banach to the continuous matrix functions, then represent by a matrix measure by the Riesz representation theorem. The representing norm is the total variation in the dual Euclidean metric. Unboundedness precludes representation. This proves G8 with the stated conventions. In particular finiteness is equivalent to representability of all $r$ reaction components by finite vector measures. With one mode the optimal measure for G7 is $\|\lambda\|_{\rm TV}|\lambda|$ for a least-variation reaction $\lambda$, by Cauchy–Schwarz and G8. A derivative of a line load that is unbounded in the observation sup norm cannot be replaced by a finite force measure.

**Realization of the third case.** In the sequence example of §2 replace $b_n$ by $1/n$. Then $R y=\sum y_n/n$ and representation by the ports $y_n/n$ requires all coefficients equal to one, of infinite variation. In fact for $s=1-\delta$ the exact condition is
$$
 \sum_{n\ge1}\frac1{n^2+k_n}\le\frac{\delta}{1-\delta}.
$$
Complete the square in $x$, then use the norm of the linear functional on the weighted $\ell^2$ space. For small positive $\delta$ the least cost has $k_n=(t^2-n^2)_+$ where $t>1$ makes the inequality tight. Pointwise minimization of $k+t^4/(n^2+k)$ proves optimality by summation. Integral comparison gives $\delta\sim2/t$, $K\sim2t^3/3$, hence $\delta^3 K\to16/3$. This is an abstract compact-port example, not a coefficient for either physical plate benchmark.


**Every faster power is possible in this operator class.** Keep $C_n=y_n/n$ and put $b_n=n^{-\beta}$, $1/2<\beta<2$. The same completion gives demand $\sum n^{2-2\beta}/(n^2+k_n)\le\delta/(1-\delta)$. The multiplier $t^{2+2\beta}$ gives
$$
 k_n=(t^{1+\beta} n^{1-\beta}-n^2)_+,\qquad
 \delta\sim C_\beta t^{1-2\beta},\quad
 K\sim H_\beta t^3,
$$
$$
 C_\beta=\frac1{2-\beta}+\frac1{2\beta-1},\qquad
 H_\beta=\frac1{2-\beta}-\frac13 .
$$
Indeed the active and inactive sums are $t^{-1-\beta}\sum_{n<t}n^{1-\beta}$ and $\sum_{n\ge t}n^{-2\beta}$, respectively. Integral comparison gives the constants and subtraction of $\sum_{n<t} n^2$ gives the price. Thus $K\sim H_\beta(C_\beta/\delta)^{3/(2\beta-1)}$. For any prescribed exponent $\gamma>1$ choose $\beta=(1+3/\gamma)/2$. At $\beta=2$ the active sum is harmonic, giving $\delta\sim t^{-3}\log t$, $K\sim t^3\log t$ and $K\sim\log^2(1/\delta)/(9\delta)$. For $\beta>2$ G8 gives $\Gamma=(\sum n^{1-\beta})^2$ because the coordinate reactions determine every finite-index mass. This exhibits a boundary between a finite reaction price, a logarithmic enhancement and a continuum of powers with the very same dictionary. These examples concern growth with load, not convergence with count.

## 6. Finite ports, arbitrary multiplicity and the bounded correction

Keep §5 with a fixed finite dictionary and the notation of §4. Choose a lift $J$ in $Y$ by subtracting $U G(U,J)$. On $F=X\cap Y$ condense as in G6 but now at $s=d-\delta$ **without** eliminating $U$, and denote the regular matrix by $M(s)$. Put $R_0=RJ$, $D=R_0^*R_0$. Since $R|_F=0$,
$$
 K(d-\delta)=\Phi(D/\delta-M(d-\delta)).
$$
The complementary gap makes $M(d-\delta)=M(d)+O(\delta)$ by the resolvent identity. Let $\mathcal W$ be the compact dual set of §4 and $\mathcal W_D$ its maximizing face for $D$. Then
$$
 \boxed{
 K(d-\delta)=\frac{\Phi(D)}{\delta}
 +\max_{W\in\mathcal W_D}-\operatorname{tr}(M(d)W)+o(1).} \tag{G9}
$$
A maximizer on the face gives the lower expansion. Every limit of maximizing matrices belongs to the face by boundedness of the remaining term. Dropping the nonpositive leading difference gives the upper expansion. This argument permits a multiple rigid load and vanishing optimal fractions. When $\Phi(D)>0$ the optimized stress at large budget $t$ is $d-\Phi(D)/t-\Phi(D)c/t^2+o(t^{-2})$ where $c$ is the bounded term in G9, by bracketing the inverse with $c\pm\epsilon$. For a finite catalogue with at most $N$ purchased sites, enumerate subsets. Maximize their ceilings first, then minimize the leading price and then the bounded correction among ties. This statement assumes each retained subset satisfies §1, or has had a common zero-work radical removed, and the maximal ceiling is positive finite. A continuum of moving subsets does not justify this finite exchange of limits.

For independent full block coordinates ($Z_0$ a direct product), write $R_0=(R_1,\ldots,R_m)$. Applying G8 and blockwise Frobenius duality gives
$$
 \sqrt{\Phi(D)}=\max_{Z\succeq0,\ \operatorname{tr} Z=1}
 \sum_i\sqrt{\operatorname{tr}(Z R_iR_i^*)}.
$$
Indeed $Z=AA^*$ and the representing blocks for $R_0^*A$ are unique. In the single-mode case the coefficient is $(\sum_i\|R_i\|)^2$ and the limiting fractions are proportional to the reaction norms by equality in Cauchy–Schwarz. In a redundant system the minimum over representations in G8 is essential.

## 7. What the classification covers

G1–G5 include fixed homogeneous contact cones where indicated. The linear splitting G6–G9 is bilateral. In particular the compact-dictionary example in §5 is independent of the unilateral boundary-layer proof in [Fixed clearance](FIXED_CLEARANCE_CEILING.md). No claim of one common microscopic exponent follows from spectral reachability. The graph application derives a count law using additional local bending and observation information. The formulae are invariant under orthogonal changes of normalized port axes, sign reversals of individual observations and orthogonal changes of rigid basis. A change of physical units must transform the purchase metric too.

## 8. Counting the entire bilateral spectrum through a pole

For the finite dictionary of §4 let $s$ now be arbitrary, including $s>d$. In $X$ use the negative, zero and positive spectral spaces of $Q_s|_X$, denoted $X_-,E,F$. Negative and zero spaces are finite dimensional and the positive block has a gap because the form is a compact perturbation of a coercive operator (add a positive projection on the finite kernel of $B$). Put $Y_0=X_-\oplus F$, $T=Q_s|_{Y_0}$ and form $M_s$ by G6 on $Y_0$, now using an invertible indefinite $T$. Write $R_E=Q_s(E,J)$ in an orthonormal basis of $E$, $r_E=\operatorname{rank}R_E$, and let $Z$ be an isometry onto $\ker R_E$ in $Z_0$. Set $P_s=Z^*(M_s+\sum k_iH_i)Z$. Then
$$
 \boxed{\begin{aligned}
 n_-(Q_s+S)&=\dim X_-+r_E+n_-(P_s),\\
 n_0(Q_s+S)&=\dim E-r_E+n_0(P_s).
 \end{aligned}} \tag{G10}
$$
Eliminating $Y_0$ by an invertible triangular change of variables contributes its inertia and leaves the bordered matrix with blocks $0,R_E,R_E^*,M_s+\sum k_iH_i$. Split off $\ker R_E^*$ and split the ports into $(\ker R_E)^\perp$ and $\ker R_E$. The coupled $2r_E$ block has form $\left(\begin{smallmatrix}0&D\\D^*&H\end{smallmatrix}\right)$ with $D$ invertible. Shifting the first coordinate removes $H$, giving $r_E$ signs of each kind. Its inverse has zero lower right block, hence elimination leaves exactly $P_s$. This proves both counts. At a zero, lift $z\in Z\ker P_s$ by solving $R_E^*e=-(M_s+\sum k_i H_i)z$ and add $Jz-T^{-1}Lz$ to the resulting rigid field. The homogeneous choices account for the missing nullity.

If $B+S$ is coercive, compact spectral decomposition of $(B+S)^{-1/2}G(B+S)^{-1/2}$ identifies the two counts at $s>0$ with loads strictly below and exactly at $s$. Thus the $j$th load is at least $s$ iff the first count is below $j$. At most $\dim Z_0$ loads can be lifted across a given target by a finite port family, by restricting to the kernel of its observation on any negative subspace. The test remains valid when the unconstrained or rigid spectrum has a multiple pole. If the installed elastic form is singular, the inertia identities still hold, but physical interpretations must account for zero-work gauges and mechanisms.

For example the single block $\left(\begin{smallmatrix}0&r\\r&m+k\end{smallmatrix}\right)$ with $r\ne0$ has negative determinant for every finite $k$. Its rigid null coordinate costs one unavoidable negative direction. When $r=0$ the same coordinate is an exact surviving zero and the other sign is decided by $m+k$. Replacing the zero by a small artificial stiffness would lose this distinction.

## 9. When the connectors change the prestress

We now replace a hypothesis of G1. Use a separable pre-buckling space $W$, a closed convex set $D_0\subset W$ containing zero, a symmetric form $A\ge aI$, $a>0$, unit external load $b\in W^*$ and norm-continuous finite-block ports $L_p$ on $W$. Let $A_\mu=A+\int L_p^*L_p\,d\mu$. Purchase the pre-buckling and incremental channels together with the same price measure. The unit state $x_\mu$ solves
$$
 x_\mu\in D_0,\qquad A_\mu(x_\mu,y-x_\mu)\ge b(y-x_\mu)\quad(y\in D_0).
$$
This is the unique minimizer of a strictly convex quadratic energy. In the proportional-load interpretation use a cone $D_0$ and linear stress recovery, so the state at positive multiplier $s$ is $s x_\mu$. Take a norm-continuous map $x\mapsto G(x)$ into bounded symmetric forms on $V$. For the fixed target test use $B+S_\mu-sG(x_\mu)$ on a fixed closed homogeneous cone $H$. The results below through G13 need no sign or compactness of $G(x)$, but to interpret a maximum as a positive first load use $B+S_\mu\ge0$ and the positive geometric-work tests. The target identities also allow a continuous target-dependent form in place of $sG(x)$. Such a replacement need not be proportional along a load path.

### 9.1. Exact elimination of the layout at a given state

For fixed $x\in D_0$, take finite lists $u_j\in H$, $y_l\in D_0$, $\gamma_l\ge0$. Define
$$
 \begin{aligned}
 H_x(p)&=\sum_j|C_pu_j|^2+
 \sum_l\gamma_l\, L_p x\cdot L_p(y_l-x),\\
 D_x&=\sum_j(sG(x)[u_j]-B[u_j])+
 \sum_l\gamma_l\,(b-Ax)(y_l-x).
 \end{aligned}
$$
The exact optimum with state feedback is
$$
 \boxed{K_{\rm fb}(s)=\inf_{x\in D_0,\ \|x\|\le\|b\|/a}
 \ \sup_{\max_P H_x\le1} D_x.}\tag{G11}
$$
Include empty lists. One may impose any specified state-dependent incremental test set at fixed $x$ in this identity, using that set for the list. Global continuity or attainment then needs a separate check. If the state is free ($D_0=W$), replace the entire second list by one unrestricted adjoint vector $z=\sum\gamma_l(y_l-x)$. The two state terms become $L_p x\cdot L_p z$ and $(b-Ax)z$ respectively.

Testing the state inequality with zero gives the radius bound. At fixed $x$ the two families are linear inequalities in the **same** measure. Apply compact finite-intersection separation as in G2. Since $H_x$ may change sign, the support function of the budget ball at cost $t$ is $t\max(0,\max H_x)$. A positive separated demand with nonpositive maximum scales to infinity. This proves G11 including unattainable states. One must keep the state outside the supremum. Replacing stress by that of the unconnected member can even reverse the sign of a design sensitivity.

### 9.2. A convergent formula with only finite choices at each stage

Write $M_L=\max\|L_p\|$, $M_C=\max\|C_p\|$. On mass at most $T$, weak convergence of designs gives norm convergence of both integrated operators by uniform finite-rank-in-parameter approximation (use partitions of unity on $P$). Subtracting the two state inequalities gives
$$
 \|x_\mu-x_\eta\|\le\|b\|a^{-2}\|A_\mu-A_\eta\|.\tag{G12}
$$
Thus the stability forms converge in norm. A bounded feasible minimizing sequence has a feasible limit for fixed $H$. The same holds with at most $N$ sites by compactness of ordered lists including zero weights. This gives actual attainment when finite. For a Lipschitz stress map with constant $C_G$, a move changing the installed incremental form by at most $h_C$ and the state operator by at most $h_L$ costs at most $h_C+s C_G\|b\|h_L/a^2$ in stability margin. In particular every strictly stable continuous design can be approximated by finite designs of the same cost. Strictness of one unrelated design need not permit convex mixing here.

For a direct evaluation let $\mu_j$ run over dense rational finite layouts of mass $\le T$, or such layouts of count $\le N$. Take dense unit tests $u_i$ on $H$ (omit the empty test set). Let $R_i(\mu)=(sG(x_\mu)-B-S_\mu)[u_i]$. Then
$$
 K_{\rm fb}=\inf_{T\in\mathbb N_{>0}}\lim_{m\to\infty}\lim_{j\to\infty}
 \min_{l\le j}\{\mu_l(P)+m\max_{i\le m}(R_i(\mu_l))_+\}. \tag{G13}
$$
For the count restriction use the same expression with the restricted list. The inner dense limit minimizes a continuous function on the compact capped set. The next increasing limit enforces every test by compactness, including when the cost diverges. A strict feasible optimum or rational equality layout is unnecessary. For a finite dictionary with free state, stack $L_p$ as $L$ and the weights as block diagonal $D_k$. Then
$$
 x_\mu=A^{-1}b-A^{-1}L^*D_k^{1/2}
 (I+D_k^{1/2}LA^{-1}L^*D_k^{1/2})^{-1}D_k^{1/2}LA^{-1}b .
$$
Multiplication by $A_\mu$ verifies this formula even at zero weights. For general states approximate $x_\mu$ by the best objective among the first $n$ members of a dense list in $D_0$. Strong convexity bounds squared distance by twice the objective excess divided by $a$, hence the selected states converge. Take that finite limit first in G13. Alternatively project $x-\rho(A_\mu x-b)$ onto $D_0$ and iterate with $\rho=(\|A\|+TM_L^2)^{-1}$. The Lipschitz factor is at most $1-\rho a$ by the spectral bounds and the nonexpansive projection. The fixed point condition is precisely the state inequality. These are closed limits given input evaluations and dense generators. No general finite stopping test for a zero margin follows.

### 9.3. Feedback in the rigid correction

For a finite catalogue take $D_0=W$, $H=V$, a linear continuous compact-form-valued stress recovery $G(x)$, and proportions $p_i\ge p_*>0$ summing to one, with installed strengths $K p_i$. Assume $G(x_K)\ge0$ along the path and at its limit. Write $x_\infty$ for the constrained state on $\ker L$. On $Z_L=\operatorname{ran}L$ choose the $A$-orthogonal lift $J_L$ from the complementary space, and put
$$
 P_L(p)=\sum p_i (L_i J_L)^*(L_i J_L),\qquad
 x_1(p)=J_L P_L(p)^{-1}J_L^* b .
$$
Then $x_K=x_\infty+K^{-1}x_1+O(K^{-2})$, since the lifted coordinates solve $(KP_L+J_L^*AJ_L)z=J_L^*b$. For incremental ports use $X=\ker C$, $Z_C=\operatorname{ran}C$ with any bounded lift $J_C$ and $P_C$ defined analogously. Take $B$ coercive on $X$, a finite positive first rigid load $d$ for $G_\infty=G(x_\infty)$ on $X$, its $G_\infty$-orthonormal cluster $U$, and the complementary gap as in G7. Write $R=(B-dG_\infty)(U,J_C)$. Then
$$
 \boxed{s_1(K,p)=d-\frac{\lambda_{\max}\left[
 R P_C(p)^{-1}R^*+d\,G(x_1(p))(U,U)\right]}{K}
 +O(K^{-2}).}\tag{G14}
$$
Zero-dimensional lifted spaces contribute zero. Both inverses are on actual ranges. The stress term can have either sign.

Indeed eliminate the incremental port block at $s=d+\xi/K$, $|\xi|$ bounded. Its inverse is $P_C^{-1}/K+O(K^{-2})$. The rigid complementary block stays positive with bounded inverse. Its coupling to the cluster is $O(K^{-1})$, giving only a second-order correction. The remaining block equals $-K^{-1}(\xi I+R P_C^{-1}R^*+dG(x_1)(U,U))+O(K^{-2})$. Positivity below and a negative test above the predicted load, with sufficiently large fixed slack times $K^{-2}$, bracket the first load. All errors are uniform on the stated compact proportion set because both purchase matrices dominate $p_* I$. Thus the best load with **exact** budget and these floors minimizes the displayed largest eigenvalue. It is a finite matrix formula with convergent grid evaluation on a nonempty floored simplex. It need not describe the optimum at budget **at most** $K$.

For a simple rigid mode and independent full coordinates in both catalogues the correction is $\sum c_i/p_i$ with
$$
 c_i=\|R_i\|^2+d\,G(J_{L,i}J_{L,i}^*b)(U,U).
$$
For positive $c_i$ the unconstrained interior answer is $p_i=\sqrt{c_i}/\sum\sqrt{c_j}$, coefficient $(\sum\sqrt{c_j})^2$. With floors or signed $c_i$, enumerate faces with the remaining fractions at their floors. On two or more free coordinates an interior minimum requires positive $c_i$ proportional to $p_i^2$, or all zero. All negative free coefficients give strict concavity and mixed signs cannot have equal derivatives. Check the vertices separately. This solves the floored scalar allocation in finite operations.

**A sharp obstruction to monotonicity.** Take one state $x=1/(1+k)$, one incremental coordinate with $B=1$, $S=k$, $G(x)=3-2x$ and $k\ge0$. Its first load is $(1+k)^2/(1+3k)$. At target $9/10$ the feasible set is $[0,1/5]\cup[1/2,\infty)$ by the quadratic $10k^2-7k+1\ge0$. The constant term in the stress map can be realized by a second unobserved unit state. To see an actual sign change in G14, take $B=\operatorname{diag}(1,2)$, $C(u)=u_2$, $G(x)=\operatorname{diag}(2-x,1)$ with the same state. For large $k$ the first load is $(1+k)/(1+2k)=1/2+1/(4k)+O(k^{-2})$, above its rigid limit. Here $R=0$ and the stress term in the bracket is $-1/4$. These two examples rule out an unconditional extension of fixed-stress monotonicity and the rigid upper bound.

## 10. Folded walls, unilateral gaps and elastic slip

The following specifies which full-field problems the preceding results actually solve. Use finitely many bounded rectangular wall charts, with periodic or specified end conditions. Write $(v_i,w_i)\in H^1(\Omega_i;\mathbb R^2)\times H^2(\Omega_i)$ for membrane and normal fields. In a fixed reference frame write the midsurface displacement as $d_i=E_i v_i+n_i w_i$ with tangent isometry $E_i$ and unit normal $n_i$. The displacement at signed normal offset $r_i$ is $d_i-r_i E_i\nabla w_i$. At each fold impose equality of the two specified line displacements and the specified linear rotation relation, for example equality of the signed infinitesimal rotations about the common tangent for a rigid dihedral angle. In a panel frame the latter scalar is $\pm\partial_{m_i}w_i$ for in-plane conormal $m_i$ with sign fixed by the tangent orientation. These linear constraints are closed by line traces. Use a common frame for translations and work-conjugate forces for any nonorthogonal change of coordinates. Retain relative rigid motions. Quotient only common zero-work gauges.

Use positive membrane elasticity on $\operatorname{sym}\nabla v_i$ and positive bending elasticity on $D^2w_i$. Korn's inequality modulo planar rigid motions and second-order Poincaré give the G1 elastic gap modulo a finite kernel on the product. It persists on a closed fold subspace. Otherwise a normalized sequence orthogonal to the restricted kernel with energy tending to zero would converge along a subsequence to a member of that kernel by finite dimensionality of the ambient nullspace. Check the common-kernel assumption separately for strict reachability.

On matched planar interfaces use a common parametrization with bounded pullbacks in $L^2$, and relative offset displacement $d_{ij}^r$. Enforce $g_{ij}=n_{ij}\cdot d_{ij}^r\ge0$ a.e. on every initially touching, pressure-free interface. This is a weakly closed convex cone, by testing against all positive $L^2$ functions. For parallel charts the normal gap is a difference of $H^2$ fields up to signs and is continuous. A finite port may purchase several channels simultaneously, for instance
$$
 C_p u=W_p^{1/2}
 \begin{pmatrix}
 \int \rho_p\,g_{ij}\\
 \int \rho_p\, E_{ij}^T d_{ij}^r
 \end{pmatrix},
 \qquad W_p\succeq0 .
$$
The kernel has unit integral, with footprint inside the overlap and positive clearance, and varies continuously in $L^2$ on the compact parameter set. The fixed matrix per cost unit varies continuously as well. Only the continuous normal difference may alternatively be sampled at a point. Elastic shear slip of a fastener is compatible with frictionless sheet contact. There is no Coulomb dissipation law in this energy.

For example take the prestate as a membrane equilibrium on a closed compatible space with coercive elasticity after supports and $L_p$ the corresponding footprint slips. For a fixed homogeneous gap cone assume that the prestate creates no normal gap or pressure and the linearized gap map is fixed. Use recovered symmetric compressive stress resultants $N_i(x)$, continuous linear maps to $L^2$, in
$$
 G(x)[u]=\sum_i\int_{\Omega_i}\nabla w_i^T N_i(x)\nabla w_i .
$$
Hölder and compact embedding $H^2\hookrightarrow W^{1,4}$ in two dimensions give boundedness, compactness at each state and norm Lipschitz continuity. This is a transverse geometric-work model. Inclusion of membrane-gradient prestress needs additional bounds such as $L^\infty$ stress for boundedness and a separate high-mode stability check for rigid asymptotics. G11–G13 themselves only need boundedness and norm continuity. They give the coupled target test, for any number of walls, folds, ports and simultaneous nonpenetration constraints in the stated model. Finite input generators for G13 are additional data. A dense set in the ambient space intersected with the cone need not be dense in the cone. For a Hilbert projection implementation one can instead project a dense ambient list onto the closed convex cone. To evaluate each projection take nested finite linear inequalities from a dense positive test family on the interfaces, keeping the fold subspace as ambient. Each projection uses the finite Gram matrix of the restricted Riesz representatives and active-face enumeration. Projection distances increase to the exact distance by weak compactness and density, and equality of limiting norms gives strong convergence. Remove zero projections before unit normalization. This gives an ordered limit assuming the fold-space Riesz maps are evaluable.

### 10.1. Exact elimination of unrestricted slip fields

At fixed state and installed layout let $A_s=B+S_\mu-sG(x_\mu)$ and let $Z$ be a closed subspace in the lineality of the convex cone, for instance those compatible in-plane variations leaving every gap unchanged. Suppose $T=A_s|_Z$ is coercive. For $v\in H\cap Z^\perp$ put $Fv=A_s(v,\cdot)|_Z$. Then
$$
 \boxed{A_s\ge0\text{ on }H
 \iff A_s[v]-\langle Fv,T^{-1}Fv\rangle\ge0
 \quad(v\in H\cap Z^\perp).}\tag{G15}
$$
Every field decomposes with its projection onto $Z$ removable without changing feasibility. Completing the square gives the minimizing slip $-T^{-1}Fv$. For a nonnegative $T$ with a gapped complement, first require $Fv$ to annihilate $\ker T$ for each such $v$ (unbounded linear work otherwise), then use the inverse on the complement. A negative direction in $Z$ precludes feasibility. In a chosen Hilbert metric a positive gapped inverse has the G6 geometric series. If a slip variation changes another active gap it cannot be freely eliminated in G15. G11 still tests the unsplit cone.

### 10.2. A rigid reaction theorem with active contact

With prescribed prestress return to G1 and a **convex** cone $H$. Let $0<d<\infty$ and suppose all rigid minimizing fields are spanned by a finite $G$-orthonormal family $U$ of rigid minimizers in the lineality $H\cap(-H)$. Put $Y=U^{\perp_G}$ and $R=Q_d(U,\cdot)$. Then
$$
 \boxed{\lim_{\delta\downarrow0}\delta K(d-\delta)=
 \Gamma_H=\min_{\eta\ge0}\{\eta(P):S_\eta[v]\ge |Rv|^2\ (v\in H\cap Y)\}.}\tag{G16}
$$
Finite endpoint cost is equivalent to $R=0$ on $H\cap Y$. Indeed $H=\operatorname{span} U+(H\cap Y)$ and $Q_d$ vanishes on the span by polarization. On $X\cap H\cap Y$ the strict inequality at $d$ follows by the compactness argument in G1 and the assumption on all rigid minimizers. Apply G1 there with ambient $Y$ and cone $H\cap Y$ to buy a fixed strict margin at $d$. The exact square in G7 now holds for arbitrary signed rigid coefficients and every remaining **admissible** field. The compactness and upper design argument of G7 then proves G16. The dual is G2 with demand $|Rv|^2$ and lists in $H\cap Y$. For a finite catalogue finiteness of $\Gamma_H$ requires a bound by the summed squared port norm on this cone. Without such a bound even a lineality cluster can have a nonclassical rate. The one-sided rigid minimizers of the fixed-clearance two-sheet problem need not satisfy the lineality hypothesis.

### 10.3. When pre-contact changes the tangent cone

For a finite normal-contact catalogue in the prestate, take $D_0=\{x:\ell_j x\ge0\}$ with linear gaps. For the conservative critical-cone test assume normals in the incremental space $m_j$ consistent with the base constraints and use multipliers $r_j\ge0$. The following exact branch evaluation avoids assigning a bilateral constraint to every touching site. Enumerate the positive-gap, zero-gap positive-pressure and zero-gap zero-pressure sets $O,P,Z$. Impose
$$
 A_\mu x-b=\sum_j r_j\ell_j,\qquad
 \ell_O x>0,\quad \ell_{P\cup Z}x=0,\qquad
 r_P>0,\quad r_{O\cup Z}=0 .
$$
The incremental cone has $m_Pu=0$, $m_Zu\ge0$ and no condition on $O$. In the same state and incremental space with $m_j=\ell_j$ this is the tangent cone intersected with the annihilator of $A_\mu x-b$. Thus redundant multipliers give the same cone. For other maps use specified consistent pressure data or require representation independence. The multiplier representation follows by separation in the finite gap image. This gives the stipulated second-variation test for linear constraints, with no extra curvature work.

At fixed $(x,r)$ use G11's free adjoint with $b$ replaced by $b+\sum r_j\ell_j$ and this branch cone. Take the infimum over the branches and admissible $(x,r)$. For an ordered limit alternatively impose every strict positive quantity $\ge1/n$, bound the multiplier norm and cost by integers, then exhaust. On each capped branch use G13 adding the state equilibrium residual in dual norm and the scalar constraint violations to the penalty. Use dense bounded lists of $r$ and compute $x=A_\mu^{-1}(b+\sum r_j\ell_j)$ directly, leaving no infinite-dimensional state search. Compactness and continuity on each **fixed** branch justify the limit. A branch infimum need not be attained in the unclosed union. This construction treats finite changing contact conditions. A moving continuum contact zone with prepressure, curved constraints, friction or a nonlinear equilibrium path requires its own consistent tangent law.

## 11. Exact-budget optimization with vanishing fractions and changing rigid rank

We remove the proportion floor of G14 for a finite fixed catalogue. Strengths are in one normalized price unit. Use its free linear prestate, bilateral incremental space, bounded blocks, $A$ coercive, $B$ nonnegative with the finite-kernel gap of G1, and continuous linear recovery into compact symmetric forms. Assume $G(x_k)\ge0$ and a common finite stress cap $S$ containing the optimal first loads under discussion. A sufficient cap is a single $u\in\ker C$ with $\inf_k G(x_k)[u]>0$, giving $S=B[u]/\inf_k G(x_k)[u]$. Without a bound the results about finite capped loads apply to the truncated problem only. At a singular elastic design define the load by the largest $s\in[0,S]$ for which the form is nonnegative, as in G2.

### 11.1. One fixed finite reduction for every face

Let $E_L$ be the $A$-orthogonal complement of $\ker L$ in $W$. This is finite dimensional. The state differs from $x_\infty$ only in $E_L$, where its coordinates are rational functions of $k$ by the positive finite solve in §9.3. They stay in a bounded box by coercivity. Choose a finite-dimensional $E\subset V$ containing $\ker B$ and all incremental port representers, enlarged so on $F=E^\perp$
$$
 T(x,s)=(B-sG(x))|_F\ge a_0 I,\quad a_0>0
$$
for the whole closed state box and $0\le s\le S$. Indeed approximate each of the finitely many compact coefficient operators of $G$ on the affine state space by finite rank in norm and include their ranges and adjoint ranges, taking the summed tail below half the elastic gap after multiplication by the bounded coordinates and $S$. With $Q=B-sG(x)$ define
$$
 M(x,s)=Q_{EE}-Q_{EF}T^{-1}Q_{FE}.
$$
The exact test at **every** finite $k$, including zero blocks and modal poles, is
$$
 \boxed{ M(x_k,s)+\sum_i k_i (C_i|_E)^*(C_i|_E)\succeq0. }\tag{G17}
$$
This is the Schur square on $F$ where all connector maps vanish. Matrix entries of $M$ are real analytic in a neighborhood of the compact box by the resolvent series, with the uniform G6 truncation bound for the inverse. No finite-rank approximation replaces the spectrum in G17. Only the choice of the complementary space uses compact approximation. The full field is recovered by adding $-T^{-1}Q_{FE}u_E$ at equality.

### 11.2. Convergent expansion of the optimized load

Write $h=1/K$, $p_i=h k_i$. For exact cost use $\sum p_i=1$ and for a cap use $\sum p_i\le1$, always with $p_i\ge0$. On either simplex the maximum $s_*(1/h)$ is attained at each $h>0$ by compactness and closedness. For sufficiently small positive $h$ there is **one maximizing selection** and a common positive integer $m$ such that
$$
 \boxed{\quad s_*(1/h)=\sum_{n\ge0}d_n h^{n/m},\qquad
 p_i(h)=\sum_{n\ge0}p_{in}h^{n/m}.\quad} \tag{G18}
$$
These series converge on a one-sided neighborhood. They need not describe arbitrary oscillating choices among ties.

Here the external mathematical input is the one-variable globally subanalytic Puiseux theorem, as recalled in [R. Soufflet, *Asymptotic expansions of logarithmic-exponential functions*, Introduction, pp. 125–126](https://www.maths.tcd.ie/EMIS/journals/em/docs/boletim/vol331/v33-1-a6-2002.pdf). Specifically, a bounded real function definable in the ordered real field with restricted analytic functions has on a sufficiently small right interval a convergent expansion in nonnegative integer powers of a single fractional power of the argument. Only this globally subanalytic case is used.

To verify applicability, retain bounded state coordinates as variables and multiply their finite equilibrium equations and G17 by $h>0$. All terms on the compact boxes are restricted analytic after affine rescaling. Positivity uses finitely many principal minors. The maximum is described by existence of a feasible point and nonexistence of a point with larger load, hence is definable by a first-order formula in this same structure. Break ties by taking successively the least feasible coordinate among maximizers. The fibers are compact at positive $h$ and this prescription uses only finitely many further quantifiers. Apply the stated theorem to each bounded output and take the least common multiple of denominators. This proves G18. The naive substitution $h=0$ into the multiplied equations can create spurious states and is not used.

Each selected site is eventually absent, finite in the limit (possibly vanishing), or grows like $c_i K^{1-n_i/m}$ where $c_i>0$ and $0\le n_i<m$. Thus diverging sites may have **zero limiting budget fraction**. For either budget convention a nonconstant optimal branch has a leading nonzero rational power correction and is eventually monotone. For a cap the correction is nonpositive relative to its limit by nesting. If $s_*(K)=d_0-c K^{-\alpha}+o(K^{-\alpha})$ for a cap with $c,\alpha>0$, the inverse price is asymptotic to $(c/(d_0-s))^{1/\alpha}$ as $s\uparrow d_0$. When the capped optimum becomes constant, finite attainment replaces that inversion. G18 is an existence and structure theorem. It does not give an effective common denominator or a uniform radius for all input operators. For finite algebraic matrix input G17 can alternatively be evaluated by real polynomial quantifier elimination after clearing positive denominators.

### 11.3. Which limiting load is being expanded?

Under the additional assumption that $B$ is coercive, the constant term has a direct characterization. Compactify each $k_i$ to $[0,\infty]$ using $k_i/(1+k_i)$. At a point of this cube let $I$ denote the infinite indices and $b$ the finite strengths on the rest. Solve the prestate on $\bigcap_{i\in I}\ker L_i$ with the finite terms retained, obtaining $x_{I,b}$. Compute $d(I,b)$ by testing
$$
 B+\sum_{i\notin I} b_i C_i^*C_i-sG(x_{I,b})
 \quad\text{on }\bigcap_{i\in I}\ker C_i
$$
up to the cap. Then
$$
 \boxed{d_0^{\rm exact}=\max_{I\ne\varnothing,b}d(I,b),\qquad
 d_0^{\rm cap}=\max_{I,b}d(I,b).}\tag{G19}
$$
Along a sequence approaching a cube point, prestate energy bounds force all diverging observations to zero. Test equilibrium against constrained vectors to identify the weak limit. The state lives in a fixed affine finite-dimensional space, so convergence is strong. A constrained negative test gives the upper load limit. For $s<d(I,b)$ a sequence of unit negative tests would have a weak limit in the constrained subspace. Compactness of the recovered geometric operator and coercivity of $B$ prevent a zero limit. Lower semicontinuity would then contradict strict positivity on every nonzero constrained vector. The same proof allows already infinite indices by passing to a subsequence with a fixed subset of such indices. This gives continuity on the compact cube, including the capped case of no positive geometric work. Exact unbounded cost requires at least one infinite index in a subsequential limit. Conversely any such point is reached by keeping the finite strengths fixed and sharing the remainder among $I$. The capped problem also admits purely finite limits. This proves G19. Full locking need not be the maximizing face.

**Explicit changing-rank example.** With independent state coordinates $x_i=1/(1+k_i)$ and a constant state component take $B=I_3$, $S=\operatorname{diag}(0,k_1,k_2)$ and $G=\operatorname{diag}(1+x_1-x_2/2,0,0)$. Its exact optimum spends everything on port one. Thus $d_0=2$ although locking both gives one. A nonzero geometric term on the last two coordinates small enough to keep their loads above two leaves the example unchanged.

### 11.4. A sharp fractional allocation caused by feedback

Use $A=I$, unit right-hand sides, state coordinates $1,(1+k_1)^{-1},(1+k_2)^{-1},(1+2k_2)^{-1}$ (the second installation buys two state entries with squared gains one and two). With the same $B,S$ as above take the sole nonzero geometric entry to be the linear combination with coefficients $(1,1,-1,2)$. Writing $y=k_2$, the reciprocal first load at exact cost $K$ is
$$
 1+\frac1{1+K-y}+\frac1{(1+y)(1+2y)}.
$$
The variable part is strictly convex on $[0,K]$ by direct differentiation. For large $K$ its unique interior minimizer satisfies
$$
 (1+K-y)^{-2}=\frac{3+4y}{(1+y)^2(1+2y)^2}.
$$
This forces $y\to\infty$, $y/K\to0$, then $y^3/K^2\to1$. Substitution and inversion give
$$
 \boxed{k_2\sim K^{2/3},\qquad
 s_*(K)=1-K^{-1}-\tfrac32 K^{-4/3}+o(K^{-4/3}).}\tag{G20}
$$
The second port has zero leading fraction but must diverge. Dropping it changes the limiting load, and imposing a positive fraction changes the first correction. Neither example requires stress varying with the incremental displacement.

## 12. Continuum prepressure, moving contact and incremental sliding

This section gives a local stability test at a solved prestate. The equilibrium multiplier and the test stress must correspond to the same physical loading protocol. We use a common state and incremental Hilbert space with affine kinematic constraints incorporated, and a **specified** incremental potential. Changes in geometry beyond the given second variation and general nonassociated Coulomb evolution are outside this result.

Let $J$ be a fixed proper lower semicontinuous convex functional, including an indicator of admissible nonpenetration and possibly a convex dissipation potential for one increment with fixed history. Equilibrium is
$$
 A_\mu x+\zeta=b,\qquad \zeta\in\partial J(x),\qquad
 A_\mu=A+\int L_p^*L_p\,d\mu .
$$
Here $b$ is the applied state load at the tested equilibrium. If geometric softening is included, prescribe the smooth tangent consistently with that equilibrium. In particular a purely quadratic prestate model alone does not generate a negative geometric stiffness. Assume the local energy increment has the expansion
$$
 \Pi(x+w)-\Pi(x)=J(x+w)-J(x)-\langle\zeta,w\rangle
 +\tfrac12(B+S_\mu-sG(x))[w]+o(\|w\|^2)
$$
on feasible increments, with a uniform small remainder. Take $B$ coercive off a finite kernel, $S_\mu$ compact and $G(x)$ compact as in §10. For fixed $(x,\zeta)$ define
$$
 D_t(v)=2[J(x+tv)-J(x)-t\langle\zeta,v\rangle]/t^2,\qquad
 P_{x,\zeta}(v)=\inf_{t_j\downarrow0,\ v_j\rightharpoonup v}
 \liminf_j\{D_{t_j}(v_j)+B[v_j-v]\}.
$$
Both are nonnegative and the latter is positively two-homogeneous by rescaling $t$. Include infinite values. The weak relaxation retains the bending cost of corrections. It uses no connector measure at fixed $(x,\zeta)$.

### 12.1. Exact second-order criterion and inverse budget

Absence of a negative second-order sequence, meaning
$\liminf_{w\to0,w\ne0}2[\Pi(x+w)-\Pi(x)]/\|w\|^2\ge0$, is equivalent to
$$
 \boxed{(B+S_\mu-sG(x))[v]+P_{x,\zeta}(v)\ge0\quad(v\in V).}\tag{G21}
$$
A negative normalized sequence has a weakly converging subsequence of unit directions. Split the bending norm at the weak limit, and use compactness of the other terms. This violates G21. Conversely a violation gives a bounded weakly convergent sequence with strictly negative scaled energy along a subsequence. Its limit cannot be zero, and dividing by its squared norms preserves a strict negative bound. If the inequality is strict for every nonzero $v$ there is uniform quadratic growth: any sequence failing growth would have a zero weak limit by the same argument, contradicting the elastic gap and finite kernel on unit directions. At equality still higher orders may decide nonlinear stability.

For a fixed equilibrium pair use $H_x(p)=\sum_j|C_p v_j|^2+L_px\cdot L_p z$ and
$$
 D_{x,\zeta}=\sum_j(sG(x)[v_j]-B[v_j]-P_{x,\zeta}(v_j))
 +(b-\zeta-Ax)z .
$$
The exact inverse cost for G21 is
$$
 \boxed{\inf_{x,\ \zeta\in\partial J(x)}
 \sup_{\max_p H_x(p)\le1}D_{x,\zeta}.}\tag{G22}
$$
Use finite lists of finite-price directions and an unrestricted equilibrium adjoint $z$. At a fixed pair all constraints are linear in the common measure. Compact finite-intersection separation as in G11 gives G22, with no exchange of the two optimizations. For prescribed pressure or a prescribed load path restrict the outer pairs accordingly. This is a variational identity, not a universal elementary contact solver. When $J$ is a polyhedral indicator with finitely many gaps, bounded $D_t$ forces the tangent inequalities and annihilation of $\zeta$ in the limit. Each such direction itself stays feasible for small $t$ with zero price. This recovers §10.3.

### 12.2. A closed bending correction on a moving line of contact

Take a periodic strip with transverse coordinate $y$ containing zero in its interior. Write the incremental normal gap as $h(v)\in H^2$ with a bounded linear map to that space. Assume a bounded right inverse there, or a right inverse for functions localized near the line. Suppose the initial gap at the tested equilibrium is continuous, strictly positive away from the line on the closed strip, and
$$
 g_0(x_1,y)=\tfrac12 a(x_1)y^2+o(y^2),\qquad
 a\ge a_*>0
$$
uniformly, with continuous periodic $a$. Use the indicator of $g_0+h(w)\ge0$ and normal reaction $\langle\zeta,v\rangle=-\int p(x_1)h(v)(x_1,0)\,dx_1$ with $p\in L^\infty$, $p\ge p_*>0$. The pressure is a line measure, not an area preload. Then
$$
 \boxed{
 P_{x,\zeta}(v)=
 \begin{cases}
 \displaystyle\int\frac{p(x_1)}{a(x_1)}
 |\partial_y h(v)(x_1,0)|^2 dx_1,& h(v)|_{y=0}=0,\\
 +\infty,&\text{otherwise}.
 \end{cases}} \tag{G23}
$$
The slope is a line trace in $H^{1/2}$, never a point slope. This is a positive effective rotational restraint created by motion of the contact line. Its contribution has units of work since $a$ is inverse length, $p$ is force per length and slope is dimensionless.

**Lower estimate.** For any finite-price sequence put $h_j=h(v_j)$. Uniform convergence after extraction and feasibility force a nonnegative line trace. Bounded $2\int p h_j(\cdot,0)/t_j$ makes the limiting trace zero. Test nonpenetration at $y=t_j d(x_1)$ for an arbitrary bounded measurable $d$. In $L^1(dx_1)$,
$$
 h_j(\cdot,t_jd)=h_j(\cdot,0)+t_j d\,\partial_y h_j(\cdot,0)+O(t_j^{3/2}).
$$
This follows by the one-dimensional integral remainder and the uniform $L^2$ bound on second transverse derivatives. Divide the gap inequality by $t_j^2$, integrate against $2p$, and use weak convergence of slope traces. The price is at least $\int p(-2d\,\partial_y h-a d^2)$. Truncating $d=-\partial_y h/a$ proves the lower estimate.

**Recovery.** First use smooth gap directions with zero trace, writing $b_1=\partial_y h(\cdot,0)$. Choose a smooth function $c>b_1^2/(2a)$ uniformly as close to this continuous threshold as desired. Add $t c(x_1)\chi(y)$ to the direction by the right inverse, with a smooth cutoff equal to one near the line. The new gap is nonnegative for small $t$. Indeed for bounded $y/t$ divide by $t^2$ and use the strictly positive quadratic $a(y/t)^2/2+b_1(y/t)+c$. For larger $|y|/t$ near the line the quadratic gap dominates the linear term, and elsewhere the original gap has a positive minimum. The bending price of the correction vanishes and the reaction price tends to $2\int pc$. General zero-trace directions follow by strong $H^2$ approximation near the line. For example mollify, then subtract the smoothed line value by a bounded trace lift $H^{3/2}\to H^2$ preserving smooth data. In Fourier mode $n$ use a compactly supported smooth bump $\chi((1+|n|)y)$ equal to one at zero, with norm squared bounded by $C(1+|n|)^3$. Localize the difference before using the assumed right inverse. A diagonal choice proves G23. For finitely many separated lines with independent local lifts, prices add by disjoint cutoffs and the same lower tests.

For constant $a,b_1$ the minimum of $ay^2/2+t b_1 y$ is $-t^2 b_1^2/(2a)$ at $y=-t b_1/a$. Thus the uncorrected critical-cone test would miss exactly $p b_1^2/a$ per unit length in the second variation. With fixed line data, G23 is a compact quadratic form on the closed zero-gap subspace by compactness of the slope trace into $L^2$. It can be added to $B$ for the bilateral analysis there. If the line moves with design, it must be recomputed at each outer state.

### 12.3. Convex slip with a prescribed shear threshold

Let the friction contribution to $J$ be $\int \tau_f |s_0+Tw|$ in incremental coordinates, where $T$ is a compact linear tangential map into vector $L^2$ on a finite interface, $\tau_f\ge0$ is bounded, and $s_0$ is the current relative slip increment from fixed history. Use a subgradient $\xi_f$ equal to $\tau_f e$ on the sliding set $S$, $e=s_0/|s_0|$, and $|\xi_f|\le\tau_f$ on its complement $Z$. Include $T^*\xi_f$ in $\zeta$. Assume $|s_0|\ge c>0$ on $S$. For slip alone the price is
$$
 \boxed{P_f(v)=\int_S\frac{\tau_f}{|s_0|}
 (|Tv|^2-(e\cdot Tv)^2),\quad
 \tau_f|Tv|=\xi_f\cdot Tv\ \text{a.e. on }Z.}\tag{G24}
$$
A violation of the equality costs infinity. On $Z$ the price integrand is exactly twice the nonnegative difference divided by $t$. Strong convergence of the slips forces the condition. On $S$ the second derivative of the Euclidean norm gives the displayed projection. For weakly convergent directions the slips converge strongly in $L^2$ and almost everywhere along a subsequence. Fatou gives the lower bound. Constant directions recover it by dominated convergence using $0\le |s_0+y|-|s_0|-e\cdot y\le 4|y|^2/|s_0|$, from Taylor inside the half-radius ball and the triangle inequality outside.

With G23 the lower prices always add. Equality follows if the normal corrections and smoothing lifts used in G23 leave $T$ unchanged on $Z$, or if $Z$ is null. Otherwise use the joint G21 price since independent recoveries need not be compatible. This treats a Tresca-type convex incremental potential at a prescribed threshold. It does not freeze a varying unknown Coulomb limit inside a purported conservative Hessian.

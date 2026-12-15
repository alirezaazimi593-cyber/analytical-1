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

## 13. A sharp rigid-limit theorem for one-sided modes

Return to prescribed stress and G1 with a closed **convex** cone $H$, $0<d<\infty$. No rigid mode need belong to the lineality. Use
$$
 Q=B-dG,\qquad X=\bigcap_p\ker C_p,\qquad
 \mathcal R=\{u\in H\cap X:Q[u]=0,\ G[u]=1\}.
$$
This set is nonempty and compact by §1 and convergence of bending energy. The sign convention is $a_-=\max(-a,0)$. Define the one-sided price
$$
 \boxed{\Gamma_-=\min_{\eta\ge0}\{\eta(P):
 S_\eta[v]\ge (Q(u,v)_-)^2\quad
 \text{for all }u\in\mathcal R,\ v\in H\}.} \tag{G25}
$$
Use infinity for infeasibility. In particular, the reaction is tested only on accessible directions, only its destabilizing sign is charged, and one installation must dominate all the rigid minimizers.

### 13.1. General lower bound and endpoint obstruction

For $\delta>0$ put $Q_\delta=Q+\delta G$ in this section. A feasible design $\mu$ at $d-\delta$ must obey
$$
 S_{\delta\mu}[v]\ge (Q_\delta(u,v)_-)^2-\delta Q_\delta[v]
 \quad(u\in\mathcal R,\ v\in H). \tag{G26}
$$
Indeed minimize on $a u+v$ for $a\ge0$. The quadratic coefficient is $\delta$ and the spring cross term vanishes. Hence $\liminf_{\delta\downarrow0}\delta K(d-\delta)\ge\Gamma_-$ by compactness of bounded rescaled measures. If $\Gamma_-=\infty$, the scaled price diverges. At the endpoint even one negative cross term rules out a finite design. The separation proof of G2 gives
$$
 \Gamma_-=\sup\left\{\sum_j (Q(u_j,v_j)_-)^2:
 u_j\in\mathcal R,\ v_j\in H,\ \max_p\sum_j|C_pv_j|^2\le1\right\}
$$
over finite lists. Under G16 both signs of each rigid combination are allowed and projection off the rigid span preserves feasibility, so maximizing over $u$ gives exactly the squared reaction norm in G16.

A useful sufficient hypothesis for a matching upper bound is the following pair of estimates, with $\|Cv\|$ the Euclidean norm of a finite port stack.

1. Every $w\in H$ splits as $x+v$ with $x\in H\cap X$, $v\in H$ and $\|v\|\le c\|Cw\|$.
2. Every $x\in H\cap X$ has $z\in H\cap X$ with $Q[z]=0$ and $\|x-z\|\le c\sqrt{Q[x]}$. The choice $z=0$ is allowed.

We prove both below for every finite family of homogeneous linear contact constraints, including dependent constraints and unrestricted directions. They are not postulated for a continuum obstacle.

### 13.2. Finite contact constraints give both estimates

Take $H=\{w:\ell_i w\ge0,\ i=1,\ldots,n\}$ with bounded linear functionals and a finite catalogue of $m$ finite-dimensional ports. Equalities can be imposed by opposite pairs. Use a fixed coercive Hilbert metric. For the first estimate project onto the span of all scalar contact and port representers. The orthogonal remainder is in $X$ and in the lineality. Subdivide the projected polyhedral cone by the signs of each scalar coordinate of $Cw$. Each resulting polyhedral cone has finitely many generators, including both signs for a basis of any lineality. For example split off the lineality, intersect the pointed part with a strictly positive linear functional at height one and take the vertices of that bounded section. A strictly positive functional is obtained by summing its defining inequalities on the pointed part. In a nonnegative generator representation assign to $v$ exactly the generators with nonzero observation. Their weighted observation one-norms add without cancellation within the orthant. Thus $\|v\|\le\max_g(\|g\|/\|Cg\|_1)\|Cw\|_1$ over the finitely many visible generators. Everything else belongs to $H\cap X$. This also works for a zero-dimensional image.

For the second estimate let $F=X\cap\bigcap\ker\ell_i$. The form $Q|_F$ is nonnegative with finite kernel and a coercive complementary block $T$ by G1 compactness. Decompose $X$ into this coercive block and a finite-dimensional complement containing the kernel. Eliminate the coercive coordinate by completing its square as in G6. Contact depends only on the remaining coordinate $y$ since variations in $F$ are free. In bounded invertible coordinates the problem on $H\cap X$ now has form
$$
 Q[x]=T[f]+M[y],\qquad y\in P_0,
$$
where $P_0$ is a finite polyhedral cone and $M$ is nonnegative there. We give details of the error bound for this last form to avoid assuming a smooth isolated rigid mode.

Write $y=\sum b_i g_i$ in fixed generators of $P_0$, $b_i\ge0$. Whenever the current positive support admits a nonzero nonnegative coefficient vector $c$ supported there with $M[\sum c_i g_i]=0$, subtract the largest multiple of $c$ leaving the coefficients nonnegative. Fix one such $c$ in advance for each eligible support. Each step deletes at least one index. Thus
$$
 y=y_0+\sum_j a_j z_j,\quad a_j\ge0,\quad M[z_j]=0,
$$
with $z_j$ from a fixed finite list of feasible zeros. A generator combination giving the zero vector causes no problem. On the remaining support the form in coefficient space is strictly positive on the compact nonnegative unit sphere, so $\|y_0\|\le C\sqrt{M[y_0]}$ uniformly over the finitely many supports. For any feasible zero $z$, $M(z,w)\ge0$ on $P_0$ by testing $z+t w$ at small positive $t$. Consequently $M[y_0]\le M[y]$ and $2a_i a_j M(z_i,z_j)\le M[y]$ for each pair. Delete the smaller coefficient in every pair with strictly positive pairing, taking the union of deletions. Every deleted coefficient is at most $C\sqrt{M[y]}$ since the list is finite. The remaining sum has zero form, with pairwise zero cross terms. This proves the second estimate by taking $f=0$ for the approximating zero and undoing the bounded coordinate change. If $Q[z]=0$ and $z\ne0$ then $G[z]>0$ by the common-kernel hypothesis.

### 13.3. Sharp price, exact endpoint criterion and inverse load

For either the two estimates above or their proved polyhedral case,
$$
 \boxed{\begin{gathered}
 K(d-\delta)=\Gamma_-/\delta+O(1),\\
 K(d)<\infty\quad\Longleftrightarrow\quad
 Q(u,v)\ge0\quad(u\in\mathcal R,\ v\in H)
 \quad\Longleftrightarrow\quad\Gamma_-=0 .
 \end{gathered}} \tag{G27}
$$
First, for $u\in\mathcal R$, $Q(u,x)\ge0$ for $x\in H\cap X$ by the one-sided test. The first splitting estimate and compactness of $\mathcal R$ now give $Q(u,w)_-\le C\|Cw\|$, so a finite uniform purchase is feasible in G25. The minimum is attained.

For a bounded-error lower bound, apply G26 to the visible remainder $v$ of any $w$. Since $Q(u,w)_-\le Q(u,v)_-$ and $\|v\|\le c\|Cw\|$, the change from $Q_\delta$ to $Q$ in the squared negative part and the final term in G26 together cost at most $C\delta\|Cw\|^2$. Adding $C\delta$ on every port to $\delta\mu$ therefore makes G25 feasible. This yields $K\ge\Gamma_-/\delta-mC$.

For the converse use $w=x+v$ as above, write $x=z+b$ by the second estimate and let $t=\sqrt{G[z]}$, $l=\|Cw\|$, $a=\sqrt{Q[x]}$. Then $\|b+v\|\le C(a+l)$ and $\|z\|\le Ct$. For a minimizing $\eta$ in G25 put $s=\sqrt{S_\eta[v]}=O(l)$. Boundedness of the forms gives
$$
 Q_\delta[w]\ge a^2-2ts-C(al+l^2)+\delta t^2-C\delta t(a+l).
$$
Here $Q(x,v)=Q(z,v)+Q(b,v)$ and the entire $Q[x]$ was retained. Absorb the $a$ terms by completing a square. For small $\delta$ this leaves
$$
 \delta(1-C_1\delta)t^2-2t(s+C_1\delta l)-C_1 l^2
 \ \ge\ -s^2/\delta-C_2 l^2
$$
using $s=O(l)$. Thus $\eta/\delta$ plus a fixed strength on each port suffices, proving G27. If $\Gamma_-=0$, use the same fixed purchase and pass to $\delta=0$. Necessity was proved in §13.1. These estimates use a fixed dictionary and fixed contact constraints before taking the limit.

For positive price the best load at budget $K$ satisfies $d-\Gamma_-/K+O(K^{-2})$ by inversion. Every limit of optimal rescaled purchases $\delta\mu_\delta$ solves G25. Uniqueness of the limiting allocation requires a unique optimizer there. With a finite catalogue and a count cap, apply the result to each permitted subset satisfying the kernel hypothesis, keeping the largest ceiling and then the smallest coefficient among ties. The cone need not contain either sign of a rigid mode jointly with its opposite.

### 13.4. Finite algebraic evaluation with the entire elastic complement

The coefficient has a finite reduction. On $F$ of §13.2 eliminate just the coercive part at $d$ on all of $V$, keeping the finite kernel, contacts and observed coordinates. Call the remaining quadratic form $M$, the remaining cone $P$ and the lift at zero eliminated coordinate $J$. All contacts and all port maps depend only on the retained coordinates. Every rigid zero has eliminated coordinate zero. Its pairing with any discarded coordinate vanishes by the square decomposition. Thus G25 is the minimum of $\sum k_i$ over $k_i\ge0$ subject to
$$
 \sum_i k_i |C_i Jv|^2\ge (M(u,v)_-)^2,\quad
 u,v\in P,\quad CJu=0,\quad M[u]=0,\quad G[Ju]=1 . \tag{G28}
$$
The last three equations restrict only $u$. This finite quantified polynomial system can be tested by real quantifier elimination for algebraic reduced entries. For a general field model the entries still require the complementary inverse (G6 series) and the rigid spectral input. At any other target, apply the same reduction if $Q_s|_F\ge0$. A negative direction on $F$ rules out the target. The residual matrix must be nonnegative on $P$, which can also be checked by the finite face procedure: intersect each face span with the unit sphere and retain eigenvectors lying in that face. A negative minimum on the cone is stationary in the relative interior of its minimal face, so this test is exact, including repeated eigenvalues.

**Independent contact example.** Let $H=\mathbb R_+^3$, $G[x,y,z]=x^2$,
$$
 B=d x^2-2a xy+2b xz+c y^2+e z^2,\qquad C_1=y,\ C_2=z
$$
with $a,b,c,e>0$ and $d>a^2/c+b^2/e$. The rigid normalized field is $(1,0,0)$ with no negative counterpart. The reaction on the cone is $-ay+bz$, so $\Gamma_-=a^2$ and $K(d-\delta)=(a^2/\delta-c)_+$ exactly by eliminating $y,z\ge0$. Allowing both signs gives $(a+b)^2$ for the bilateral leading coefficient. Reversing the sign of the $xy$ term makes the endpoint attainable without purchase in the cone despite a nonzero bilateral reaction.

### 13.5. Convergent correction through changes of contact face

The bounded remainder in G27 has a limit for every fixed finite polyhedral problem above. For sufficiently small $\delta>0$ and some positive integer $n$,
$$
 K(d-\delta)=\Gamma_-/\delta+c_0+\sum_{j\ge1}c_j\delta^{j/n}. \tag{G29}
$$
Use G17 on $0\le s\le d$ with prescribed $G$, adding all contact representers to the retained finite space. Eliminated fields have zero contact and observation. The reduced cone is fixed and polyhedral, the reduced matrix $M_s$ analytic across the closed interval. For $p_i=\delta k_i$ require the form of $\delta M_{d-\delta}+\sum p_i H_i$ to be nonnegative on the unit section of that cone, where $H_i$ are the retained port Gram matrices. By G27 restrict the $p_i$ to a common compact box. This is a restricted analytic formula with a finite-dimensional universal quantifier, even if several faces become critical. The minimum of $\sum p_i$ and one lexicographic minimizing vector are definable as in G18. The one-variable Puiseux theorem cited there gives a convergent series for $\delta K$. Since $\delta K=\Gamma_-+O(\delta)$, every term strictly between exponents zero and one vanishes. Division proves G29. If $\Gamma_->0$, the best load is $d-\Gamma_-/K-\Gamma_-c_0/K^2+o(K^{-2})$. If $\Gamma_-=0$, $c_0=K(d)$ by G2.

One may compute $c_0$ by the limit of $K(d-\delta_j)-\Gamma_-/\delta_j$ with $\delta_j=d\,2^{-j}$ using G28 and the finite cone test. This supplies no uniform denominator or certified stopping time. For finitely many subsets with the same best ceiling compare the leading price, then the constant, then the first differing Puiseux coefficient on a common fractional scale. Analyticity gives eventual identity if all coefficients agree. Thus finitely many candidate subsets cannot have infinitely many strict optimality exchanges accumulating at this ceiling.

## 14. An exact rate criterion for arbitrary closed cones

In the original setting of G1, $0<d<\infty$, let $s(t)$ be the best load at budget at most $t$. Use finite lists from G2, including arbitrary lengths, and let
$$
 D(r)=\sup\{d-b_U:g_U=1,\ \max_P h_U\le r\},\qquad r\ge0.
$$
This is the largest loss of rigid stress compatible with a given budget of squared observations in normalized tests. The normalization and the maximum apply to the whole list. Optimizing directions separately would generally change the answer. A rigid trial gives $D\ge0,D(0)=0$. Concavity follows by concatenating two scaled lists, and $D$ is nondecreasing and bounded above by $d$. One has
$$
 \boxed{\begin{aligned}
 d-s(t)&=\sup_{r\ge0}(D(r)-tr),\\
 D(r)&=\inf_{t\ge0}\{d-s(t)+tr\},\\
 K(d-\delta)&=\sup_{r>0}(D(r)-\delta)_+/r .
 \end{aligned}}\tag{G30}
$$
The first equality follows from the direct formula of §2. Since $s(t)\to d$, its upper bound on $D(r)$ gives continuity at zero. A finite supporting slope of the concave graph at every $r>0$ is nonnegative, giving the second identity there and the limit at zero. The third follows by testing the first inequality against $\delta$. In particular $K(d)=D'_+(0)$ with infinite slope permitted.

For any $p>0$ and $C>0$ one has the **two-way** rule
$$
 \boxed{ K(d-\delta)\sim C\delta^{-p}
 \quad\Longleftrightarrow\quad
 D(r)\sim(p+1)(C/p^p)^{1/(p+1)}r^{1/(p+1)}. }\tag{G31}
$$
In the forward direction invert the monotone budget by squeezing between prices $(C\pm\epsilon)\delta^{-p}$. Minimize the resulting bounds $((C\pm\epsilon)/t)^{1/p}+tr$ at large $t$ in G30. Bounded $t$ cannot minimize as $r\downarrow0$ since the endpoint is unattained. Conversely with $D\sim A r^\alpha$, $0<\alpha<1$, the third formula gives $K\sim\alpha A^{1/\alpha}(1-\alpha)^{(1-\alpha)/\alpha}\delta^{-(1-\alpha)/\alpha}$ by optimizing power bounds at $r^\alpha=\delta/[(1-\alpha)(A\pm\epsilon)]$. The portion away from zero contributes only a bounded amount. These arguments do not differentiate a remainder. A fixed power is not required for G30.

### 14.1. A continuous contact set with one port and a nonclassical exponent

Even finite-dimensional elastic fields and a single purchased observation can violate the conclusion of G27 if there are infinitely many normal inequalities. Let $w=(a,b,c)$,
$$
 H=\{c+a|y|^m-b y\ge0\quad(-1\le y\le1)\},\quad
 Cw=c,\quad G[w]=a^2,\quad
 B[w]=d a^2-2ab+b^2+e c^2,\qquad d>1,\quad e>0 .
$$
Use $m>1$. These are homogeneous linear inequalities in the coordinates. If interpreted as an $H^2$ strip gap independent of the longitudinal coordinate take $m>3/2$. This is a reduced mechanical example, not the full staggered plate problem. At $c=0$ only $a\ge0,b=0$ are possible, so the ceiling is $d$. At $a=-1$, $c\ge1+|b|$ by the endpoints, so the negative branch is stable at all sufficiently high prices. At $a=1$ it suffices to consider $b\ge0$ by reflection. The least feasible opening is
$$
 c(b)=\max_{0\le y\le1}(b y-y^m)
 =\begin{cases} A_m b^\gamma,&0\le b\le m,\\ b-1,&b\ge m,\end{cases}
\quad \gamma=m/(m-1),\quad A_m=(m-1)m^{-\gamma}.
$$
The needed total quadratic coefficient $e+k$ is the supremum of $(2b-b^2-\delta)_+/c(b)^2$. On $b\ge m$ it is bounded. On $0<b<m$ the maximum for small $\delta$ is at the smaller root of
$(\gamma-1)b^2-(2\gamma-1)b+\gamma\delta=0$, since the larger root tends to $m+1$. Consequently
$$
 \boxed{K(d-\delta)\sim
 A_m^{-2}\frac{(2\gamma-1)^{2\gamma-1}}{\gamma^{2\gamma}}
 \delta^{-(2\gamma-1)},\qquad 2\gamma-1=\frac{m+1}{m-1}.}\tag{G32}
$$
For $m=2$ this gives $27\delta^{-3}$. The rigid field is one-sided. The ratios $b/c(b)$ diverge, so the first splitting estimate of §13.1 fails and G25 is infinite. The order here is generated by the continuous contact geometry alone.

### 14.2. What is lost by sampling contact?

Sample the same inequalities at $y=jh$, $|j|\le n$, $h=1/n$, including zero. For $a=1,c=0$ one now has $|b|\le h^{m-1}$, so the sampled ceiling is exactly
$$
 d_h=d-2h^{m-1}+h^{2m-2}.
$$
For $n>1$ at this ceiling a finite price cannot suppress the one-sided negative derivative in $b$ by quadratic opening work. In fact $c_h(b)=\max_{0\le j\le n}(b jh-(jh)^m)$ equals $h(b-h^{m-1})$ just to the right of $h^{m-1}$. At fixed $h$ the divergence as the load approaches $d_h$ from below is $(1-h^{m-1})^2/[h^2(d_h-s)]$ by maximizing the resulting quadratic ratio, with bounded contribution farther away. The inverse first power is thus an artifact of keeping the sample set fixed.

More precisely, let $h/\delta^{1/(m-1)}\to\lambda$ as $\delta\downarrow0$. If $2\lambda^{m-1}>1$ the target is eventually impossible. For $0<2\lambda^{m-1}<1$,
$$
 \lim \delta^{2\gamma-1} K_h(d-\delta)=
 \sup_{t>1/2}\frac{2t-1}
 {[\max_{j\ge0}(tj\lambda-(j\lambda)^m)]^2}. \tag{G33}
$$
At $\lambda=0$ replace the denominator's maximum by $A_m t^\gamma$, recovering G32. For the proof put $b=\delta t$. On compact $t$ intervals the scaled opening converges uniformly by finite maximization for positive $\lambda$ and ordinary mesh convergence for zero. The denominator is bounded away from zero at $t=1/2$ under the strict screen. For large $t$ and $b\le m$ round the continuous maximizer down to a grid point. Its ratio to the optimal location is at least $1/2$ once $t$ is sufficiently large, giving $c_h(b)\ge c_m b^\gamma$ with a fixed positive constant. The scaled tail is therefore $O(t^{1-2\gamma})$ and $b\ge m$ is harmless by the endpoint. This proves the limit. For positive $\lambda$ the coefficient is evaluated by checking the endpoints of the linear pieces and stationary points of a linear numerator divided by an affine square. The tail estimate gives a stopping bound.

At $2\lambda^{m-1}=1$ the scaled price diverges, with infeasible costs counted as infinity. For fixed $t>1/2$ near $1/2$ the limiting maximum is $\lambda(t-1/2)$ and the ratio becomes unbounded as $t\downarrow1/2$. The actual feasibility at each finite stage is decided by $d_h$ and its endpoint obstruction. Thus even for a single connector the order of contact refinement and the rigid limit matters.

### 14.3. When a finite contact check is already exact

For $0<\delta$ sufficiently small let $b_\delta$ be the smaller root in §14.1, $y_\delta=(b_\delta/m)^{1/(m-1)}$ and $s=d-\delta$. For a uniform mesh including both endpoints and zero,
$$
 \boxed{K_h(s)=K(s)\quad\Longleftrightarrow\quad
 y_\delta\in h\mathbb Z .}\tag{G34}
$$
Necessity follows by testing $b_\delta$: the maximizer defining the opening is unique, so missing it makes the denominator strictly smaller or zero while the numerator is positive. For sufficiency put $T=e+K(s)$. The quadratic
$$
 2b-b^2-\delta-T(b y_\delta-y_\delta^m)^2
$$
is strictly concave and has zero value and derivative at $b_\delta$ by the continuous optimality equation. Also $2b-b^2-\delta\le0$ whenever $b\le y_\delta^{m-1}$ for small $\delta$, since $y_\delta^{m-1}=b_\delta/m\sim\delta/(m+1)$. Thus the single contact inequality at $y_\delta$ suffices on the positive branch. Zero and both endpoints keep the other branches harmless as above. In fact **four** contact checks at $-1,0,y_\delta,1$ suffice for the exact price, however close to the ceiling, if locations can depend on the target. This is an exact reduction of the contact constraints of this example, not a prescription of four springs.

The same argument determines when G33 equals the continuum coefficient. For positive feasible $\lambda$ put $Y_*=(m+1)^{-1/(m-1)}$. Equality holds precisely when $Y_*/\lambda$ is a positive integer. Necessity uses the unique continuum maximizer at $t=m/(m+1)$ and its unique supporting location $Y_*$. For sufficiency the single denominator term $(tY_*-Y_*^m)^2$ is positive for $t>1/2$ and its ratio is maximized at that same $t$. Thus a nonzero scaled spacing need not introduce any leading penalty, but an arbitrary one generally does.

## 15. Exact spectral coverage for moving or sampled homogeneous contact

Use §1 at a fixed target with a fixed purchased form $S_\mu$. Allow any number of components and bounded vector ports. Contact now means $A_z u\ge0$ with scalar norm-continuous traces on a compact index set $Z$. Assume a strict opening $A_z e\ge1$ for the continuum argument. Finite lists will not need it. Remove only common gauges. Split the *purchased* form $B+S_\mu-sG$ spectrally as
$$
 -|a|^2+Q_+[w],\qquad u=Ua+v+w,\quad v\in V_0,\ w\in V_+ .
$$
Here $U$ scales the negative eigenvectors to work $-1$, $V_0$ is the entire kernel and $Q_+$ is coercive on the positive subspace. Both nonpositive blocks are finite by the gap off the bending kernel and compactness of $G$. Equivalently when springs and checks are finite one may instead use the free splitting described below. Write $A^*\omega=\int A_z^*d\omega$.

Define the convex set in the $p$ negative coordinates
$$
 \mathcal R_Z=\{-U^*A^*\omega:\ \omega\ge0,\
 A^*\omega|_{V_0}=0,\quad
 \|A^*\omega|_{V_+}\|_{Q_+^{-1}}\le1\}.
$$
With $\mathbb B_p$ the Euclidean unit ball, the exact criterion is
$$
 \boxed{B+S_\mu-sG\ge0\ \text{on the checked cone}
       \iff \mathbb B_p\subseteq\mathcal R_Z.}\tag{G35}
$$
It handles active zero modes without discarding their contact work. Under strict opening the set is closed since bounded images and bounded positive dual norm imply bounded mass by testing $e$. The zero-dimensional case is automatic.

For the proof define the least complementary norm at fixed $a$ by
$$
 f(a)=\inf\{\sqrt{Q_+[w]}:\ A(Ua+v+w)\ge0,\ v\in V_0\}.
$$
The support function of $\mathcal R_Z$ is the lower semicontinuous envelope of $f$. To see this, consider the closed cone
$$
 \mathcal D=\{(-U^* A^*\omega,\tau):
 \omega\ge0,\ A^*\omega|_{V_0}=0,\
 \|A^*\omega|_{V_+}\|_{Q_+^{-1}}\le\tau\}.
$$
Its polar tests $(a,-t)$, $t\ge0$, say exactly that
$-\omega(AUa)\le t\|A^*\omega|_{V_+}\|$ for every positive $\omega$ annihilating $V_0$. This means $-AUa$ lies in the **closure** of $A(V_0)+A(\{w:\sqrt{Q_+[w]}\le t\})-C(Z)_+$ by linear separation. Indeed those are precisely the functionals with finite support function on this sum. Uniform errors can be repaired by adding vanishing multiples of $e$ to the full field. Hence if $t<|a|$ a genuinely negative feasible field exists, even if the repaired negative coordinates move slightly. Conversely such a field gives this polar inequality at $t<|a|$. Bipolarity proves G35. The same argument identifies the polar with the reflected closed epigraph of $f$, including limits of the norm bound by radial truncation of $w$. Scaling in $\mathcal D$ (and adding arbitrarily small positive $\tau$ when it is zero) gives
$$
 \sup_{y\in\mathcal R_Z}y\cdot a=\liminf_{a'\to a} f(a').\tag{G36}
$$
This closure avoids assuming that a slice of the continuous cone projects to a closed set.

### 15.1. A finite matrix at every trial load

For a finite list of checks and finite purchased ports use the **free** form $B-sG$ with negative coordinates $a$, kernel coordinates $v$ and positive part $H$. Stack the check traces and all purchased vector traces into $T$, and put
$$
 L=T|_+ H^{-1}(T|_+)^*,\qquad z=T(Ua+v)+y .
$$
Then the necessary and sufficient finite test is
$$
 \boxed{-|a|^2+y^TL^\dagger y+\sum_j k_j|z_j^{\rm port}|^2\ge0
 \quad\text{whenever }y\in\operatorname{ran}L,\ z^{\rm check}\ge0 .}\tag{G37}
$$
Indeed the minimum positive energy at prescribed positive-block trace $y$ is achieved by $H^{-1}(T|_+)^*L^\dagger y$. Zero trace directions only add energy. Include all free poles in $v$. Neither the positive opening hypothesis nor any inverse of a zero stiffness is needed. The entries of $L$ use the positive spectral Green sum on the complete components. Absolute convergence for two traces follows from Cauchy–Schwarz and bounded evaluation. G37 is a finite quadratic inequality on a polyhedral cone. For example intersect that cone in independent coordinates with each face of a unit sup-norm cube. Minimize the quadratic on every face of the resulting compact polytopes by testing the linear stationarity equations on its affine hull and checking feasibility. Singular stationary sets give a common quadratic value along each affine solution space. Include vertices. This gives an exact finite decision at specified Green entries even at a multiple crossing.

### 15.2. Why a single sharp count exponent cannot hold for arbitrary components

A family with arbitrary negative dimension gives explicit obstructions. In normalized coordinates $x\in\mathbb R^p$, $z\in\mathbb R$, take $G=|x|^2$, $B=b|x|^2+e z^2$, $b,e>0$, spring work $kz^2$ and contact $z\ge u\cdot x$ for every unit $u$. At $s>b+e$ continuous price is $s-b-e$. With optimally located $m$ checks the excess is
$$
 \boxed{(s-b)\tan^2\theta_{p,m},}\tag{G38}
$$
where $\theta_{p,m}$ is the least angular covering radius of $m$ points on the unit sphere in $p$ dimensions. The price is infinite at radius at least $\pi/2$. Indeed the smallest feasible squared opening at fixed direction is the squared positive part of the largest dot product. The worst direction proves the formula and compactness attains the best radius. For $p=1$ both signs suffice exactly. For $p=2$ the largest cyclic gap gives $\theta_{2,m}=\pi/m$, so the sharp coefficient is $(s-b)\pi^2$ at exponent two. For $p\ge2$ cap area is proportional to $\int_0^\theta\sin^{p-2}t\,dt$, comparable to $\theta^{p-1}$ at small angles. Covering gives the lower count bound and a maximal separated set gives the reverse bound by disjoint half caps. The exponent is $2/(p-1)$. For a prescribed radius the condition is a finite quantified polynomial test on dot products with unit vectors, yielding nested bounds on the optimal cosine by bisection.

These examples can be orthogonally summed with any coercive stable field block invisible to checks and ports. They show that the assumptions of §1 cannot give one universal contact count exponent. They do not identify a particular folded member with a spherical contact law. Moving prestress, frictional history and unbounded slope ports are outside G35–G38.

## 16. An incremental Coulomb history with pressure feedback

G21–G24 are energy statements. Actual sliding with an unknown normal reaction generally has a nonsymmetric tangent. Here we specify the loading convention and derive a separate full-field test for that problem. We also give a continuous-time case with an exact return law. A terminal stress tensor alone does not determine a frictional state.

### 16.1. Equilibrium at an arbitrary number of load steps

Use a real Hilbert space of the compatible fields in §10 with fixed supports and bounded normal and tangential maps $N,T$ at finitely many interfaces or patches. Each normal result is scalar, each tangential result a vector. Multiple points per interface and different vector dimensions are allowed. Use physical force-displacement pairing or fixed positive diagonal changes of units applied dually. For step $j$ write $x_j$ for displacement, $p_j$ for compressive normal reactions and $t_j$ for the **resisting** shear magnitudes with sign, so the friction force is $-T^*t_j$. Suppress $j$ on fixed operators. Given the previous state, take
$$
 \begin{aligned}
 0&=F_j(x_j;\mu)-N^*p_j+T^*t_j,\\
 g_j&=g^0_j+Nx_j,\qquad v_j=T(x_j-x_{j-1})-d_j,\\
 p_j&=[p_j-\alpha g_j]_+,\qquad
 t_{ji}=\Pi_{f_{ji}[p_{ji}]_+}(t_{ji}+\beta v_{ji}).
 \end{aligned}\tag{G39}
$$
Here $d_j$ is imposed incremental tangential travel, $\alpha,\beta>0$ convert length to force, $f_{ji}\ge0$ is the friction coefficient and $\Pi_R$ is projection onto the closed Euclidean ball of radius $R$. Normal projection is componentwise. At each step coefficients and maps are known or are evaluated consistently from an augmented state. Positive part in the radius defines the residual also off the solution set. The equations mean $g,p\ge0$, $gp=0$, $|t|\le fp$ and $t\cdot v=fp|v|$ at each patch. This follows immediately from radial projection, including $p=0$ and $v=0$. Thus dissipation is nonnegative. The update uses a net increment during a step. It does not identify an unresolved reversal within that step.

For $F_j=A_{j,\mu}x-b_j$ with coercive $A_{j,\mu}$ the **exact** condensed response is
$$
 \binom{g_j}{Tx_j}=\binom{g^0_j}{0}
 +D A_{j,\mu}^{-1} b_j+
 D A_{j,\mu}^{-1}D^*\binom{p_j}{-t_j},\qquad D=\binom NT .
$$
This eliminates the plate fields through the linear equilibrium equation. No minimization over friction forces has been used. Reconstruct $x_j$ by the same inverse. With finite installation blocks this inverse uses G13's finite correction, or the geometric series of G6 for bounded positive operators. Green reciprocity applies to the elastic compliance when the base tangent is symmetric. The subsequent friction update need not be reciprocal.

At fixed history one may prescribe a different compact geometric form at every step, for example the stress recovered from that step in §10. For an actual tangent test use the consistent derivative of $F_j$ at that equilibrium. A separately specified linearized buckling experiment with stress frozen at that state must be labelled as such. In neither case may one silently substitute the unconnected prestress.

### 16.2. Exact first-order isolation test, including stick and slip switches

Let $\mathcal F$ stack the three residuals in G39, with the last two written as left minus right, and make all previous-state dependence explicit. Assume the smooth equilibrium rows are Fréchet differentiable and their diagonal derivatives are isomorphisms plus compact operators, as for the gapped bending form with compact geometric work. Use a finite number of steps. The following margin is for local isolation of a **state and reaction history**, in fixed equivalent norms:
$$
 \boxed{\liminf_{\Delta\to0,\ \Delta\ne0}
 \frac{\|\mathcal F(X+\Delta)-\mathcal F(X)\|}{\|\Delta\|}>0
 \quad\Longleftrightarrow\quad
 \mathcal F'(X;Y)=0\ \Longrightarrow\ Y=0.}\tag{G40}
$$
It tests a first-order loss of this bound. It does not assert nonlinear bifurcation, dynamic stability, or the existence of a potential. If self-equilibrated reaction changes are possible, also report whether the null directions have nonzero displacement. For perturbation of the last step with the earlier history fixed, keep only the last residual and set previous increments to zero.

The derivative is explicit. Write $u,\pi,\theta$ for displacement, pressure and shear changes. The equilibrium row is $F'_j u-N^*\pi+T^*\theta$ plus any specified earlier-state derivatives. For the normal row subtract from $\pi$ the derivative of positive part at $p-\alpha g$ on $\pi-\alpha Nu$. This derivative acts as identity, zero or positive part according as the base argument is positive, negative or zero. For the tangential row subtract the following derivative from $\theta$. Put $z=t+\beta v$, $w=\theta+\beta T(u_j-u_{j-1})$, $R=f[p]_+$ and $r=f([\,\cdot\,]_+)'(p;\pi)$ for one patch. For $z\ne0$ write $e=z/|z|$. Then
$$
 \Pi'(z,R;w,r)=
 \begin{cases}
 w,&|z|<R,\\
 r e+(R/|z|)(I-ee^T)w,& |z|>R,\\
 w-e(e^T w-r)_+,&|z|=R>0,\\
 \Pi_r(w),&z=0,\ R=0 .
 \end{cases}\tag{G41}
$$
For a differentiable coefficient depending on a separate history variable include $[p]_+\,df$ in $r$. At zero radius use admissible one-sided directions. The formulas follow from $\min(1,R/|z|)z$ and homogeneity at the origin. The term $r e$ is the normal-to-shear feedback that would disappear on freezing the pressure. For continuously varying frames or gaps include their derivatives as well in both equilibrium and kinematic rows.

To prove G40, a nonzero null direction contradicts the bound by taking positive multiples. Conversely normalize a violating sequence to unit directions. Extract convergence of all finite reaction coordinates and weak convergence of the fields. The first equilibrium row makes the isomorphism applied to the first displacement direction converge strongly because its compact part converges strongly. Proceed in time order, including any continuous linear earlier-state terms. Thus the full directions converge strongly to a unit direction. Radial and positive-part projections are locally Lipschitz jointly in their arguments (use nonexpansiveness at fixed radius and the radius difference at fixed argument). Their displayed directional derivatives therefore pass to these converging directions. This gives a nonzero null direction and proves G40.

For a finite exact test at any specified pole, write an equilibrium derivative as $A_j$ and all forcing on its right as $b'_j$. Require $b'_j\perp\ker A_j^*$ and write $u_j=A_j^\dagger b'_j+e_j$, $e_j\in\ker A_j$. The range is closed and both kernels finite. Precondition by the isomorphism and use compactness to exclude unit approximate null vectors orthogonal to the kernel, and likewise for the adjoint. Restrict the inverse to the closed range. A geometric series on the positive $A_j^*A_j$ block there gives a convergent inverse on the complement. With the full history one may use the triangular block operator in one such reduction. The remaining unknowns are reaction coordinates and kernel coefficients. G41 and the condition that at least one coordinate or kernel coefficient is nonzero are finite algebraic tests at the indicated Green entries. If reactions are uniquely determined by displacements they need no separate interpretation. For an active-state interval with a fixed smooth sliding branch the resulting homogeneous equations are linear and the loss test reduces to a rank drop, with kernel compatibility retained. A symmetric inertia count in place of that rank test is unjustified.

### 16.3. Inverse design over paths

With fixed contact maps, suppose $F_j(x;\mu)=F_j^0(x)+\int L_{jp}^*L_{jp}x\,d\mu(p)$. Given a candidate trajectory satisfying the last two equations of G39, require the first equations at **all** steps with the same design. For an additional prescribed conservative test at any steps use quadratic demands $D_{ji}$ on lists of eligible directions $u_{ji}$ with purchased works $|C_{jp}u_{ji}|^2$ as in G22. Set
$$
 \begin{aligned}
 h(p)&=\sum_{j,i}|C_{jp}u_{ji}|^2+
 \sum_j L_{jp}x_j\cdot L_{jp}z_j,\\
 b_*&=\sum_{j,i}D_{ji}+
 \sum_j\langle N^*p_j-T^*t_j-F_j^0(x_j),z_j\rangle .
 \end{aligned}
$$
With unrestricted adjoints $z_j$, the minimum mass is
$$
 \boxed{\inf_{\text{eligible histories}}\ \sup_{\max h\le1} b_* .}\tag{G42}
$$
The symbol $p$ in $h$ is the installation location, distinct from the indexed pressures. This is G11's compact separation of all state equalities and work inequalities at once. It describes existence of a path satisfying the imposed history policy. It is not a worst-history statement when multiple paths are possible. If the imposed test is the nonconservative G40 itself, do **not** replace that test by a quadratic demand in G42.

For G40, a finite catalogue, linear coercive prestate and finitely many steps, the inverse problem also has a direct finite quantified form when the tangent Green entries and loading data are algebraic or supplied by finite polynomial relations. Use nonnegative purchases with sum $\le K$, G39 at every step, and exclude a nonzero solution of G40–G41 at each required test. For a robust specification quantify over **every** permitted history after requiring at least one. The tangential radial equations use an auxiliary nonnegative norm variable and its square, with the zero case separate. Existence and universal statements are then real polynomial formulas. Their one-variable projection in $K$ gives the infimum and distinguishes an open lower endpoint. For a whole stress interval quantify also over that interval when the input has the same finite description. This hypothesis does not hold automatically for an arbitrary analytic continuum Green operator. Without it the fixed-state pole and direction tests still hold. Norm-continuous state-dependent prestress alone gives no history-independent endpoint formula.

### 16.4. Exact continuous loading with coupled pressure and scalar slip

For one free normal and one tangential coordinate take the positive definite condensed compliance
$$
 \begin{pmatrix}a&b\\ b&c\end{pmatrix},\qquad
 g=n+ap-bt,\quad s=l+bp-ct,\quad
 a>f|b|,\quad f>0 .
$$
Here $n,l$ are the unconstrained normal gap and tangential position and $s$ is the actual slider position. Contact implies $p=(bt-n)/a$. If $n\ge0$ the bound $|t|\le fp$ forces $p=t=0$ and $s=l$. If $n<0$, the free solution is impossible and
$$
 t_-\le t\le t_+,\quad
 t_-=\frac{fn}{a+fb},\quad t_+=\frac{-fn}{a-fb},\qquad
 s=d-c_*t,\quad d=l-bn/a,\quad c_*=c-b^2/a>0 .
$$
The exact return for previous position $s_0$ is
$$
 \boxed{s=\operatorname{clip}(s_0,d-c_* t_+,d-c_* t_-),\qquad
 t=(d-s)/c_* .}\tag{G43}
$$
Below the interval the position must increase, hence $t=t_+$, and above it the position decreases, hence $t=t_-$. Inside, sticking is possible and unique. This proves the formula including endpoint ties. For $n\ge0$ use the singleton interval $[l,l]$ and the open-state forces above.

For absolutely continuous prescribed input let $[A(t),B(t)]$ denote these intervals, with time now the argument rather than a shear. Start at any consistent $s(0)$. The exact continuous solution for the rate law is
$$
 \boxed{s(t)=\max\left\{
 \min\left(s(0),\min_{[0,t]}B\right),
 \max_{0\le u\le t}\min\left(A(u),\min_{[u,t]}B\right)
 \right\}.}\tag{G44}
$$
Indeed finite composition of clips gives the same identity with mesh extrema by distributivity of min and max. Uniform continuity yields the limit, uniformly in the terminal time using truncated meshes. The change between two times is bounded by the sum of the variations of $A,B$ there by the discrete bound, giving absolute continuity. At any time with $s<B$, continuity leaves the upper wall inactive in a neighborhood, so the position is locally nondecreasing. Similarly $s>A$ gives locally nonincreasing motion. These are the scalar Coulomb rate conditions, with no rate restriction at a singleton. For two solutions, whenever $s_1>s_2$ one has $\dot s_1\le0\le\dot s_2$ a.e., proving uniqueness. Piecewise affine wall data need only endpoint clips on each affine segment by the same formula. For more general data uniform perturbations of the walls and initial position by at most $\epsilon$ perturb the solution by at most $\epsilon$ by G44. With a known time modulus this gives explicit enclosures. Dependence on design is through the actual compliance and free motion.

**History cannot be removed.** Take $a=c=f=1$, $b=1/2$, $n=-1$ and $s(0)=d(0)=0$. Then $t_-=-2/3$, $t_+=2$ and $c_*=3/4$. Keeping $d=0$ ends at $(s,t,p)=(0,0,1)$. Increasing $d$ to $9/5$ and returning to zero ends at $(3/10,-2/5,4/5)$ despite identical final applied data. In a separately specified scalar transverse test with positive elastic work $(1+k)w^2$ and compressive work $\sigma p w^2$, the two terminal critical stresses are $1+k$ and $5(1+k)/4$. Even a single patch therefore precludes a universal critical stress depending only on the terminal load and installation. This example uses a prescribed pressure-to-stress recovery, not a calibrated member.

The small-coupling restriction is substantive. For $a=1,b=2,c=5,f=1,n=1,l=0,s_0=-4$, the open solution has $s=0$. Another solution has $t=p=1$, $g=0$, $s=-3$ and positive sliding. The compliance is positive definite. Thus without a path-selection law even **one** finite step can be multivalued. No conservative universal potential or unique history can be inferred from positive elastic energy alone.


### 16.5. A continuum obstruction and a displacement-only test

The choice of multiplier norm matters in passing to continuum contact. Let $N:V\to L^2(S)$ be compact on a positive-area patch, with an active pressure bounded below by a positive constant, zero gap there, and strict sticking $fp-|t|\ge c>0$, $v=0$ there. Take bounded friction coefficient and no other dependence on this pressure in the equilibrium row except $-N^*p$. The history residual in G39 with the $L^2$ multiplier norm **cannot** have the G40 lower bound on this last step. Indeed take pressure perturbations supported in the patch, with $L^2$ norm $\epsilon_j\downarrow0$, equal to $\epsilon_j$ times a uniformly bounded orthonormal sequence (split a nonatomic patch repeatedly into equal halves and use the successive signs). The constitutive residual stays exactly zero. Compactness gives equilibrium residual $o(\epsilon_j)$. Even an injective $N^*$ need not supply the missing bound. This is not evidence of a displacement instability.

One way to obtain a valid continuum displacement test is to specify a compliant interface. For example replace normal complementarity by $p=k_n[-g]_+$ and let
$$
 t=\Pi_{fp}\big(t_{\rm old}+k_t v\big).
$$
Use bounded nonnegative coefficients, compact $N,T$ into the corresponding $L^2$ spaces, fixed previous data, and smooth equilibrium derivative an isomorphism plus compact. The current pressure and resisting shear are now outputs at each step. Then G40 holds for the displacement residual alone, using
$$
 \pi=k_n([\,\cdot\,]_+)'(-g;-Nu),\qquad
 \theta=\Pi'(t_{\rm old}+k_t v,fp;k_t Tu,f\pi).
$$
For finitely many coupled steps include the earlier variations of $t_{\rm old}$ and $v$. To prove it, the pointwise projection differences are bounded by a constant times the increments in vector and radius. For a fixed $L^2$ direction dominated convergence gives the directional formula, and strong changes of the direction pass by the same Lipschitz bound. On normalized weakly convergent displacement directions compactness makes all trace directions converge strongly. The constitutive differences divided by the perturbation size therefore converge strongly in $L^2$. Back substitution in the isomorphism forces strong convergence of the field directions as in G40. This proves the test even with moving stick and slip sets for this incremental law. It introduces normal compliance and tangential memory. No equivalence to hard continuum Coulomb contact or exchange of limits in stiffness and time step is presumed.

## 17. An exact count law at fixed negative dimension and fixed contact index space

The variation of dimension in G38 is unnecessary for disproving a universal rate. Consider $V=\mathbb R^2\oplus\ell^2$ with coordinates $(x,z,y)$, $G=x^2$, $B=b x^2+2z^2+\|y\|^2$ for $b>0$, and a single purchased spring $kz^2$. Take positive nonincreasing sequences $c_i\le1$ with $c_i\to0$ and $w_i$ with $\sum w_i\le1/2$. Put
$$
 a_i=1+c_i^2w_i,\quad \tau_i=c_i^2 w_i^2,\quad T_n=\sum_{i>n}\tau_i,\qquad
 s=b+3+T_0 .
$$
The compact contact dictionary consists of
$$
 z\ge-2x,\qquad z\ge x,\qquad z+c_i y_i\ge a_i x\quad(i=1,2,\ldots).
$$
The infinite list converges in operator norm to the second constraint. Unit opening in $z$ is strict. The purchased form has **one** negative coordinate at every $k\ge0$ and all other coordinates have a uniform gap. For every $m\ge2$ the exact prices are
$$
 \boxed{K=1,\qquad K_m^{\rm check}-K=T_{m-2}.}\tag{G45}
$$

For $x=1$ and $z\ge1$ the minimum positive cost for a chosen set $I$ of numbered checks is $(2+k)z^2+\sum_{i\in I}(a_i-z)_+^2/c_i^2$. It is increasing there since the negative derivative contribution is bounded by $2\sum w_i$. At $z=1$ the series is convergent. For $x=-1$, the first constraint already supplies at least eight units, exceeding $3+T_0$. Thus the full price and the upper bound with both unnumbered checks and the first $m-2$ numbered ones follow. Omitting $z\ge-2x$ permits the negative test $x=-1,z=y=0$. With both unnumbered checks the largest $m-2$ terms are optimal.

It remains to rule out omitting only the limit check $z\ge x$. With no numbered check this fails immediately. Otherwise let $j=\max I$, $n=|I|\le m-1$ and put $z=1-\tau_j$, $x=1$. Relative to $z=1$ the positive cost drops by
$$
 2\tau_j(2+k-\sum_{i\in I} w_i)
 -\tau_j^2(2+k+\sum_{i\in I}c_i^{-2})\ \ge\ \tau_j .
$$
Indeed $\tau_j\le1/4$ and $\tau_j\sum_{i\in I}c_i^{-2}\le n w_j^2\le1/4$. Hence the last selected constraint contributes at most what would be lost by deleting it while restoring the limit check. This proves the lower bound and G45.

For any $\gamma>1$ choose $a>0$, $b_1>1$ with $2a+2b_1=1+\gamma$, $c_i=i^{-a}$ and $w_i=C i^{-b_1}$ with $C$ small enough. Then $K_m-K\sim C^2 m^{-\gamma}/\gamma$ by integral comparison. The same topology and dimension admit geometric convergence with $c_i=2^{-i}, w_i=2^{-i-1}$, giving $T_n=16^{-n}/60$. A non-power law follows already from $w_i=C i^{-b_1}/\log(i+1)$. The equivalent gains the factor $1/\log^2 m$ by bounding the tail first on $[m,Rm]$ and then beyond $Rm$. Even a common power with an unspecified coefficient therefore cannot cover all G35 problems at a fixed negative dimension. The examples are spectral counterexamples. They do not assign these exponents to the reference physical sheets.

### 17.1. The leading constant for the spherical class

For completeness, let $d=p-1\ge1$ and let $n_d(t)$ be the least number of Euclidean unit balls covering a cube of side $t$ in $\mathbb R^d$. Centers may be clamped into the cube by projection. Define $q_d=\inf_{t>0}n_d(t)/t^d$. With $S_d=2\pi^{(d+1)/2}/\Gamma((d+1)/2)$ one has
$$
 \boxed{\lim_{m\to\infty}m^{2/d}(K_m-K)
 =(s-b)(S_d q_d)^{2/d},\qquad
 \frac{n_d(t)}{(t+2)^d}\le q_d\le\frac{n_d(t)}{t^d}.}\tag{G46}
$$
The upper ratio converges to $q_d$ by tiling a large cube with copies of any fixed cube and bounding the rounding factor by $\lceil T/t\rceil^d$. For the lower ratio average the count in a moving subcube of side $t$ enlarged by one in every direction inside a cube of side $T$. Every interior placement needs at least $n_d(t)$ centers in the enlarged window, and each center contributes volume at most $(t+2)^d$ in the integral over placements. Divide by $(T-t)^d$ and pass to infinity. Thus integer $t$ and quantified polynomial covering tests give explicit converging bounds, with $q_1=1/2$ recovering G38.

Here are details for transferring the cube constant. Partition the sphere into the radial projections of the faces of a centered cube, then subdivide each face into small cubes. On each slightly enlarged subchart use linear coordinates orthonormal for its metric at the center. For any $\epsilon>0$ sufficiently small subdivisions make the spherical distances lie between $1\pm\epsilon$ times coordinate distances there. For the upper bound integrate the derivative along the straight segment. For the lower bound compare the chord to the central derivative using its uniform variation. The area Jacobian lies between $(1\pm\epsilon)^d$. The coordinate regions are parallelepipeds. For the upper count cover each by finitely many small coordinate cubes of total volume arbitrarily close to its own, using unit-cube grid refinements scaled down. The boundaries have zero volume. For the lower count take a finite union of slightly shrunken interior cubes covering arbitrarily nearly the same volume, separated from one another and the chart boundaries. At sufficiently small angular radius $r$ no ball meets two of these separated cubes and each relevant center lies in its enlarged chart. Apply the Euclidean cube limit at coordinate radius $r/(1+\epsilon)$ above and $r/(1-\epsilon)$ below. Sum, close the volume gaps, and send $\epsilon$ to zero. The covering number is asymptotic to $S_d q_d r^{-d}$. Monotone inversion and $\tan r\sim r$ give G46. No conjectured optimal lattice covering is used.

## 18. Hard continuum Coulomb steps with measure reactions

The obstruction in §16.5 concerns a strong residual estimate. Existence and compactness admit a different argument. The following version allows pressure atoms, nonunique equilibria and arbitrary bounded friction. It applies to discrete times and to maps with **continuous traces**. It does not use point evaluation of unregularized membrane displacements.

Let $S$ be compact metric, $V$ a real Hilbert space, $N:V\to C(S)$ and $T:V\to C(S;\mathbb R^m)$ compact linear maps. For a finite union of interfaces one can use separate maps and dimensions. At step $j$ let $A_j:V\to V'$ be bounded and strongly coercive with constant $\alpha>0$ and let $b_j\in V'$. Nonidentical tangents may include the prescribed prestress of each step. Write $g=g^0+Nx$, $v=Tx-v_0$ with $v_0=Tx_{\rm old}+d_j$. Assume $g^0,v_0,f$ continuous, $0\le f\le F$. Drop step subscripts. Use the resisting shear convention of G39. Seek positive and vector Radon measures $p,t$ satisfying
$$
 Ax=b+N^*p-T^*t,\quad g\ge0,\quad \int g\,dp=0,\quad
 |t|\le f p,\quad \int v\cdot dt=\int f|v|\,dp .\tag{G47}
$$
Here $|t|$ is variation measure. The integrated equalities are pointwise complementarity and maximum dissipation almost everywhere for $p$, by the two inequalities. Zero pressure forces zero shear.

Assume there is $z\in V$ with
$$
 \delta=\min_S\{g^0+Nz-f|Tz-v_0|\}>0 .
$$
In particular a uniform opening direction $Nh>f|Th|$ supplies such a $z$ by scaling for every bounded earlier state. No smallness of $F$ is needed in this case. Then solutions exist, and **all** satisfy
$$
 \boxed{\alpha\|x-z\|^2+\delta p(S)\le
 \|b-Az\|\,\|x-z\|,\qquad
 p(S)\le\|b-Az\|^2/(4\alpha\delta).}\tag{G48}
$$
Indeed test equilibrium with $x-z$. The pressure work is $-\int(g^0+Nz)\,dp$ and the shear work is at most $\int f(|Tz-v_0|-|v|)\,dp$. Complete the square to obtain the last bound.

**Existence.** On a finite net of $S$ choose a cap $B$ strictly above G48. Let $p$ range over the nonnegative simplex of mass at most $B$ and each shear over a ball of radius $FB$. Recover $x$ by the exact inverse in G47. Project $p-\eta g$ onto the capped simplex and $t_i+\eta v_i$ onto the ball of radius $f_i p_i$, for any $\eta>0$. This continuous self-map has a fixed point by the finite-dimensional Brouwer theorem. Normal projection tested against zero gives $\sum p_i g_i\le0$, sufficient for G48 with the same sign. Thus the cap is inactive. The uncapped normal equations and the shear law hold at every sampled site. This argument also works when the elastic compliance has dependent port rows.

Take nets of vanishing fill distance. By G48 the embedded measures have weak-star convergent subsequences. The adjoints of the compact trace maps then give strong convergence in $V'$ by uniform convergence of bounded weak-star functionals on compact sets. The inverse gives strong convergence of displacements and uniform convergence of gap and travel. Equicontinuity and the net property imply nonpenetration everywhere. The variation inequality passes by testing against continuous vector functions, and both integrals pass in the limit. This proves G47 for the whole surface. It proves sequential compactness in strong displacement and weak-star forces for all solutions at a fixed step. For any finite history apply the argument successively. A uniform opening direction and the preceding step bounds give uniform caps by induction. Step data may depend continuously in operator and data norms on earlier strong displacements, with uniform coercivity and strict lift bounds. Current-state loss of coercivity is outside this existence proof.

### 18.1. Recovering all branches by finite relaxed tests

For fixed step operators, continuous prescribed inputs and a finite number of steps, restrict reactions by any uniform caps from G48, taking a strict surplus. Without capping the pointwise stresses, define
$$
 R_j=\|[-g_j]_+\|_\infty+
 \left|\int g_j\,dp_j\right|+
 \int f_j|v_j|\,dp_j-\int v_j\cdot dt_j ,
$$
where the states are eliminated by equilibrium and $p_j\ge0,\ |t_j|\le f_jp_j$. Replace the first norm by its maximum over a finite net and support both forces on the same net with one point per cell of a partition of diameter at most $h$. Call this $R_{j,h}$. For any continuous real observable $J$ of the strong states and weak-star forces, maximize $J$ over the finite lists with $R_{j,h}\le\epsilon$ for every step, obtaining $V_h(\epsilon)$. Use consistent units or fixed positive weights on the residual terms. Then
$$
 \boxed{\max_{\text{histories satisfying G47}}J
 =\lim_{\epsilon\downarrow0}\limsup_{h\downarrow0}V_h(\epsilon)
 =\lim_{\epsilon\downarrow0}\liminf_{h\downarrow0}V_h(\epsilon).}\tag{G49}
$$
The same holds for minima. For the upper bound use the preceding compactness proof on vanishing tolerances and mesh sizes. Conversely write $dt_j=f_j a_j\,dp_j$ with $|a_j|\le1$, defining $a_j=0$ on $\{f_j=0\}$. Move each cell mass to its node and use the cell average of $a_j$ multiplied by the **nodal** coefficient and mass. This preserves admissibility of the forces, converges weak-star, and gives uniform convergence of the recovered traces. Every exact history is approached at every fixed positive tolerance. This is why the relaxed order of limits recovers branches that an arbitrary single-valued solver could miss.

There is also an explicit tolerance for prescribed fixed operators. Let $\omega_N(h),\omega_T(h)$ bound the variation of the evaluation maps in dual norm at distance $h$. These moduli vanish by compactness. Use a common cap $B$ and upper bound $F$, and the largest moduli over the steps. Moving cell masses as above perturbs each displacement by at most
$$
 e_x=\frac B\alpha(\omega_N+F\omega_T+\|T\|\omega_f).
$$
Here the norm of a map denotes its largest step norm. With an upper bound $X$ on original displacement norms including the initial one, put
$$
 e_g=\omega_{g^0}+X\omega_N+\|N\|e_x,\quad
 e_v=\omega_d+2X\omega_T+2\|T\|e_x,\qquad
 V_0=2X\|T\|+\max_j\|d_j\|_\infty .
$$
The nodal penetration is at most $e_g$ and the pressure pairing error at most $Be_g$. The two shear terms each change by at most $B(F e_v+V_0\omega_f)$. Thus one may take $\epsilon_h=(1+B)e_g+2B(F e_v+V_0\omega_f)$ in a single limit for the unweighted residual. If $T$ differs across steps the current map acts on **both** displacements in its travel. Green entries at the nodes are sufficient for the trace equations. The inverse itself has a convergent series after Riesz identification, since $\|I-\eta A\|^2\le1-2\eta\alpha+\eta^2\|A\|^2<1$ for small positive $\eta$. Finite continuous extrema in G49 can be evaluated by dense lists of nonnegative masses and unit-ball vectors with an extra vanishing residual allowance. This is an ordered closed limit for specified continuous observables. Discontinuous branch labels and arbitrary changes of the unstated constitutive law are not covered.

## 19. Vector slip in continuous time under a compliance gap

A separate result treats **coupled** normal and tangential motion without assuming a scalar play law. Use finitely many patches with fixed frames, possibly vector slip, zero prescribed relative travel after incorporating imposed motion into the free tangential coordinate $s$. In detail, write $y=(p,r)$ with $r=-t$ the actual shear force and $(g,s)=Hy+l$, where $H$ is the symmetric condensed elastic compliance and $l$ includes any subtracted cumulative tangential input. Then $v=s_j-s_{j-1}$. Allow $H,l$ Lipschitz in time, $\alpha I\le H\le M I$, with constant patch coefficients $0\le f_i\le F$. Assume
$$
 \boxed{FM<\alpha.}\tag{G50}
$$
Start at a consistent state $p\ge0$, $g\ge0$, $p\cdot g=0$, $|r_i|\le f_i p_i$. Every implicit step has a unique solution. Piecewise linear interpolants have uniformly convergent subsequences as the maximum step tends to zero. Every such limit is Lipschitz and satisfies
$$
 0\le p\perp g\ge0,\quad |r_i|\le f_i p_i,\quad
 r_i\cdot\dot s_i=-f_i p_i|\dot s_i|\quad\text{a.e.}\tag{G51}
$$

For the step project onto the **fixed** product cone $\mathcal K=\{(p,r):p_i\ge0,\ |r_i|\le f_i p_i\}$. Write $v_i=s_i-s_{i,\rm old}$ and $W(y)=(g+(f_i|v_i|)_i,v)$. The projection equation
$$
 y=\Pi_{\mathcal K}(y-\eta W(y))
$$
is equivalent to $y\in\mathcal K$, $W(y)\in\mathcal K^*$ and $y\cdot W(y)=0$. The dual inequalities reduce exactly to $g_i\ge0$ by minimizing over the ball at unit pressure. Orthogonality splits into the nonnegative terms $p_i g_i$ and $f_i p_i|v_i|+r_i\cdot v_i$. Thus the projection has precisely the required physics. For input $(a,b)$ on one patch, if $|b|\le f_i a$ and $a\ge0$ keep it. Otherwise put $p=[(a+f_i|b|)/(1+f_i^2)]_+$ and $r=f_i p\,b/|b|$ with zero vector at $b=0$. This follows by minimizing $(p-a)^2+(|b|-f_i p)_+^2$ over $p\ge0$.

The change of the added normal component is bounded by $FM\|\Delta y\|$. Hence $W$ is strongly monotone with constant $m_*=\alpha-FM$ and Lipschitz with constant $L_*=M(1+F)$. Nonexpansiveness at $\eta=m_*/L_*^2$ gives contraction factor $q=\sqrt{1-m_*^2/L_*^2}<1$. The iterates give an absolutely convergent difference series with error at most $q^n\|y^1-y^0\|/(1-q)$ after $n$ iterations. The same contraction works in a product $L^2$ space with a coercive compliance there. Such coercivity is generally incompatible with compact traces on an infinite interface.

For consecutive steps put $e=\Delta H\,y_{\rm old}+\Delta l$. Complementarity gives $\Delta p\cdot\Delta g\le0$. Dissipation at the new step and the previous shear bound give $\Delta r\cdot\Delta s\le F\|\Delta p\|\|\Delta s\|$. Consequently
$$
 (\alpha-FM)\|\Delta y\|\le(1+F)\|e\|.
$$
This follows by inserting $(\Delta g,\Delta s)=H_{\rm new}\Delta y+e$ and dividing only for nonzero increments. G50 implies $\alpha>FM$. If $H,l$ have Lipschitz constants $L_H,L_l$, the recurrence gives
$1+\|y_j\|\le(1+\|y_0\|)\exp((1+F)(L_H+L_l)t_j/(\alpha-FM))$.
The increment bound now gives a common Lipschitz constant. Finite-dimensional compactness yields uniform subsequential convergence of the interpolants of both $y$ and $(g,s)$, with the same limit relation. Velocities converge weak-star along subsequences. On each time interval the right endpoint satisfies
$$
 r_i\cdot\dot s_i+f_i p_i|\dot s_i|=0
$$
with the interpolated velocity. Right endpoint forces converge uniformly. Integrating and taking the lower limit gives a nonpositive integral for the limiting expression, by weak lower semicontinuity of the weighted norm (take its supremum over bounded measurable unit-vector tests). The shear bound makes the integrand nonnegative. This proves G51 on each patch, including zero pressure. Step uniqueness alone does not prove uniqueness of the continuous path under feedback. The strong-coupling counterexample in §16.4 and the norm obstruction of §16.5 still apply in their respective settings.

## 20. Direct price on a convex contact cone with vector connectors

At fixed prestress use the free splitting of §15.1. Write the complete field as $u=(x,z,y)$ in the normalized negative, neutral and positive blocks of the bare form, whose value is $-|x|^2+\|y\|^2$. Let $H$ be a closed convex cone, $D$ the bounded observation for one unit of a prescribed layout and $H^*$ its admissible reaction cone, meaning the functionals nonnegative on $H$. The observation may include both normal and averaged linear tangential channels. For $m=\dim x>0$, set $b=D^*h-l$ with $l\in H^*$ and $h$ in the observation space. The minimum stiffness multiplier is

$$
 K=\sup_{|a|=1}\inf\left\{
 \frac{\|h\|^2}{1-\|b_+\|^2}:
 b_-=a,\ b_0=0,\ \|b_+\|\le1\right\}.
 \tag{G52}
$$

An empty feasible set or positive numerator over zero costs infinity. Zero over zero costs zero. Take $K=0$ when $m=0$. For each $k>0$ separate the image $(a\cdot x,y,\sqrt k Du)$ of the admissible cone from the open cone $t>\|(v,w)\|$. The normalized separator gives $a\cdot x+\langle b_+,y\rangle-\langle h,Du\rangle\le0$ with $\|b_+\|^2+\|h\|^2/k\le1$. Conversely this inequality for every unit $a$ gives stability by Cauchy–Schwarz. Testing every price strictly above the right side and taking the limit proves G52 including equality. This avoids a closed-image hypothesis and recomputation of a purchased spectral split. Reactions may be chosen separately for each direction. The layout may not.

[Theorem 11 and Z.10–Z.13](../manuscripts/paper-1-journal/supplement.md#z10-duality-at-fixed-negative-coordinates) give the two-plate realization, a reciprocal formula, and independent pressure and stable-spectrum error bounds. Those quantitative pressure bounds use a neutral opening lifting the constant one. G52 itself needs no such lift. Prestress remains prescribed, and the cone does not depend on the purchase.

## 21. Exact location sets at fixed count

Use the compact dictionary of §1 with freely divisible strengths and fixed homogeneous contact. At stress $s$ above the free level define $f_u(p)=|C_p u|^2/(-Q_s[u])$ on admissible fields with $Q_s[u]<0$. Let $\mathcal F_N$ consist of mixtures of one through $N$ such functions with nonnegative coefficients summing to one. For a budget $k>0$ the entire set of feasible ordered site lists equals

$$
 P^N\setminus\bigcup_{F\in\mathcal F_N}\{p:F(p)<1/k\}^{N}.
 \tag{G53}
$$

Indeed a successful allocation forces every mixture to attain at least $1/k$ somewhere on the list. For an unsuccessful list the closed constraints on the weight simplex have a finite infeasible subsystem. Strict separation from the required orthant gives a mixture below threshold at all sites. In $\mathbb R^N$ push its vector of values towards the lower diagonal until it meets a proper face of its finite hull, unless the hull already has dimension at most $N-1$. Elimination of affine dependencies gives at most $N$ fields. Continuity of the observations makes the excluded products open, so a compact excluded region has a finite cover. This criterion includes multiple crossings and does not require a convex field cone.

[Theorem 12](../manuscripts/paper-1-journal/article.md#816-locating-a-finite-number-of-bolts) applies G53 to combined bolt restraint. Its uniform stress enclosures and the two-site corollary use additional properties of the plates. In particular the elementary constants in Z.18 depend on the averaged slip footprint. Independent strength allocation is essential in G53.

## 22. A finite count for the initial slope with arbitrary modal multiplicity

Use §1. Let $s_0$ be the free minimum on $H$ with $G=1$, finite and attained. Let $Z$ be the span of all such minimizers together with $\ker B\cap\ker G$. Assume this span has finite dimension $m$. This includes a free bilateral first level of arbitrary finite multiplicity when the cone admits a normalized vector at that level. No simplicity, strict opening, finite number of contact points or assumption on which ports will be purchased is required.

Restrict the symmetric forms $C_p^*C_p$ to $Z$. Write $a$ for the affine dimension of their image, so $a\le m(m+1)/2$. Define
$$
 J_*=\max_{q\ {\rm probability}}\,
 \inf_{u\in H,\ G[u]=1,\ B[u]=s_0} S_q[u].
$$
The infimum is upper semicontinuous in $q$ and the maximum exists. For every $N\ge a+1$ and $J_*>0$,

$$
 \boxed{\lim_{\delta\downarrow0}\frac{K_N(s_0+\delta)}{\delta}
 =\lim_{\delta\downarrow0}\frac{K(s_0+\delta)}{\delta}
 =\frac1{J_*}.}
 \tag{G54}
$$

If $J_*=0$, every finite purchase fails at every positive increment by testing the free minimizers. The count in G54 is sufficient and need not be sharp.

**Proof.** Testing the free minimizers gives the lower price $\delta/J_*$. Mix a maximizing probability with a fraction $\gamma>0$ of a full-support probability. Its free work is at least $(1-\gamma)J_*$. In the finite-dimensional space of restricted forms the mean is in the compact convex hull, so affine dependence elimination represents it on at most $a+1$ sites. Denote that probability by $q_\gamma$. It retains strictly positive work on every nonzero vector of $H\cap\ker B\cap\ker G$ by §1 and continuity of the observations.

For this fixed rule let $s(k)$ be the free quotient with $kS_{q_\gamma}$ added. Its right derivative at zero is the infimum of the rule's work on the normalized free minimizers. Testing those fields gives the upper estimate. Conversely take normalized fields within $o(k)$ of the infimum. Their $B$ tends to $s_0$ and their purchased work per unit mass is bounded. If their norms diverge, divide by the norm. The gap off the finite elastic kernel gives a strongly convergent subsequence to a unit admissible vector in $\ker B\cap\ker G$ invisible to the rule, a contradiction. Thus a weakly convergent subsequence exists. Compactness of geometric work preserves the normalization and weak lower semicontinuity gives a free minimizer. Its work bounds the liminf of the difference quotient from below. This proves the derivative. A budget slightly above $\delta/[(1-\gamma)J_*]$ by a fixed relative factor suffices for small $\delta$. Let that factor decrease to one and then $\gamma$ to zero. The proof concerns a limit of optimal prices, even if the maximizing rule at $\gamma=0$ has an uncontrolled rigid direction.

For the two plates the much sharper [Theorem 13](../manuscripts/paper-1-journal/article.md#817-how-many-bolts-recover-the-continuous-slope) uses the first two angular moments to prove the four-or-six alternative. G54 does not predict that count for other members or at finite stress increments.


## 23. Research continuation through stage 501

The later research development is maintained in three substantive companion notes instead of renumbering the established G1–G54 or duplicating the reference journal proof:

1. [Recovered G55–G178](GENERAL_SPECTRAL_CONTROL_EARLY_CONTINUATION.md): complete-field onset reduction, complement/contact slices, widths and sparse certificates, Green functions and principal force laws, row price transfer and conic cells. A reconstruction, not a recovered verbatim transcript.
2. [G225–G292](GENERAL_SPECTRAL_CONTROL_CONTINUATION.md): global second-order repair, dimension/order law, conic and normal–shear cell energy, scalar localization and conditional sharp area price, exact finite-count reciprocal criterion. The scalar planar constant is cross-referenced to the stronger existing P8–P12.
3. [G293–G304](GENERAL_NORMAL_SHEAR_SATURATION.md): exact membrane condensation with linear shear, compatibility and saturation, fixed-layout algebraic root price and finite reachability criterion, infinite shear limit and first saturation correction.

The numbering follows the conversation; G179–G224 cannot be reconstructed from the accessible text and are explicitly missing. In particular later claims requiring G219–G224 remain conditional. Strictly interior connector clearance, both free longitudinal edges, independent relative rigid fields, prescribed prestress and bounded averaged slips remain the conventions. No inference of unconditional periodic translate independence or a joint count/stiffness asymptotic is made. See [audit](AUDIT.md) and [roadmap](ROADMAP.md).

## 24. Joint count and shear limit (G305–G311)

[Sections 8–12 of the normal–shear theory](GENERAL_NORMAL_SHEAR_SATURATION.md#8-joint-countshear-limit-and-its-hard-constraint-g305g306-stages-502504) prove the full-field joint hard-shear price limit under strict attainability, give uniform compliance spectral-tail and force-weighted saturation criteria, and derive a closed two-parameter counterexample to a universal additive rate. The hard problem is posed on the intersection of all allowed shear kernels, not merely the support of its normal optimum. The example is abstract; physical plate-specific source and recovery estimates remain open.

## 25. Common-space joint normal–shear bounds (G312–G319)

[Normal–shear §§13–19](GENERAL_NORMAL_SHEAR_SATURATION.md#13-common-membrane-energy-space-and-compatible-lifts-g312g313-stages-513515) develops a fixed membrane Hilbert-space covariance, a joint resolvent bound with source regularity and arbitrary measure perturbations, actual free-edge periodic single-row symbols and discrete aliases, arithmetic-dependent shear-energy rates and a conditional whole-structure price transfer. G318 is a fixed Fourier-demand correction, not a restriction on the general model or an optimized count law.

## 26. Stable-slice and physical reaction transfer (G320–G328)

[Normal–shear §§20–25](GENERAL_NORMAL_SHEAR_SATURATION.md) proves a quantitative whole-cone price transfer based on strong shear convergence and hard-slice residuals, not a full-space norm source estimate. For the free-edge periodic single permitted row, hard-slice reaction measures, scaled bending Green estimates and equilibrium yield uniform O(m^-3) slip and gap Fourier coefficients and the joint upper law N^-3+R_alpha((K_h tau)^-1+N^-4), in particular O(N^-3+tau^-3/4) for rational width. No sharpness or unrestricted full-overlap location result is claimed.

## 27. Two-sided hard-price bounds and force recovery (G329–G336)

[Normal–shear §§26–32](GENERAL_NORMAL_SHEAR_SATURATION.md) gives attained hard duals, an exact excess identity, layout-independent count lower bounds via shear-invisible masks (including c N^-3 on the entire periodic overlap), a finite-shear reaction lower bound, and arbitrary-support full-field hard-force recovery with an exact common reserve allocation. The latter avoids assuming a membrane lift or full-support hard optimum. Sharp physical joint rates remain open.

## 28. Uniqueness and intrinsic hard-measure structure (G337–G342)

[Normal–shear §§33–37](GENERAL_NORMAL_SHEAR_SATURATION.md) proves uniqueness of the hard optimum under the general G330-type multiplier variation (no periodicity or equal plates required), quantitative weak concentration, and a full-overlap exposure equation for the symmetric/compatible parallel-plate class. In the periodic case the transverse measure has only row atoms and an absolutely continuous density in every L^p, 1<p<2; singular continuous mass is excluded by BV locality. The density and row masses follow from the exposure residual and third-derivative jumps. A positive area component enforces a global N^-2 lower bound. Actual support selection and sharp upper rates remain open.

## 29. Finite-shear identification, network compatibility and onset structure (G343–G348)

[Normal–shear §§38–43](GENERAL_NORMAL_SHEAR_SATURATION.md) proves finite-shear normal-weighted identification, an exact pointwise multiplier compatibility test for co-oriented parallel networks (all independent edge multipliers on forests), residual-sign transverse support diagnostics, the general hard onset price derivative and limiting design optimization, and a conditional finite-row theorem near onset from nondegenerate free-hard dual exposures. No prescribed critical mode or row arrangement. Actual physical sign and curvature verification and sharp joint rates remain open.

## 30. Joint price sensitivity and structural transitions (G349–G355)

G349–G355: exact continuous-price finite increments and joint directional sensitivities, hard-limit dual exposure convergence, O(price excess) TV diameter of soft optima under multiplier identification, full-load weak design stability, area-mass upper semicontinuity and necessary degenerate exposure for row-to-area transitions. See [Normal–shear §§44–49](GENERAL_NORMAL_SHEAR_SATURATION.md). No finite-count derivative or universal transition load is asserted.

## 31. Force identification and exact exposure obstacle reconstruction (G356–G363)

G356–G363: exact finite-shear force identification and continuous uniqueness (nonperiodic and irrational rectangular periodic; invariant optimum for every width), unequal-plate finite-shear gap reconstruction, removal of hard proportional-prestress restriction, exact exposure obstacle Green certificate, necessary/sufficient positive-residual area test, and elementary symmetric constant-residual transition cell. See [Normal–shear §§50–56](GENERAL_NORMAL_SHEAR_SATURATION.md). No universal physical transition load or hard arbitrary-eccentricity structure is claimed.

## 32. Hard distributed reactions and network effective rigidity (G364–G369)

G364–G369: exact hard distributed reaction without proportional eccentricity, corrected-moment regularity and weak exposure reconstruction, closed effective rigidity and slip-divergence criterion, coupled co-oriented network matrix elimination, and strong quadratic dual convergence. See [Normal–shear §§57–63](GENERAL_NORMAL_SHEAR_SATURATION.md). Stronger row/area regularity for the actual averaged hard dictionary remains open.

## 33. Exact averaged-slip phase reduction and coupled measure structure (G370–G375)

G370–G375: exact rectangular hard-slip nullspace, periodized force equilibrium, closed positive phase-coupled flexibility and local transverse exposure regularity, exclusion of singular continuous normal mass for arbitrary eccentricities in the bilateral class, explicit unilateral cross-contact obstruction, coupled density/jump recovery and common-footprint forest extension. See [Normal–shear §§64–69](GENERAL_NORMAL_SHEAR_SATURATION.md). No unconditional arbitrary-eccentricity unilateral structure theorem or sharp count law is claimed.

## 34. Contact transfer, seam recovery and cyclic compatible flexibility (G376–G381)

G376–G381: diffuse/contact reconstruction and singular-mass domination, unilateral one-copy no-singular-continuous result, global corrected-flux seam atoms, cyclic quotient phase equilibrium, compatibility coercivity and bilateral cyclic row/area structure for invariant optima. See [Normal–shear §§70–76](GENERAL_NORMAL_SHEAR_SATURATION.md). No general unilateral cross-contact exclusion or cyclic uniqueness is claimed.

## 35. Spatial normal–shear ports and certified positive-reference spectral reduction (G382–G388)

G382–G388: sharpened singular-contact transfer, objective spatial normal–shear ports, exact rigid cycle rank, positive-reference full-cone spectral criterion, uniform compact spectral tail and exact finite-contact Gram reduction, two-sided continuum/hard convergence, and certified optimal-price brackets. See [Normal–shear §§77–84](GENERAL_NORMAL_SHEAR_SATURATION.md). Distinguish exact operator/matrix reductions from evaluation of physical Green functions and global optimal coordinates.

## 36. Explicit reference Green assembly and certified geometric/Green tails (G389–G394)

G389–G394: compact positive reference, explicit material/geometry spectral tails, exact eight-state periodic panel Green transfer and folded assembly, certified membrane/bending Fourier tails, and Loewner-safe Green Gram spectral certificates. See [Normal–shear §§85–91](GENERAL_NORMAL_SHEAR_SATURATION.md). The periodic physical Green construction keeps all transverse fields; general nonperiodic kernels and quantitative non-diagonal supports remain separate.

## 37. Nonperiodic full-panel Green and spectral certificates (G395–G400)

[Normal–shear §§92–98](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes explicit rectangular extension and coercivity, a redundant-Fourier Green series and residual enclosures, arbitrary closed linear supports/folds through ordered Gram limits, a pole-free bilateral determinant and finite border, and a complete cone certificate with simple linear normal/shear screw channels. Auxiliary periodicity is not a physical boundary condition. No elementary global placement solution, generic trace-lift rate or physical evaluation is claimed.

## 38. General hardening modulus and contact-dependent saturation (G401–G406)

[Normal–shear §§99–105](GENERAL_NORMAL_SHEAR_SATURATION.md) extends G6–G9 and G303–G304 with exact full-cone scalar/two-channel envelopes, sharp modulus-to-rate transfer, finite-contact face selection and endpoint dichotomy, and a uniform relative fixed-layout bilateral reaction law at arbitrary diverging normal/shear ratios. Abstract rank-one cone examples yield arbitrarily slow powers and a logarithmic rate. No physical continuum-contact rate is inferred from finite tests.

## 39. Physical point-contact repair and shear-compatible hardening (G407–G411)

[Normal–shear §§106–111](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes the general finite-rank lineality/range criterion, a normal-stiffness-uniform shear error, and a full-domain point-normal repair for the physical parallel two-sheet class with locally proportional uncoupled bending and a pure membrane lift. A conservative joint upper bound and general directional reaction lower tests are derived. The normal rate is not sharp, not layout-uniform, and not proved for arbitrary folded or coupled contacts.

## 40. Exact shear relaxation and stronger physical contact repair (G412–G416)

[Normal–shear §§112–117](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes exact finite shear-coordinate relaxation under a G-null lineality lift, uniform shear reaction and local pressure balance, weighted Hardy and whole-strain contraction, and stronger normal point repair bounds. The coupled parallel class needs no proportional material tensors; the stronger inverse squared logarithmic bound uses the proportional pair and nonnegative gap. Neither is asserted sharp or layout-uniform.

## 41. Critical-field decay and physical normal hardening power bound (G417–G420)

[Normal–shear §§118–122](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes scale-invariant feasible affine targets, local energy contraction using actual critical minimization, a positive-power normal upper rate uniform in shear for the stated fixed finite parallel contact class, improved normal slip bound and hard-site differentiability with a punctured pressure moment. It does not assert a sharp modulus or arbitrary folded contact regularity.

## 42. Hard-point reaction and load-force saturation criterion (G421–G425)

[Normal–shear §§123–128](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes compensated pressure at isolated hard normal sites, infinite-pressure obstruction and exact finite-pressure directional coefficient, local soft concentration classification, and a general fixed-layout load-force integral with necessary and sufficient bounded-reaction criterion for inverse hardening and power-asymptotic equivalence. Pressure conclusions require the G420 isolated parallel disk and lift hypotheses; no sharp physical normal upper coefficient is inferred.

## 43. Local Green singularity and joint shear correction (G426–G429)

[Normal–shear §§129–133](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes the finite-pressure isotropic local logarithmic coefficient including averaged shear, nonnegative hard force and isolated positive-force contact, fixed-soft atom exclusion, and uniform joint shear correction relative to the exact normal-only deficit under the G412 lift. Constant hard squared shear reaction yields a joint additive expansion; otherwise the near-critical profile selects the coefficient. No unconditional physical normal rate or no-concentration claim.

## 44. Mechanical pressure singularity and quantitative spectral obstruction (G430–G433)

[Normal–shear §§134–138](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes an exact local r^(3/2) nonnegative plate gap with positive infinite punctured pressure, local hard minimization and sharp square-root energy relaxation with actual linear shear channels (symmetry-decoupled), and a quantitative obstruction to fast global spectral hardening from any actual hard critical pressure tail. The local patch has prescribed nonhomogeneous outer trace and is not a global buckling eigenfield. Its exact variational coefficient is bounded, not evaluated sharply. No assumed global pressure exponent.

## 45. Contact-tip selection and general residual saturation criterion (G434–G438)

[Normal–shear §§139–144](GENERAL_NORMAL_SHEAR_SATURATION.md) classifies nonzero homogeneous scalar isotropic contact tips of degree between one and two, proves transfer for actual homogeneous blow-ups and a full contact-cell spectral lower coefficient (sum over distinct sites of one hard mode), and establishes a general projected weak contact-residual criterion for sharp power rates and a diagonal test for uniform joint normal/shear inverse hardening without shear elimination. Actual global blow-up existence, matching upper coefficient and count-uniform estimates remain open.

## 46. Static force certificates, separate saturation exponents and uniform hard-contact refinement (G439–G443)

[Normal–shear §§145–150](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes the exact positive-reference force-coordinate projection criterion, the equivalent static approximate force radius for all positive saturation orders up to the inverse law, separate normal/shear rate criteria without a lift or mode selection, and a family-uniform criterion with common energy/static bounds. Fixed-layout contact and geometric-tail refinement are uniform in the full extended stiffness orthant; a moving-layout counterexample excludes extending this by compactness of the port dictionary alone. These are full-field analytical criteria, not evaluated elementary layout solutions or an unconditional sharp physical rate.

## 47. Optimized common budgets, static mixtures and constructive count recovery (G444–G448)

[Normal–shear §§151–156](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes the exact common-weight optimized budget dual, distinguishes independent channel purchases, characterizes separate optimized saturation orders via a joint static mixture modulus, proves a mass-preserving transport inequality and finite-budget/count recovery with a rigid-observability anchor, and evaluates the normal-point logarithmic and averaged-shear Lipschitz observation moduli in physical charts. The joint ceiling limit needs no relative speed of count and budgets. Conditional explicit count bounds are conservative; the physical static mixture powers, sharp joint coefficients and general optimal coordinates remain open.

## 48. Sharp reference observation increments, count recovery and hard-work obstructions (G449–G454)

[Normal–shear §§157–162](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes the exact standard H² point-increment Green norm and averaged shear directional H¹ norm, deterministic common-weight stratified operator cubature and improved upper recovery, a general dictionary-hard Rayleigh lower bound and conditional physical row/area ceiling-load lower estimates from actual negative gap work and compatible shear-free variations. An exact finite-ceiling Lipschitz linear normal/shear example excludes universal positive count or budget powers under abstract assumptions alone. Actual physical mixture bounds, hard reaction sign, sharp matching coefficients and global placement remain open.

## 49. Anisotropic multicomponent bending, vector contact and screw-shear tip theory (G455–G460)

G455–G460 (stage 855): pointwise graph Hessian relaxation for coupled anisotropic bending (corrected by G461), exact two-component averaged screw-shear condensation, proof that fixed-footprint shear is lower order in subquadratic tip blow-ups, cone-valued Radon contact reactions, a matrix Mellin angular pencil for arbitrary vector contact cones, closed scalar anisotropic one-ray factorization and 3/2 quantization, an explicit positive orthotropic 3/2 tip with compensated infinite pressure, and its exact local square-root normal-hardening cell law with a conditional global buckling lower transfer. The 3/2 result is restricted to the scalar one-ray class; arbitrary vector/contact topologies are classified by the angular pencil, not assigned a universal exponent. [Proofs](GENERAL_NORMAL_SHEAR_SATURATION.md).

## 50. Compatible differential reduction and general one-reaction-ray quantization (G461–G466)

[Normal–shear §§170–176](GENERAL_NORMAL_SHEAR_SATURATION.md) corrects the G455 Hessian relaxation and G456 arbitrary matrix shear substitution; derives the actual principal Fourier Schur complement and weighted rigid projection; solves the full anisotropic matrix slit system with repeated roots; proves 3/2 quantization and zero trace for every complementary homogeneous one-reaction-ray solution by positive line compliance, without imposing all gaps closed; gives an explicit force-to-field map, nonseparable coupled two-gap tip and general local square-root cell with conditional global lower transfer. Multiple/diffuse reaction supports and actual global blow-up existence remain open.

## 51. Arbitrary angular reaction kernel and interacting-contact exponents (G467–G472)

[Normal–shear §§177–182](GENERAL_NORMAL_SHEAR_SATURATION.md) gives the complete homogeneous principal Green representation for finite dual-valued angular measures (including diffuse supports) and exact cone feasibility, the scalar-times-matrix angular kernel and acute-metric topology restriction, an exact two-opposite-ray solution with beta=1+arccos(rho)/pi, a physically signed uncoupled three-sheet local example beta=5/3, a finite averaged shear-lift criterion and the general local penalty exponent beta-1 with conditional full-field lower transfer. The unknown angular measure and beta are not explicitly solved for every anisotropic tensor. Global blow-up existence and matching upper coefficients remain open.

## 52. Plate-chain exponents and matching conditional global spectral powers (G473–G477)

[Normal–shear §§183–188](GENERAL_NORMAL_SHEAR_SATURATION.md) removes the prescribed angular separation in the isotropic two-gap one-atom-per-gap class, solves the bipartite signed-compliance class and gives the exact identical m-sheet local exponent 2-1/m. A hard-growth/pressure-tail estimate of the full residual and a quantitative second-order gap via limiting feasible secants to the complete hard critical set imply a matching conditional global normal power beta-1, and joint order with inverse linear shear when its coefficient is positive. Hard-field growth, the global gap condition, and actual local mechanism selection must still be established for the reference. No sharp global coefficient is asserted.

## 53. Load-dependent shear shorting and pressure-tail spectral theory (G478–G482)

[Normal–shear §§189–193](GENERAL_NORMAL_SHEAR_SATURATION.md) extends exact shear shorting to contact-lineality lifts with nonzero geometric work; gives the full constant matrix quartic fundamental kernel and pressure-tail/Hessian growth equivalence; replaces the global secant-gap condition with a local clamped hard-replacement pressure condition; and proves matching conditional normal and joint shear powers without homogeneous blow-up. The replacement-family uniform upper tail and actual hard-field lower tail remain physical hypotheses, not established for the reference. The global coefficient and count/placement laws remain open.

## 54. Replacement pressure regularity, mixed principal coupling and sharp finite-force coefficients (G483–G486)

[Normal–shear §§194–198](GENERAL_NORMAL_SHEAR_SATURATION.md) establishes uniform conservative pressure tails on local hard replacements by energy contraction, extends pressure-growth equivalence to compatible constant mixed membrane-bending principal systems, derives the anisotropic/mixed finite-pressure leading logarithmic sign test, and proves a sharp joint maximum-over-critical-modes coefficient under uniform finite-pressure nonconcentration. No global secant gap or prescribed homogeneous tip is required. Actual sharp divergent pressure tails and finite-mass nonconcentration for the reference remain open.

## 55. Strict radial pressure contraction and automatic nonconcentration (G487–G491)

[Normal–shear §§199–204](GENERAL_NORMAL_SHEAR_SATURATION.md) derives the scalar isotropic radial Taylor-defect bound 3/5<1; proves uniform mass and nonconcentration for individually finite pinned pressures, with an explicit scalar anisotropic kernel criterion; derives the sharp joint coefficient from individual finiteness of actual-target hard replacements and proves both normal and shear force convergence independently of relative hardening speeds. Actual individual finiteness and the divergent branch remain open for the reference.

## 56. Sharp radial contraction and coupled vector finite-pressure theory (G492–G496)

[Stages 887–891, full derivations](GENERAL_NORMAL_SHEAR_SATURATION.md#205-sharp-radial-contraction-and-a-common-elliptic-metric-g492-stage-887). The sharp exterior logarithmic defect is e/2-1; common elliptic-square metrics need no small-anisotropy assumption. A signed nonnegative coupling matrix with spectral radius below one controls vector hard pressure masses and rules out concentration of individually finite pinned pressures under strong convergence. In this class G495 gives the sharp joint inverse coefficient from actual-target replacement finiteness alone; G496 separates physical normal and averaged shear force limits and identifies the contact atom defect by finite cone complementarity. The condition is sufficient, not universal; no individual reference pressure finiteness is proved.

## 57. Sharp inverse saturation and second-order release (G497–G501)

[Stages 892–896, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#211-sharp-converse-and-upper-coefficient-of-the-general-saturation-law-g497-stage-892). G497 gives a two-way power equivalent for the RAW static modulus and its sharp upper coefficient. G498–G499 recover weighted channel force norms from a limiting anisotropic stiffness profile and the exposed raw release surface. G500 proves that zero hard normal reaction alone can coexist with inverse, slower or faster saturation through quadratic tangent release, with simple active shear; G501 gives an explicit geometric upper criterion. The curvature example is abstract, not a physical reference eigenfield. Individual pressure finiteness and actual physical metric exponents remain open.

## 58. Physical metric obstruction and quantitative full-contact refinement (G502–G506)

[Stages 897–901, full proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#217-sharp-scale-obstruction-to-energy-norm-contact-repair-g502-stage-897). G502 proves the sharp scale q/R for strong H² hard-gap repair of a local physical bump; it rules out uniform vanishing repair on all bounded fields, not on critical fields. G503 removes the pointwise logarithm through affine cancellation in contact sampling. G504 derives an exact stiffness-relaxation and cap comparison leaving all shear work unchanged. G505–G506 give explicit uniform and relative contact-resolution rates under a uniform opening direction and a proved normal-tail power, including the existing G419 physical upper bound. No sharp physical saturation exponent or unrestricted layout claim.

## 59. General primal-polar finite certificates (G507–G511)

[Stages 902–906, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#223-exact-primal-polar-residual-certificate-on-every-hard-slice-g507-stage-902). G507 gives a residual square, exact hard compression and single-halfspace support. G508 uses approximate polar decomposition (the sum may not be closed) and hard-force suppression. G509 establishes one finite full-field certificate list of arbitrary uniform index accuracy over bounded targets and the entire extended normal/shear stiffness orthant. G510 converts this to explicit relative load brackets under joint coercivity, without a uniform opening direction or pressure assumption. G511 is an exact abstract virtual-support obstruction to hard multiplier attainment, not a physical buckling example. The finite covering does not evaluate the true cone projections or give a count bound.

## 60. Constructive ordered-cell certificates and Green series (G512–G516)

[Stages 907–911, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#229-ordered-stiffness-cells-and-quadratic-forcing-error-g512-stage-907). G512 obtains the quadratic error (sqrt(cell gap)+forcing distance)^2 using a finite lower-node polar and a true upper-node feasible field. G513 gives a full normal/shear orthant count in terms of a driven tail cap and compact spectral rank. G514 constructs each driven field as a norm-convergent exact finite Green active-set sequence; only true feasible trials or limits supply lower bounds. G515 gives a cap-independent retained count on a single stiffness ray by exact support levels. G516 supplies finite residual/gap certification, conditional finite termination and the uniform convergent load envelope. No universal computational complexity, actual sharp physical exponent or moving-layout claim.

## 61. Exact driven cap coefficients and multi-parameter complexity obstruction (G517–G521)

[Stages 912–916, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#235-exact-driven-inverse-saturation-coefficient-and-multiplier-selection-g517-stage-912). G517 gives the exact minimum-norm hard multiplier coefficient for the driven support, including nonattainment. G518–G519 give reciprocal force-radius transforms, sharp uniform cap coefficients and mixed-slice equivalence, not a minimax interchange. G520 supplies exact relative inverse shear estimates with a checked contact-lineality lift and separates the normal cap. G521 proves no universal true-field count depending only on compact spectral rank/radius, group count, port norms and tolerance in the abstract multi-parameter class, even with a free linear shear channel. No physical sharp saturation exponent or moving-layout uniformity is asserted.

## 62. Physical driven cap and sharp spectral-to-load conversion (G522–G527)

[Stages 917–922, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#241-physical-driven-field-energy-contraction-under-lower-order-forcing-g522-stage-917). G522–G524 extend the local affine repair and energy contraction to driven forcing in a lower-order reference ellipsoid; obtain a positive normal cap exponent, explicit shear-separated cap and dual-radius estimate. G525 proves a near-active ratio conversion with relative first-order error for general cones and independent hardening. G526 transfers uniform driven profiles into exact physical load coefficients, allowing all competing hard modes. G527 is an exact abstract example where the fixed-target index and physical load select different modes. No sharp actual physical profile or universal folded contact claim.

## 63. Actual critical projections and exact pressure multiplier law (G528–G532)

[Stages 923–927, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#248-exact-critical-forcing-sandwich-without-uniform-profile-convergence-g528-stage-923). G528 gives exact critical-forcing upper/lower sandwiches in the general cone without uniform profile assumptions. G529 proves exact hard multiplier sets and their minimum norm from compatible local finite pressure. G530 sharpens the whole-plane radial kernel and coupled pressure contraction test. G531 gives the joint sharp physical coefficient with individual finiteness of actual-critical-forcing hard projections instead of G495 local replacements or G526 global uniform profile. G532 adds mixed normal-hard projection finiteness for separate reaction convergence. The conditions on local lifts, source precompactness and individual finite pressures remain explicit.

## 64. Physical pressure-tail equivalence and critical projection rates (G533–G536)

[Stages 928–931, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#254-scale-resolved-lower-bound-for-a-driven-hard-pressure-g533-stage-928). G533–G534 establish scale-resolved lower and upper estimates from the hard driven projection without a local replacement. G535 identifies the uniform pressure-tail exponent with the full driven-cap and dual-radius upper orders under the stated constant-principal/source and lift hypotheses. G536 transfers a pressure-tail bound on actual-critical-forcing simultaneous projections to physical load upper and matching conditional orders, retaining arbitrary relative normal/shear hardening. Necessary hard critical pressure bounds are uniform. No sharp physical divergent coefficient or actual reference exponent asserted.

## 65. Truncated pressure certificates and sharp non-power branch (G537–G540)

[Stages 932–935, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#259-truncated-pressure-polar-certificates-with-a-norm-controlled-defect-g537-stage-932). G537 constructs true global polars from truncated local positive pressure with a compensated H²-dual defect, including infinite pressure. G538 uses the same pressure truncation for finite compatible quadratic lower certificates. G539 proves a sharp logarithmic driven coefficient, vector force selection and joint shear correction. G540 transfers this conditional law to actual physical load and competing modes via scale-resolved critical projection pressure data. No full forcing-ellipsoid profile or simple mode is required; actual pressure occurrence and power-divergent cell coefficients remain open.

## 66. Sharp power-cell transfer with independent shear (G541–G544)

[Stages 936–939, proofs](GENERAL_NORMAL_SHEAR_SATURATION.md#264-exact-radial-obstacle-cell-optimum-and-strict-nonradial-improvement-g541-stage-936). G541 solves the radial subcell exactly and proves it is strictly suboptimal in the full cell. G542 proves contact-preserving finite-Hessian completion/attainment and the pin identity. G543 matches the sharp driven upper and lower cell coefficient using local compactness, compensated pressure tails and whole-plane recovery under actual scalar isotropic hard blow-up/source hypotheses. G544 uses independent exact shear separation and G528 to obtain the conditional global load coefficient and necessary mode selection. Actual reference blow-up existence, amplitudes and scale-resolved projection convergence remain open.

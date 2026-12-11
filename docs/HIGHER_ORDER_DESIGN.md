# All-order leading-scale reduction of discrete spectral design

## 1. Scope and principal data

This theorem identifies the first NONZERO asymptotic excess, including higher-order degeneracy, without assuming a particular power, a unique continuous design, positive limiting count fractions, square carrier maps, or an active-carrier spectral gap. It is a leading-equivalence theorem, not a claim that the entire asymptotic series of the discrete optimum is determined by principal symbols.

Use the bilateral prescribed-row model of RECTANGULAR_MIXED §§4,8 and SINGULAR_DESIGNS §1. All data and the prescribed target are fixed. Use a finite number R of distinct prescribed rows, bounded observations on the elastic energy space, fixed positive purchased shape H_r at each common station, arbitrary longitudinal stations and positive scalar weights with total count at most N. Assume full column rank rectangular carrier maps, positive D_j, finitely many nonzero negative carriers j, a coercive complementary space with relative affine balance at zero, and strict positivity of the complementary compliance on every allowed noncarrier force space and on the zero-demand subspaces at other carriers. No negative carrier at zero is included. Use the exact force dual (1) of MULTIROW.

Use whitened forces so the spring work is sum ||p_ri||²/k_ri. In the physical force frame the separated row principal matrix has scaled limit
$$
 R_m^{\rm phys}=\mathcal D_m[\operatorname{diag}_r\Gamma_{r,\operatorname{sgn}m}+o(1)]\mathcal D_m,\qquad
 D_{rm}=\operatorname{diag}_l(|m|^{-s_{rl}/2}I_{rl}),
$$
where s_{rl}>1, Gamma_{r,±} are positive definite Hermitian, and the error is in operator norm in these scaled coordinates. Whiten by congruence with H^{1/2}. We require the sign-paired principal sum to preserve the exponent groups,
$$
 \Gamma_{r,+}+\Gamma_{r,-}=2\operatorname{diag}_l G_{rl},\qquad G_{rl}\succ0.
$$
The individual positive/negative principal matrices can be fully coupled, e.g. the imaginary sign-odd mixed disk symbol of RECTANGULAR_MIXED. The finite-frequency matrices and H_r need not preserve the groups. A sufficient more general condition is given in §5.

Define the effective alias compliance matrix, for positive real n,
$$
 W_r(n)=2H_r^{1/2}\operatorname{diag}_l[\zeta(s_{rl})G_{rl}n^{-s_{rl}}]H_r^{1/2},
 \quad W(n)=\operatorname{diag}_r W_r(n_r).
$$
Let s_- and s_+ denote the minimum and maximum of all physical exponents. The continuous budgets b_r are nonnegative, K=diag_r b_r I_r in whitened coordinates. For a PSD matrix M define
$$
 U(b,M)=(I+KM)^{-1}K
       =K^{1/2}(I+K^{1/2}MK^{1/2})^{-1}K^{1/2}.
$$
This formula is valid also for zero budgets. The exact continuous feasibility is T_j^*U(b,R_j)T_j >= D_j. Assume some strictly positive finite budget bbar satisfies all these inequalities strictly. Let K_* be the optimum continuous total budget. K_*>0 since D_j>0 at a nonempty negative carrier set. It is finite and attained by compactness in bounded budget sets. R_j and T_j here and below are in whitened coordinates.

## 2. The finite-dimensional effective problem

For real M>=R define
$$
 \mathcal V(M)=\min_{b_r\ge0,\ n_r\ge1,\ \sum n_r\le M}
 \left\{\sum b_r:
 T_j^*U(b,R_j+W(n))T_j\succeq D_j\ \forall j\right\}. \tag{1}
$$
For large M this is finite and attained; counts are real, not integer, and a zero budget needs no physical stations. The artificial requirement n_r>=1 has no leading effect. For fixed n the problem in b is convex by the same minimum-of-affine-work argument as SINGULAR_DESIGNS. For square invertible T_j it becomes the simpler matrix inequalities
$$
 X(b)+W(n)\preceq S_j,\quad X(b)=\operatorname{diag}(1/b_r I_r).
$$
In that square case all budgets must be positive and the problem is jointly convex in inverse budgets and real counts: n^{-s} is convex and its matrix coefficient is PSD. For rectangular carriers (1) is still finite dimensional but joint convexity is not asserted.

**Theorem.** If every s_{rl} is rational, there exist a rational p in [s_-,s_+] and C>0 such that
$$
 \boxed{K_N-K_* \sim \mathcal V(N)-K_* \sim C N^{-p}.} \tag{2}
$$
The pair (p,C) is determined by (1) alone, with the exact carrier matrices and the principal compliance matrices. This result includes the zero-first-sensitivity example of SINGULAR_DESIGNS, and general nonunique or boundary continuous optima, under the above conditions. In particular no order-by-order dual regularity assumption or prescribed count fraction is needed. It is the exponent of the first nonzero term, not a universal assertion that all subsequent coefficients depend only on the principal symbols.

### 2.1 Uniform one-carrier sampling inequality for rectangular forces

Fix a carrier j and arbitrary demand e. Choose discrete forces satisfying T_j^* phat(j)=e, other demands zero, and the affine balance. Put z=phat(j) (not necessarily the continuous force) and, for each row with b_r>0,
$$
 \mu_r(n)=\sum_i(k_{ri}/b_r)e^{-in\theta_{ri}},\quad
 p_{ri}=(k_{ri}/b_r)e^{ij\theta_{ri}} z_r+d_{ri},\quad
 E=\sum\|d_{ri}\|^2/k_{ri},\quad
 F=\sum_{m\ne j}\widehat p(m)^*R_m\widehat p(m).
$$
Rows of zero budget have zero forces and may be omitted. The exact spring work is z^*X(b)z+E on the supported rows. The defect Fourier coefficients have squared norm at most b_r E_r, uniformly in frequency. Fix a total budget upper bound Bmax. We prove, for every tolerance eps>0, uniformly in ALL z, positive weights and stations, and for every padded integer count n_r>=max(1,actual count) sufficiently large,
$$
 E+F\ \ge (1-\epsilon) z^* W(n)z . \tag{3}
$$
This is stronger than testing one fixed active force. In particular the carrier force is allowed to vary with the design and with the demand.

Proof: write v_r(m)=z_r mu_r(m-j), so p=v+d. At high frequencies the principal scaled Loewner comparison and the norm inequality for p-d give
$$
 \sum_{|m-j|>M}v(m)^*Q_{m-j}v(m)
 \le (1+\delta)^2 F + C_\delta B_{\max}E\sum_{|k|>M}\|Q_k\|.
$$
Here Q_k is the whitened row diagonal principal symbol with the signed frequency k; the replacement of m by m-j has arbitrarily small relative Loewner error since the carrier set is finite, the diagonal scaling ratios tend to identity and Gamma_± are SPD. The norm series of Q is summable because s_->1. Choose delta small, then M large, so the second coefficient is small. Pair k and -k using |mu_r(k)|=|mu_r(-k)| (positive purchased weights). The paired principal work equals exactly
$$
 2\sum_{r,l}|k|^{-s_{rl}}|\mu_r(k)|^2
 (E_{rl}H_r^{1/2}z_r)^*G_{rl}(E_{rl}H_r^{1/2}z_r).
$$
For the finite set 0<|m-j|<=M the allowed-force positivity of R_m bounds ||phat(m)||² by C_m phat(m)^*R_m phat(m). At another carrier this is on ker T_m^*, and at zero on the affine-balanced subspace. The defect bound then gives a finite sum bound on ||v(m)||² by C(E+F), even if v itself is not in the allowed subspace. Replace |k|^-s in the paired positive expression by its truncated Mellin integral m_{T,s}(|k|), as in RECTANGULAR_MIXED. The high-frequency contribution cannot increase; at the finitely many low frequencies choose T small so the resulting contribution is an arbitrarily small multiple of E+F, uniformly in z. Apply the scalar one-sided Hardy/Blaschke inequality to each mu_r, with its actual count at most n_r. The integral gives
$$
 \frac1{\Gamma(s)}\int_0^T \frac{u^{s-1}}{e^{n_ru}-1}du
 =n_r^{-s}\zeta(s)(1+o(1)).
$$
The relative error is uniform for n_r>=n0 as n0 tends to infinity; there are finitely many exponents. Combining the bounds with arbitrarily small fixed tolerance gives (3). This proof never divides by a small component of z or a small budget. A zero-budget row contributes zero on both sides. Restricted positivity at all fixed low modes is essential.

Now the exact dual work of a feasible discrete design is <=e^*D_j^-1 e. Its carrier part is z^*R_jz. By (3) it follows for every e that
$$
 \min_{\substack{T_j^*z=e\\ z_r=0\ {\rm if}\ b_r=0}}
 [z^*X(b)z+z^*(R_j+(1-\epsilon)W(n))z]\le e^*D_j^{-1}e .
$$
If the demand has no supported representation the minimum is infinity. By quadratic conjugation this is precisely
$$
 T_j^*U(b,R_j+(1-\epsilon)W(n))T_j\succeq D_j .
$$
Thus the effective lower test retains ALL redundant carrier minimization, not merely the old active kernel.

### 2.2 Uniform grid upper test

For real counts n_r replaced by sufficiently large integers, use independent equal longitudinal grids of equal purchased weight on each row. Assign the required carrier moments z_j separately on each row by demodulated constant forces, with no overlap of distinct carrier residue classes within a row (n_r>2 max|j|). Zero carrier residue is avoided and affine balance holds. At the exact carriers the original blocks R_j are used. At all other harmonics any cross-row alias coincidence is bounded by the separated scaled upper Loewner estimate. The row alias sum is, for fixed j and uniformly in all force directions, bounded above by (1+eps)W_r(n_r). Indeed replace |j+ell n_r| by |ell n_r| using the uniform relative scaled comparison; pair the signs and sum the powers. All aliases are high for large minimum count. The row-diagonal majorant then bounds the work for joint carrier demands; distinct carriers do not collide within any row. Minimize z_j on the supported rows with the shifted compliance to obtain exact dual feasibility if the effective inequalities with (1+eps)W(n) hold. A row of zero budget is omitted. This proves a sufficient grid test without claiming that cross-row aliases are absent.

### 2.3 Count dilation transfers arbitrarily high-order leading excess

Let d_N=floor(sqrt(N)), or any integer sequence tending to infinity with d_N/N->0. In the lower test pad every count to n_r=max(actual count,d_N), so sum n_r<=N+R d_N and (3) applies. The padding is only in the inequality; no physical nodes are added. Define c_-=(1-eps)^(-1/s_-). Then W_r(c_- n_r)<= (1-eps) W_r(n_r) in Loewner order, because each exponent is at least s_- and each coefficient PSD. The effective feasibility just proved implies
$$
 \mathcal V(c_-(N+R d_N))\le K_N .
$$
For rigor restrict the infimum of actual feasible designs to a fixed total budget bound, supplied by the grid construction for large N. For the upper bound take a minimizing effective solution at M=(N-R(d_N+2))/c_+, c_+=(1+eps)^{1/s_-}. Install grid counts max(d_N,ceil(c_+ n_r)); the total is at most N. Monotonicity in count gives (1+eps)W(installed)<=W(n), so the effective solution certifies the actual grid with the same budgets. Thus
$$
 \boxed{\mathcal V(c_-(N+R d_N))\le K_N\le
 \mathcal V((N-R(d_N+2))/c_+).} \tag{4}
$$
For every fixed tolerance these bounds hold for all sufficiently large N. The error is a small *relative change in the count*, not an additive error O(eps N^-s_-). This distinction is essential when the first several coefficients vanish.

### 2.4 Growth bounds and algebraic Puiseux reduction

For large M choose all counts comparable to M. Uniform W=O(M^-s_-) and the strict continuous feasible bbar imply V(M)-K_*=O(M^-s_-): the loss in each continuous matrix at a fixed continuous optimum is O(M^-s_-), uniformly bounded also at zero budgets. Interpolate the optimum toward bbar with weight C M^-s_- and use matrix concavity of the continuous constraints, choosing C large enough to dominate the loss. The alias loss stays O(M^-s_-) uniformly on that compact budget segment.

Conversely each W_r(n_r)>=c M^-s_+ I when 1<=n_r<=M, for a fixed c>0 from H_r,G_rl. If an effective solution b is feasible, b'_r=b_r/(1+c M^-s_+ b_r) is continuously feasible, by replacing W by the smaller common scalar compliance and absorbing it into each purchased spring. This also holds at zero budgets. Hence
$$
 \mathcal V(M)-K_*\ge \sum_r\frac{cM^{-s_+}b_r^2}{1+cM^{-s_+}b_r}
 \ge c' M^{-s_+}.
$$
The last step uses bounded optimal total budgets, sum b_r>=K_*>0 and Cauchy–Schwarz. Thus the excess is strictly positive.

If the powers are rational, all entries of W are semialgebraic functions of positive n: introduce a positive auxiliary variable t with t^q n^p=1 for exponent p/q. The finite complex Hermitian inequalities may be realified or expressed by nonnegative principal minors. The entries of U are rational in b,W with nonvanishing inverse determinant for b>=0 and R_j+W PSD. Use polynomial auxiliary inverse equations if preferred. The graph of the attained minimum in (1) is a first-order formula in real polynomial inequalities: feasibility at a budget plus absence of any feasible smaller budget. The Tarski–Seidenberg quantifier elimination theorem gives a semialgebraic graph. Its fixed real coefficients may include transcendental numbers such as zeta values and exact carrier entries; semialgebraicity over the real field does not require that they be rational.

A positive one-variable semialgebraic function tending to zero admits a leading Puiseux term C t^p with C>0 and rational p>0, where here t=1/M. The function is eventually continuous by semialgebraic monotonicity. The two growth bounds force s_-<=p<=s_+. Standard reference: S. Basu, R. Pollack, M.-F. Roy, Algorithms in Real Algebraic Geometry, 2nd ed., Springer (2006), real closed fields of algebraic Puiseux series and quantifier elimination. For a modern statement on the one-variable germ see "Quantitative approximate definable choices", https://doi.org/10.1007/s00208-025-03128-3 (discussion before Proposition 42). No mechanical result is borrowed from that paper.

Consequently V(M)-K_*=C M^-p(1+o(1)). Insert into (4), multiply by N^p, take liminf/limsup, then eps->0. The lower and upper constants become C c_-^-p and C c_+^p, respectively, and both tend to C. This proves (2) including arbitrary longitudinal layouts. For irrational powers (4) and the polynomial growth bounds still hold, but the rational Puiseux conclusion as stated does not follow.

## 3. Exact algebraic prescription for the exponent and coefficient

This is a finite algebraic characterization, not an elementary universal radical formula. With exactly specified coefficients, eliminate the budget, count and auxiliary variables from (1), including the universal condition that no smaller cost is feasible. Introduce t=1/M and cost excess d=V(M)-K_*. On a sufficiently small positive interval the resulting graph belongs to a selected real algebraic branch P(t,d)=0, with the feasibility and minimum inequalities specifying the branch. The leading nonzero monomials in P(t,C t^p) must have the same smallest exponent. Thus candidate p are slopes obtained from pairs of support exponents (i,k):
$$
 p=\frac{i'-i}{k-k'}>0,\quad
 \sum_{i+pk=\min(i'+pk')} P_{ik}C^k=0 .
$$
Use the sign constraints and the minimal-cost branch to select the admissible positive C; a repeated root may need further Puiseux terms for branch selection. Equivalently solve (1) over the ordered field of algebraic Puiseux series in t, minimize lexicographically in their real ordering, and read the first nonzero coefficient. Tarski–Seidenberg guarantees the finite formulation over exact real constants. Effective computer quantifier elimination requires an appropriate exact coefficient/sign oracle; approximate carrier data alone are not an interval-certified branch selector. Complexity can be very high. No claim of a practical universal polynomial-time method or a closed elementary coefficient for arbitrary geometry is made.

Semialgebraic choice gives a family of minimizing real counts and budgets with Puiseux expansions (after selecting a branch). Their leading terms may have sublinear counts. Through dilation and padding they yield asymptotically optimal actual grids in the sense of (2). The theorem does not assert all optimal arrangements are grids, or determine their subleading count corrections. In particular arbitrary o(1) symbol remainders could change subsequent terms of K_N even though the leading p,C are fixed.

## 4. Physical implications

For fixed fully interior circular disk footprints in parallel isotropic strips, s_-=4 and s_+=6, provided both tangential and normal groups occur, with separated row principal limits and all the finite carrier conditions verified. Therefore the first nonzero global prescribed-row budget excess necessarily has a rational exponent p in [4,6]. It may be selected by a nonlinear degeneracy of the matrix problem; it is not justified to infer p=4 or 6 merely from the existence of those channels. In the curvature example with s=4,t=10 the previously proved p=8 is recovered, lying in [4,10]; this is a different synthetic symbol, not a disk with exponents 4,6. No logarithmic leading factor is possible in the fixed rational-power class under the strict positivity and feasibility assumptions of this theorem. A shrinking footprint, vanishing positive-complement gap or a non-summable point membrane symbol is not in that class. The theorem does not assert such logarithms never occur outside it.

## 5. Optional extension to non-block-diagonal sign sum

The sign-paired block-diagonal condition can be relaxed if a stronger positive-moment certificate holds. For a fixed physical row let S=Gamma_++Gamma_- and label every coordinate by its exponent s_i. Suppose the matrix
$$
 M_{ik}=\frac{S_{ik}}{\Gamma((s_i+s_k)/2)}
$$
is PSD. Use the matrix density diag(u^{(s_i-1)/2}) M diag(u^{(s_i-1)/2}) at u>0. It is PSD and its Laplace integral gives the sign-paired principal matrix. Pair the positive weight moments first, then integrate the scalar Hardy inequality against its positive quadratic form for each fixed z. The truncated density at low frequencies tends to zero in norm, giving the same uniform lower proof. At high frequencies its truncated Laplace integral is smaller in Loewner order than the full density integral. The alias matrix now has entries
$$
 W^{\rm phys}_{ik}(n)=S_{ik}\zeta((s_i+s_k)/2)n^{-(s_i+s_k)/2}.
$$
This is SPD and decreases in n in Loewner order by the positive integral representation W(n)=int density/(exp(nu)-1) du, and is congruence-scaled SPD. The upper grid test holds by the same scaled comparison. For count dilation one can use the representation and a uniform continuity argument instead of a coordinatewise PSD decomposition: after congruence by diag(n^{s_i/2}), the matrices are fixed SPD W0; for c>1, W(n)-W(cn) is SPD since the density is positive on each nonzero direction on a set of positive u measure and the scalar factor decreases strictly. Its relative minimum eigenvalue is independent of n and strictly positive for each c>1. The analogous comparison holds for c<1. Thus choose dilations arbitrarily close to one as tolerance decreases (or first fix c and then choose tolerance). The bounds by min/max powers and semialgebraicity persist, since their averages are rational. The PSD density condition is not implied by Gamma_± SPD, as the counterexample in RECTANGULAR_MIXED §10 shows. No unrestricted sign-even mixed-power theorem is claimed.


## 6. A genuinely fractional exponent from integer port powers: sharp 16/3 example

Here is a full synthetic periodic pencil showing that the rational exponent in (2) is not restricted to the original powers or their integer multiples. In particular the disk-like exponents 4 and 6 can give a first nonzero exponent 16/3 in an abstract coupled carrier design. This is not yet a realization by a specified physical plate assembly.

Take three rows, each with one fast and one slow port, H_r=I, and group coordinates as (fast rows 1,2,3; slow rows 1,2,3). Let
$$
 u=(1,1,1)^T/\sqrt3,\quad v=(1,-1,0)^T/\sqrt2,\quad
 w=(1,1,-2)^T/\sqrt6,
$$
$$
 \omega=(1/2,1/6,1/3),\quad r=(\sqrt{\omega_i})_{i=1}^3,\quad
 \kappa=1/\sqrt6 .
$$
Use two positive carriers (and their conjugates) with
$$
 S_1=\operatorname{diag}(I+ww^T,2I),\quad
 S_2=\operatorname{diag}(2I,2I-rr^T).
$$
Choose T_j=I, any positive definite R_j, D_j=(S_j+R_j)^-1 and positive diagonal exact power tails, gamma_s |m|^-s in all slow ports, gamma_f |m|^-t in fast ports, \(t>4s/3,\ s>1\) rational. Other low noncarrier blocks may be any SPD blocks. The abstract realization is as in SINGULAR_DESIGNS §2: at each harmonic include an independent stable coordinate with observation R_m^{1/2} and unit energy; at carriers include the independent negative amplitudes with observation I. Summability ensures bounded observations. Choose no affine modes in this example, or independent invisible gauges removed from the system. These data obey strict feasibility (small inverse budgets) and all hypotheses of (2).

Use inverse budgets x_i>0 with X repeating diag(x) in each group. At zero alias, testing u in carrier 1 gives sum x<=3, hence sum 1/x>=3, and equality uniquely at x=(1,1,1), which is feasible. Thus K_*=3. Put \(c_s=2\zeta(s)\gamma_s\), \(c_f=2\zeta(t)\gamma_f\). The effective problem (1) now consists exactly of
$$
 I+ww^T-\operatorname{diag}(x_i+c_fn_i^{-t})\succeq0,\qquad
 2I-rr^T-\operatorname{diag}(x_i+c_sn_i^{-s})\succeq0,
$$
and the two inactive blocks \(2I-\operatorname{diag}(x+\text{respective alias})\succeq0\).
The latter have strict margin near x=1 with all n_i large.

**Claim.** With n_i real or integer counts and total at most N, and also for the actual arbitrary-node optimal budget,
$$
 \boxed{
 \lim N^{4s/3}(K_N-3)=
 9\left[\frac{c_s}{\kappa}
       \left(\sum_i\omega_i^{1/(s+1)}\right)^{s+1}
 \right]^{4/3}.} \tag{5}
$$
Every leading-optimal effective count sequence has limiting fractions
$$
 \alpha_i=\omega_i^{1/(s+1)}/\sum_k\omega_k^{1/(s+1)}.
$$
The same count fractions hold for leading-optimal actual layouts by the lower test (3) with padding and tolerance tending to zero, as shown below.

**Lower bound and mechanism.** Put delta_i=1-x_i and define
$$
 A=(\delta_1+\delta_2+\delta_3)/3,\quad
 B=(\delta_1-\delta_2)/\sqrt6,\quad
 C=(\delta_1+\delta_2)/2 .
$$
The capital symbols A,B,C here are scalar design coordinates, not plate elastic moduli or observations. Dropping the positive fast aliases, the carrier 1 fast block in the orthonormal (u,v,w) frame is exactly
$$
 \begin{pmatrix}
 A&B&\sqrt2(C-A)\\
 B&C&B/\sqrt2\\
 \sqrt2(C-A)&B/\sqrt2&1+2A-C
 \end{pmatrix}\succeq0. \tag{6}
$$
Testing r in the carrier 2 slow block gives
$$
 A+\kappa B\ge c_s\sum_i\omega_i n_i^{-s}=:d_N,
$$
since omega_i=u_i²+kappa u_i v_i. By Hölder, d_N>=d_0 N^-s with \(d_0=c_s(\sum\omega_i^{1/(s+1)})^{s+1}\). The upper construction below gives excess O(N^-4s/3). Near-optimal budgets tend to x=1 by uniqueness, and the exact identity
$$
 \sum_i(1-\delta_i)^{-1}-3=3A+\sum_i\delta_i^2/(1-\delta_i)
$$
with A>=0 implies A=O(N^-4s/3), delta_i=O(N^-2s/3). Then B>0 and B>= (d_N-A)/kappa >= c N^-s for large N. From the principal 2x2 block AC>=B² we obtain C>=c' N^-2s/3 (and C=O(N^-2s/3)); B=O(N^-s). Therefore d_N=O(N^-s) and since every omega_i>0, all count fractions are bounded away from zero. In particular if any ratio tends to zero its scaled cost cannot stay bounded.

Eliminate the last, uniformly positive diagonal of (6). It gives the exact constraints
$$
 A-\frac{2(C-A)^2}{1+2A-C}\ \ge\
 \frac{B^2(1-(C-A)/(1+2A-C))^2}
      {C-B^2/[2(1+2A-C)]}.
$$
The denominator is positive along the above sequences for large N. Expanding with the established scales, not with an assumed regular Taylor branch, yields
$$
 A\ge 2C^2+B^2/C+o(N^{-4s/3}).
$$
Moreover \(\sum\delta_i^2=6C^2+o(N^{-4s/3})\), since delta=(C+sqrt(6)B/2,C-sqrt(6)B/2,3A-2C). Hence for any subsequence with positive fractions alpha and C N^{2s/3}->c>0,
$$
 \liminf N^{4s/3}(K_N-3)\ge 12c^2+3[D(\alpha)/\kappa]^2/c,\quad
 D(\alpha)=c_s\sum_i\omega_i\alpha_i^{-s}.
$$
Minimizing in c gives \(c=(D(\alpha)/\kappa)^{2/3}/2\), with value \(9(D(\alpha)/\kappa)^{4/3}\). Minimizing in alpha gives d_0 and the asserted fractions. This is a curvature and semidefinite tangency mechanism: the slow constraint forces B of order N^-s, the PSD cross work costs A>=B²/C, and the objective/Schur curvature costs C². Balancing these gives the fractional exponent 4s/3, rather than 2s.

**Upper bound.** Fix any positive fractions alpha and counts with n_i/N->alpha_i; write d_N for their exact slow weighted alias sum. Choose
$$
 B=d_N/\kappa + L_0 N^{-4s/3},\quad
 C=(D(\alpha)/\kappa)^{2/3}N^{-2s/3}/2,\quad
 A=(2C^2+B^2/C)+\varepsilon N^{-4s/3}.
$$
For each fixed eps>0 the carrier 1 matrix (6) has positive Schur complement for large N, with its smallest eigenvalue bounded below by a positive multiple of eps N^-4s/3: the upper-left Schur excess is eps N^-4s/3+o(N^-4s/3), the second diagonal is comparable to C, and their off-diagonal elimination multiplier B/C tends to zero. The fast aliases are O(N^-t)=o(N^-4s/3), hence do not spoil stability. In carrier 2 the slow matrix is \(I-rr^T+\operatorname{diag}(\delta_i-c_sn_i^{-s})\). On r its excess is \(A+\kappa B-d_N=A+\kappa L_0 N^{-4s/3}\). Its complement remains bounded below by a positive constant, and its off-diagonal block has norm O(N^-2s/3); thus its Schur correction is bounded by a fixed multiple of N^-4s/3. Choose L_0 positive and sufficiently large (depending on alpha), which does not change the leading B, so the slow block is PSD. Inactive blocks retain margin. The cost tends at scale N^4s/3 to the lower coefficient plus 3eps; let eps->0 and choose the optimal fractions. This proves (5) for the effective problem, and (2) transfers it to arbitrary actual layouts.

For the actual count statement use the lower one-carrier test (3) with each count padded to max(n_i,floor(sqrt N)). It replaces c_s by (1-eps)c_s in d_N without weakening the continuous fast PSD constraint. The same lower argument forces all fractions positive and gives the coefficient at least \(9[(1-\epsilon)D(\alpha)/\kappa]^{4/3}\). Let eps->0 along any subsequence of a leading-optimal design. Strict convexity of sum omega_i alpha_i^-s implies its unique optimum fractions; padding changes fractions by o(1). This establishes the count statement without asserting exact finite-N optimal grids.

For s=4 and t=6 choose gamma_s=1/[2 zeta(4)] so c_s=1 (a synthetic normalization). Then p=16/3, and (5) is a completely explicit closed expression using fifth roots and a 4/3 power. It is a counterexample to a universal "choose one of 4 or 6" rule for multirow designs. In contrast, the one-row theorem of RECTANGULAR_MIXED retains its first-active-power rule. The abstract model uses a common purchased shape on each station, not independently adjustable fast and slow stiffness. Establishing actual thin-walled geometry with these active spaces is a separate mechanical realization problem.

## 7. Which asymptotic information is universal?

The leading equivalence (2) determines a first nonzero exponent and coefficient, including degenerate cases of arbitrarily small first-scale sensitivity. It does not guarantee a full Puiseux series for the original discrete optimum: the high-frequency relative error can be e.g. O(1/log |m|) and then the next term need not be algebraic. Even the scalar row can exhibit an N^-s/log N correction if the tail is modified accordingly; the theorem here makes no claim of its exact next coefficient. The semialgebraic effective problem itself has a Puiseux expansion, but transferring more than its first nonzero term would require quantitative high-frequency remainder and stronger grid/sampling comparisons. Likewise the quadratic exposure result for free transverse location in VECTOR_FREE_CONTACT §7 does not automatically extend (2) to all higher-order free-location degeneracies: small shifts of the continuous optimum and newly purchased auxiliary locations may change the effective tangent problem. Contact requires the admissible-variation and complementary-minimum hypotheses of that file.


## 8. Retaining soft complementary modes: uniform reduction without inverse small gaps

A closing gap in the elastic complement cannot be handled by pretending its inverse stays bounded. There is, however, a useful extension when the closing gap involves only finitely many modes in finitely many harmonics. This section supplies an independent uniform comparison under stronger finite-frequency force positivity. It is not a general theorem for infinitely many soft modes.

Allow a parameter tau (e.g. target or geometry) and split the translation-invariant target space into a finite retained space E_tau and a complementary space F_tau, orthogonal for Q_tau. Retain every potentially soft mode, including positive ones, in the same finite set of harmonic carriers j. On the retained carrier let the actual target matrix be L_j(tau), Hermitian of any inertia, including zero eigenvalues. Use the observation T_j(tau) with no necessary full column rank. On the remaining F_tau assume uniform coercivity in its energy norm, bounded observations and the uniform separated scaled principal and sign-pair assumptions of §1. The finite retained space and port dimensions and carrier indices are fixed. At any zero harmonic either retain all relevant relative affine amplitudes as another carrier or eliminate them via the force balance as in MULTIROW (in the latter case no retained carrier at zero). Common invisible gauges are removed. When zero is retained there is no eliminated affine force constraint on those same amplitudes.

The extra low-mode assumption for this extension is that at each fixed finite harmonic m the complementary compliance R_m is uniformly strictly positive on **all** force directions allowed by the eliminated affine balance, including at retained carriers (other than the selected carrier when applying the lower test). This is stronger than positivity only on zero-demand force subspaces at other carriers. It cannot be inferred just from coercivity of the remaining F_tau; it requires sufficient observation of that complement. Uniform boundedness of the retained matrices and shapes and of the fixed-mode complementary data is assumed. The budget bound used in §2.1 is taken uniform for the designs considered.

With these conventions, the exact continuous condition is
$$
 L_j+T_j^*U(b,R_j)T_j\succeq0 ,
$$
and define \(\mathcal V_\tau(M)\) by (1) replacing its constraints by
$$
 L_j+T_j^*U(b,R_j+W(n))T_j\succeq0 . \tag{7}
$$
No inverse of L_j is taken, so zero or small retained target eigenvalues do not cause a singular algebraic formula.

**Uniform comparison.** For every tolerance eps>0, all sufficiently large padded counts and bounded budgets, the lower effective test with (1-eps)W is necessary for actual feasibility, and the upper grid test with (1+eps)W is sufficient. Consequently (4) holds for K_N(tau) and V_tau with a uniform sufficiently large N whenever the finite effective near-optima and the actual near-optima involved in the comparison have a uniform budget bound. For fixed data and an attained finite continuous optimum, a strictly feasible finite budget in (7) at W=0 suffices for such a bound. Uniform strict feasibility and bounded carrier/port data suffice for parameter families. A physical ceiling can fail strict feasibility, so a uniform bounded-budget assertion is not automatic near that ceiling.

Proof: eliminate F_tau by completing squares. The exact effective spring penalty on a retained displacement a=(a_j) is
$$
 \mathcal P_N[a]=\sup_{p}
 [2\Re\sum_j \widehat p(j)^* T_j a_j
 -\sum_{ri}\|p_{ri}\|^2/k_{ri}
 -\sum_m\widehat p(m)^*R_m\widehat p(m)] ,
$$
with only the eliminated affine force balance on p. Stability is \(\sum_j a_j^*L_j a_j+\mathcal P_N[a]\ge0\) for all retained amplitudes. For the lower necessary condition take a supported at one carrier j. Now p in the supremum has arbitrary other carrier moments, not necessarily zero-demand moments. The strengthened positivity assumption allows the uniform low-frequency step of §2.1 for these arbitrary forces. Apply (3) with z=phat(j), and maximize over all supported z, relaxing any remaining affine restriction on that carrier if necessary (the convention above ensures none on a retained carrier). This yields
$$
 \mathcal P_N[a]\le a_j^*T_j^*U(b,R_j+(1-\epsilon)W(n))T_j a_j .
$$
Necessity of each matrix condition follows without requiring L_j negative definite or inverting it. For the upper construction take equal grids, and use independent demodulated forces at each carrier as in §2.2, now as a restricted family in this supremum, rather than as a dual for -L_j. Their exact carrier values are independent; the separated majorant bounds their work by the sum of their supported row compliance works with (1+eps)W. Maximization over all z_j then gives
$$
 \mathcal P_N[a]\ge\sum_j a_j^*T_j^*
 U(b,R_j+(1+\epsilon)W(n))T_j a_j .
$$
This proves sufficiency for the entire retained space including cross-carrier combinations. The count dilation proof is identical, and its uniform cutoff uses only the complement force coercivity and summable principal tails, not a retained eigenvalue gap.

This comparison is valid for arbitrary varying tau satisfying the uniform assumptions. It does not by itself imply a relative equivalence of excess along a joint parameter/count transition where the continuous optimum, its scale or strict feasibility may change. For example an inactive retained direction may reach a threshold at exactly a particular count. The count dilation changes count but holds tau fixed; transferring a small joint leading term requires uniform continuity of the rescaled effective value under that dilation. For fixed tau with nonzero unstable retained directions, strict continuous feasibility and rational powers, the proof of positive growth and Puiseux applies as in §2.4: a positive continuous budget is necessary, and replacing a scalar alias by the smaller effective b' gives the same positive budget difference. If there are no unstable directions, zero springs may be feasible at all N, and a positive leading coefficient is not asserted.

**Elementary visibility obstruction.** Let a single scalar port observe two retained amplitudes by T=(1,1) and let \(L=\operatorname{diag}(-d,\varepsilon)\), \(d,\varepsilon>0\). Write u=U(b,R+W)>=0 for its effective stiffness. Then stability of the entire retained two-dimensional block requires
$$
 \begin{pmatrix}u-d&u\\u&u+\varepsilon\end{pmatrix}\succeq0,
 \qquad \det=-d\varepsilon+u(\varepsilon-d).
$$
If \(\varepsilon\le d\), no finite u can stabilize the block (at equality the dark vector has zero energy but nonzero cross work). If \(\varepsilon>d\), the exact condition is \(u\ge d\varepsilon/(\varepsilon-d)\), which also ensures the first diagonal is positive. Thus near a closing positive target gap, simply projecting out the positive mode would predict the incorrect threshold u>=d. For R+W>0, u has the ceiling 1/(R+W); the required threshold may exceed it even when epsilon>d. This is a full retained two-mode result rather than a divergent complement inverse. It illustrates the additional visibility and feasibility obstructions; it is not the physical two-cover model of TWO_MECHANISMS.

## Mechanical realization continuation

MECHANICAL_REALIZATION §1 derives a necessary loss-of-strict-complementarity condition for an intermediate leading exponent, §§2–6 solve a concrete shifted two-plate vector model with global free location and fixed-e powers 4 or 6, and §7 gives an explicit local derivative sufficient criterion and sharp coefficient for a 4s/3 leading law in a three-row prescribed system. The previous abstract 16/3 example remains valid but is not a certified physical plate geometry. The new joint eccentricity/count 16/3 law is a distinct varying-geometry limit, not a fixed-section realization.

## Fixed continuum realization

INVERSE_MECHANICAL provides a full-domain fixed six-strip hybrid continuum for the fractional 16/3 law, with permanent elastic lever beds and compound stations. The two independent critical blocks occur at the same harmonic, so the derivative proof applies blockwise. The construction is not an ordinary screw-only unsupported section. PRESTRESSED_DISK_SYMBOL corrects the full translational-stress membrane principal constants; abstract leading-equivalence proof is unaffected.

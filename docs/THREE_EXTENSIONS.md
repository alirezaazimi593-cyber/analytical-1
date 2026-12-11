# Three analytical extensions after the free-placement theorem

## 1. Vector screws and the role of active contact

Consider one prescribed periodic row of independent screws. A node of purchased stiffness $k_i$ has physical matrix $k_iH$, with fixed positive definite $H$ in specified port units. All components of a screw share its station. Assume the carrier matrices $T_j$ are square and invertible, with affine force balance and positive complementary blocks as in [the matrix proof](MULTIROW.md), but suppose the row symbol is genuinely matrix-valued: $|m|^s R_m\to\Gamma>0$, $s>1$. The components can interact even in the principal symbol. Put
$$
 A_j=T_jD_j^{-1}T_j^*-R_j,\quad S_j=H^{1/2}A_jH^{1/2},\quad
 a=\min_j\lambda_{\min}(S_j)>0,\quad V=H^{1/2}\Gamma H^{1/2}.
$$
Let $P_j$ project onto the eigenspace of $S_j$ at $a$; include only carriers for which this space is nonzero. The exact leading excess of the optimal budget over arbitrary longitudinal layouts is
$$
 \lim N^s(B_N-a^{-1})
 =2\zeta(s)a^{-2}\max_j\lambda_{\max}(P_j V P_j|_{\operatorname{ran}P_j}).
$$

**Proof.** For a fixed carrier total $z$ the spring work is at least $z^*H^{-1}z/B$ by weighted Cauchy–Schwarz. Apply the two one-sided Hardy inequalities to each coordinate of the demodulated forces multiplied by $\Gamma^{1/2}$. Their site set is common to all coordinates. The truncated moment minorant in the matrix proof applies in Loewner order also on the affine-balanced zero-frequency subspace. Thus $B^{-1}I\preceq S_j-\delta_N^-V$ with $\lim N^s\delta_N^-=2(1-\epsilon)\zeta(s)$ for any fixed tolerance $\epsilon>0$. On the equal grid the exact extra complementary block is $\sum_{\ell\ne0}R_{j+\ell N}=2\zeta(s)N^{-s}\Gamma+o(N^{-s})$ in norm, simultaneously on the finite carrier set. Different carriers occupy disjoint residue classes. For a minimum eigenvalue $a$ of a fixed finite matrix $S$, min–max gives $\lambda_{\min}(S-hV)=a-h\lambda_{\max}(PVP|_{\operatorname{ran}P})+O(h^2)$: eliminate the complementary eigenspace, whose inverse stays bounded by its fixed gap. If the eigenspace is the whole space the formula is exact. The inactive carriers have a strict margin. Taking the reciprocal and then $\epsilon\downarrow0$ proves the result, including multiple active polarizations. For $s=3$ it is a vector cubic law. Mixed-order membrane and normal symbols, independently oriented ports at each station and vanishing footprint limits do not satisfy this hypothesis in general.

**Active-contact comparison.** For homogeneous linearized gap constraints $Lu\ge0$, set $X=\ker L$. For any design and fixed target, stability on the whole space implies stability on the cone, which implies stability on $X$. Consequently the optimal budgets satisfy $B_{N,X}\le B_{N,\mathcal K}\le B_{N,V}$ for the same candidate designs. If both bilateral bounding problems have the same continuous budget and leading coefficient, the cone has that coefficient by squeezing. There is a stronger exact case: if the negative spectral space of the *designed* target form contains a vector whose gap has one sign everywhere, a sign choice gives an admissible negative-energy field. In particular for a single scalar homogeneous gap constraint every line has an admissible orientation and the bilateral and unilateral budgets agree for every count. Multiple gap constraints can defeat this argument: on the positive quadrant the matrix with diagonal 1 and off-diagonal 2 is copositive and has eigenvalue -1. The two-plate surface cone has many constraints and its onset budget already differs from the bilateral one. The vector coefficient above therefore supplies no unconditional coefficient for that active surface.

## 2. A quantitative imbalance bound for the two edge reactions

Use the fixed two-row surface problem and strict geometry inequality of [the affine contact proof](CONTACT_AFFINE.md). Use $G=1$ throughout, denote its limiting minimum row energy by $T_0$, and write a global minimizer as $v=e+a+f$ (free critical component, affine component, stable complement). Constants below are for a fixed section and clearance. Then
$$
 \|f\|_{H^2}=O(\Lambda),\qquad
 |M_+-M_-|=O(\Lambda^{3/2}).
$$

**Proof.** Set $x=\|f\|_{H^2}$. Coercivity and comparison with the base field give $cx^2\le\Lambda(T_0-T[v])$. Correct $e+a$ by a constant opening of size $\|C_\Omega f\|_\infty\le Cx$. This yields a feasible reduced field with geometric work $1-G[f]=1-O(x^2)$ by orthogonality. Its row energy differs from $T[v]$ by at most $Cx$ because all row traces are bounded in norm and $x\to0$. By reduced optimality its row energy is at least $T_0(1-O(x^2))$. Substitution gives $cx^2\le C\Lambda(x+x^2)$, hence $x=O(\Lambda)$. The normalized corrected reduced field has row-energy excess $O(\Lambda)$. The strict quadratic penalty on $|a_A|^2$ in the equality-case proof gives $|a_A|=O(\sqrt\Lambda)$ for its antisymmetric wave amplitude.

For that field the two affine endpoint lower bounds $|z_\pm|$ differ from the normalized symmetric base opening by $O(\sqrt\Lambda)$ after phase alignment. In fact replacing the affine endpoints by these lower bounds in the row energy still gives the reduced algebraic lower bound $T_0$ by the endpoint inequality in the companion proof, whether or not this replacement is feasible inside the overlap. Increasing either endpoint above its bound increases the sum of squared row openings with derivative bounded below by a positive constant for small $\Lambda$, since both endpoint lower bounds tend to the same positive opening. Hence the excess of each endpoint above its lower bound is $O(\Lambda)$. The two affine row values consequently differ by $O(\sqrt\Lambda)$. Longitudinal averaging eliminates the wave, the correcting constant cancels in the difference and the omitted stable field contributes $O(\Lambda)$. Thus $I_2-I_1=O(\sqrt\Lambda)$ and the exact force identity below proves the claim.

In particular, with $\rho=1-2\epsilon/o$,
$$
 M_\pm={\Lambda\over2}\big[I_1+I_2\ \pm \rho(I_2-I_1)\big].
$$
For the second-order problem it is convenient to rescale the eigenfield so $I_1+I_2=2L\Delta_0$ exactly. The positive leading sum makes this normalization legitimate. In these units a finite second-order antisymmetric coefficient exists **if and only if** $(I_2-I_1)/\Lambda$ has a finite limit $J$. The two coefficients of $\Lambda^2$ then equal $\pm\rho J/2$. On an exactly reflection-symmetric branch both vanish in this normalization. The coefficient of $d^2$ additionally involves the $\Lambda(d)$ expansion, and the regular curvature still enters the physical width. The bound just proved leaves room for a fractional-order imbalance; it neither proves such an imbalance occurs nor proves $J$ exists for all global minimizers.

## 3. A finite analytic test for each four-angle decimal bracket

Use the positive compact sector operator $T$ in [the first-load certificate](SPECTRAL_CERTIFICATES.md). Let $m_k=\operatorname{tr}T^{p+k}$ for $k=0,1,2,3$, $p\ge2$, and form
$$
 H_0=\begin{pmatrix}m_0&m_1\\m_1&m_2\end{pmatrix},
 \qquad H_1=\begin{pmatrix}m_1&m_2\\m_2&m_3\end{pmatrix}.
$$
Let $r$ be the larger generalized eigenvalue of $(H_1,H_0)$ on the range of $H_0$. For full rank it is the larger root of the explicit quadratic $\det(H_1-rH_0)=0$. Then $r\le\mu_1=1/\sigma_1$. Indeed the quotient for polynomial $P(x)=a+bx$ is the average of $x$ under the positive weights $\mu_i^p|P(\mu_i)|^2$. Maximizing includes $P=1$, so $1/r$ improves or equals the earlier upper load bracket. In rank one all positive $\mu_i$ coincide and $r=m_1/m_0$ is exact. A zero moment indicates an empty positive spectrum.

A complementary finite test uses $E_p=(m_0^2-\operatorname{tr}T^{2p})/2$. It bounds $\mu_2$ (counting multiplicity) above by $\beta=E_p^{1/(2p)}$, because $E_p=\sum_{i<j}(\mu_i\mu_j)^p\ge\mu_2^{2p}$. Put $u=m_1/m_0$, $v=m_2/m_0-u^2$. If $u>\beta$, the top eigenvalue is isolated and
$$
 r\le\mu_1\le U=\min\{m_0^{1/p},\,u+v/(u-\beta)\}.
$$
To verify the second upper bound average $(\mu_1-x)(x-\beta)$ with weights $x^p/m_0$. Every summand is nonpositive. Expanding gives $(\mu_1-u)(u-\beta)\le v$. When the gap test fails, $m_0^{1/p}$ remains an upper bound. Do the calculation within individual symmetry sectors so that symmetry-forced multiplicity between sectors does not spoil the test.

To certify a quoted open bracket $(a,b)$, it suffices to show $U<1/a$ in every retained sector, $r>1/b$ in at least one sector, and that the discarded harmonics have loads above $a$. Apply this with $(65.34439913,65.34439914)$ MPa for the co-located model and $(92.994687,92.994688)$ MPa for the separated composite model. The relevant screens start at longitudinal indices 7 and 8 respectively. These tests involve only unloaded Green traces, their finite products and a quadratic radical. No sector moments for those endpoint comparisons are supplied in the recovered data; the displayed inequalities are a certificate criterion, not certified decimal loads.

**Continuation.** FIVE_STEPS resolves the second edge-mass expansion under the strict odd-sector gap. CONTACT_DISCRETENESS extends the fixed-target cost to the surface cone in that near-onset model. RECTANGULAR_MIXED gives the fixed-disk mixed-power principal symbol and a sharp theorem for block-separated tails; the genuinely coupled mixed-order case is treated in RECTANGULAR_MIXED §§4–9 under its additional hypotheses.

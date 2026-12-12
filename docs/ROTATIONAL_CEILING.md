# Compatible-ceiling asymptotics of the rotational limit

The coefficient below uses only the compatible transfer solution and a finite matrix. This evaluates the singular part of the macroscopic input to [H8–H9](SHARP_CRITICAL_CAPACITY.md). The limit concerns the edge-zero cone of [S2](SINGULAR_CLEARANCE_LAW.md). It must be taken **after** the clearance limit in S7 or the count limit in H9.

## 1. A finite spectral coefficient

Use the identical periodic sheets, the original energy convention, fixed prestress and clamped-gap screen S1. Set $Q_C=B-\sigma_C G$ and let $X$ be the linear space of full periodic $H^2$ pairs with zero gap at both overlap boundaries, modulo common affine motions. Retain the whole nonpenetration cone in $X$ when minimizing. Let $P u=(g_y(x,0),-g_y(x,o))$ and let $E_C$ be the full first compatible eigenspace. It is finite dimensional. Its members contain only the first longitudinal harmonic, since the constant transverse cosine bounds $\sigma_C$ by $D_s q^2/t$, higher harmonics satisfy the completed-square bound and the zero harmonic has no geometric work.

For $e\in E_C$ write $M_L(e),M_R(e)$ for the **per-sheet** moments $D_s(w_{yy}+\nu w_{xx})$ on the overlap side of the two cuts, viewed as functions of $x$. Put $\mathcal M e=(M_L(e),-M_R(e))$. For every $v\in X$ the bilinear form satisfies
$$
 Q_C(e,v)=\langle\mathcal M e,Pv\rangle_{L^2(dx)}. \tag{R1}
$$
Indeed the compatible equation holds piecewise, the outer edges are free and the wing moment and shear are twice the individual overlap values at the cuts. Shear cancels since the two displacement traces agree there. At the left cut the slope terms are $M_L(2v_{1,y}-v_{1,y}-v_{2,y})$; at the right they are $M_R(v_{1,y}+v_{2,y}-2v_{2,y})$. The latter is minus the right moment times the inward gap derivative. This checks the signs for $g=w_1-w_2$. Integration by parts extends by trace continuity.

Choose any real basis $e_i$ of $E_C$. Form $U_{ij}=G(e_i,e_j)$ and $V_{ij}=\langle\mathcal M e_i,\mathcal M e_j\rangle$. The exact leading coefficient is
$$
 \boxed{\mathcal C=\tfrac12\lambda_{\max}(V,U).} \tag{R2}
$$
Each component of $\mathcal M e$ changes sign on translation by $L/2$, so $\|(-\mathcal M e)_+\|^2=\|\mathcal M e\|^2/2$. This factor is due to unilateral contact. With signed slopes the factor would be one. The finite generalized eigenvalue handles any multiplicity in the first transverse level, including the phase pair.

For the simple even transverse solution of [E1–E3](EDGE_CLEARANCE_TRANSITION.md), use $e=W(y-o/2)\cos(qx)$ with the stated continuation to the wings. With $n(s)$ the sheet multiplicity and $a_0=b-o/2$,
$$
 \boxed{\mathcal C=\frac{L M_C^2}{2G[e]}
 =\frac{M_C^2}{tq^2\int_{-a_0}^{a_0}n(s)W(s)^2\,ds}.} \tag{R3}
$$
Here $M_C$ is the amplitude in E3, not the doubled wing moment. The normalization cancels. If several transverse modes tie, retain the nullspaces for both parities of E2 (odd initial columns $e_2,e_4$ in the four-state notation), using the smallest compatible root. All products of transfer fields can be integrated by the matrix exponential: for state generator $T$, integrate $\exp(s(T\otimes I+I\otimes T))$ using the upper-right block of the exponential with that generator in the top left, identity in the top right and zeros below. This formula does not require an invertible Kronecker sum.

## 2. Expansion with a controlled order of remainder

As $k\to\infty$ in the rotational problem,
$$
 \boxed{F_s(k)=\sigma_C-\mathcal C/k+O(k^{-2}).} \tag{R4}
$$
The coefficient has units stress times force since $k$ is in N. The remainder constant is for the fixed geometry.

**Lower stress bound.** On $\ker P\subset X$ the overlap gap is clamped. The mean/gap splitting of S2 gives $Q_C\ge0$ with kernel precisely $E_C$, since the clamped gap part is strictly positive for every nonzero gap. On $X$ the elastic form is coercive modulo the common gauge: the two zero traces fix both relative affine terms. There is a finite $k_0\ge0$ such that
$$
 Q_C[v]+k_0\|Pv\|^2\ge0\quad
 (v\in X,\ G(v,E_C)=0).
$$
Otherwise take $B[v_j]=1$, $G(v_j,E_C)=0$ and $Q_C[v_j]+j\|Pv_j\|^2<0$. Boundedness, compactness in $H^1$ and weak trace convergence give a limit in $\ker P$ with $G[v]\ge1/\sigma_C$, $B[v]\le1$ and the same orthogonality. This contradicts the kernel characterization.

For normalized admissible $u=e+v$ use the $G$-projection onto $E_C$. Then $G[e]\le1$, $Pu=Pv\ge0$. By R1 and completion of squares, for $k>k_0$,
$$
 Q_C[u]+k\|Pu\|^2\ge
 2\langle\mathcal M e,Pu\rangle+(k-k_0)\|Pu\|^2
 \ge-\mathcal C/(k-k_0).
$$

**Upper stress bound.** Choose a maximizing $e$ in R2 with $G[e]=1$ and $f=(-\mathcal M e)_+$. Each component belongs to periodic $H^1$ by truncation. A nonnegative full-domain lift with $Pv=f$ is available even at the zeros of the truncated cosines. At each edge, in inward coordinate $y$, take gap
$$
 \gamma(x,y)=\chi(y)y\,P_y f_i(x)
$$
with the positive periodic Poisson operator of H3, a smooth nonnegative cutoff equal to one near the edge and supported in $y<o/3$. Decrease sheet 2 at the left edge and increase sheet 1 at the right, leaving the crossing sheet unchanged in each neighborhood. These fields belong to $H^2$: a nonzero frequency $\xi$ has factor $y e^{-|\xi|y}$, whose squared order-two derivative terms integrate to at most $C|\xi|$ before cutoff. Lower derivatives and cutoff terms are bounded by $C(1+|\xi|)$, also covering the mean. The trace of the inward derivative is $f_i$, and the two lifts have disjoint supports. Thus $v\in X$ with nonnegative gap everywhere. Testing $e+v/k$ gives
$$
 \frac{Q_C[e+v/k]+k\|P(e+v/k)\|^2}{G[e+v/k]}
 =\frac{-\mathcal C/k+Q_C[v]/k^2}{1+2G(e,v)/k+G[v]/k^2}.
$$
This proves R4. If $\mathcal C=0$, the lower bound and compatible trial give $F_s(k)=\sigma_C$ for all $k>k_0$.

## 3. Inverse consequences and order of limits

For $\mathcal C>0$ (in particular the nonzero-moment class E4), put $\Delta_C=\sigma_C-\sigma\downarrow0$. The lift above gives strict loss at every finite $k$ by using an arbitrarily small positive multiple of $v$. Thus the root tends to infinity and R4 inverts to
$$
 \kappa_\star(\sigma)=\frac{\mathcal C}{\Delta_C}+O(1),\qquad
 \rho_c(\sigma)=\frac{\pi D_s}{L A\mathcal C}\Delta_C+O(\Delta_C^2). \tag{R5}
$$
For the extreme-row budget and count, S7 and H9 yield the elementary iterated limits
$$
 \boxed{\begin{aligned}
 \lim_{\sigma\uparrow\sigma_C}\Delta_C
  \lim_{\epsilon\downarrow0}\epsilon^2 K_R^\star(\sigma,\epsilon)
  &=2L\mathcal C,\\
 \lim_{\sigma\uparrow\sigma_C}\Delta_C
  \lim_{\epsilon\downarrow0}\frac{N_{\min}(\epsilon,\sigma)}{\log(L/\epsilon)}
  &=\frac{2L A\mathcal C}{\pi D_s}.
 \end{aligned}} \tag{R6}
$$
Equivalently after H2 the optimal deficit is $\mathcal C(\kappa^{-1}+r)+O((\kappa^{-1}+r)^2)$ as the effective compliance subsequently vanishes. These statements do not interchange the microscopic limit with a moving stress. At fixed positive clearance the invisible subspace and the edge-zero cone have different constraints. R4 does not assign an exponent to the fixed-clearance inverse budget near its own ceiling.

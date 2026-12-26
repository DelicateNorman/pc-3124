---
title: "Sharp boundary continuity for every optimal heat-loss window"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-3124, question (2)"
---

# Result

Let $\Omega\subset\mathbb R^3$ be bounded, smooth and connected with connected boundary $S$. Write $\sigma$ for surface area, $s=\sigma(S)$ and $T$ for Sobolev trace. For a measurable $D\subset S$ put
$$
 \lambda(D)=\min_{\substack{0\ne v\in H^1(\Omega)\\Tv=0\ {\rm a.e.\ on}\ D}}
 \frac{\int_\Omega|\nabla v|^2}{\int_\Omega v^2},\qquad
 F(a)=\min_{\sigma(D)=a}\lambda(D),\qquad 0<a<s.
$$

**Theorem.** For every minimizing $D$, the positive $L^2$-normalized eigenfunction $u$ has a representative in $C^{0,1/2}(\overline\Omega)$. The norm is bounded uniformly for $a$ in compact subintervals of $(0,s)$. Moreover,
$$
 \{p\in S:u(p)=0\}=\operatorname{supp}(\sigma|_D),
$$
and this set agrees with $D$ up to a null set. For each such $u$, even its boundary restriction fails to be $C^{0,\gamma}$ for every $\gamma>1/2$ up to and including one.

In particular the answer to question (2) of [PC-3124](https://openrsi.foundation/openrsi-physics/commons/p/PC-003124/) is yes. Smooth convex rooms have connected boundary. The argument requires no prior regularity at all of the interface of the window. We also obtain local semiconcavity and strict increase of $F$. We do not settle connectedness of the minimizing support or placement relative to curvature maxima.

For context see the mixed eigenvalue problem in [1] and the earlier report [2]. Burchard and Denzler [3, Theorem 5.3] proved continuity of the optimal value. Their discussion in §5 illustrates the difficulty of continuity of eigenfunctions for general windows. The small-patch expansion in [4] treats prescribed shrinking patches. Here the key is to use the optimal value as an area penalty for arbitrary local replacements.

# Area variation without regularity of the window

Let $\lambda_{\rm all}$ denote the first fully Dirichlet eigenvalue. Then
$$
                 0<F(a)<\lambda_{\rm all}.                           \tag{1}
$$
For completeness, take a minimizing sequence of windows and their nonnegative normalized eigenfunctions $u_j$. They are bounded in $H^1$. Extract a weak limit $u$, with strong convergence in $L^2(\Omega)$ and strong trace convergence in $L^2(S)$ by compactness. Pass to a weak-star limit $\rho$ of the window indicators in $L^\infty(S)$. Then $0\le\rho\le1$, $\int_S\rho\,d\sigma=a$ and $\int_S \rho |Tu|^2\,d\sigma=0$, since the trace squares converge in $L^1$. The trace therefore vanishes on a measurable set of area at least $a$. Taking a subset of area $a$ proves attainment by lower semicontinuity. The minimum is positive since no nonzero constant is admissible. For the strict upper bound choose a window leaving a relatively open patch free. Equality would make the fully Dirichlet ground state a minimizer for this window, hence Neumann on the patch, contradicting the Hopf lemma. Positivity in the interior follows from the strong minimum principle for the nonnegative ground state.

Let $I$ be a compact interval in $(0,s)$. The function $F$ is nondecreasing by taking subsets. Consider all weak-star limits $\rho$ of indicators of optimal windows with areas in $I$, including the indicators themselves. This closure is compact and metrizable because $L^1(S)$ is separable. **No such limit is a constant.** Indeed, a constant would be positive. The same compactness argument would give a normalized limit with zero trace everywhere and energy at most $F(\max I)<\lambda_{\rm all}$.

For every such $\rho$ some smooth tangential vector field $V$ on $S$ satisfies
$$
                  \int_S \rho\,\operatorname{div}_S V\,d\sigma>0 .
$$
Otherwise, testing both signs gives distributional gradient zero, implying constancy on the connected surface. By compactness and continuity of these linear tests a finite list of fields suffices, with a common strictly positive lower bound on the largest test. Extend the fields smoothly to $\overline\Omega$, tangent on the boundary, with flows $\Phi_t$ preserving the room.

For an optimal $D$ of area $a\in I$, choose a field with the stated lower bound. The area
$$
 A_D(t)=\sigma(\Phi_t D)=\int_D J_S\Phi_t\,d\sigma
$$
has derivative at zero given by this test for $\rho=\mathbf1_D$, and uniformly bounded first and second derivatives for small times. Thus it has an inverse $t=t_D(h)$ giving $A_D(t)=a+h$ for all sufficiently small $|h|$, with $t_D(0)=0$ and uniform first and second derivative bounds. All uniformities follow from the finite list and smooth Jacobians.

Transport $u$ by $\Phi_t^{-1}$. This preserves the almost-everywhere trace condition on the transported window. Its Rayleigh quotient $R_D(t)$ has uniform first and second derivative bounds by change of variables. The numerator integrates the squared gradient against a smooth matrix depending on the flow, the denominator integrates $u^2$ against a Jacobian uniformly bounded away from zero, and $\int|\nabla u|^2\le\lambda_{\rm all}$. Thus
$$
 F(a+h)\le R_D(t_D(h)),\qquad R_D(0)=F(a).
$$
Applying the estimate in both directions gives a Lipschitz bound for nearby $a,a+h\in I$. Adding it at $h$ and $-h$ gives $F(a+h)+F(a-h)-2F(a)\le C_I h^2$, hence local semiconcavity by the midpoint inequality.

We also record **saturation**. If the trace zero set of an optimal $u$ had area larger than $a$, then around every boundary point a neighborhood could be omitted while still choosing an area-$a$ window in the zero set. For each such choice $u$ attains the minimum. It therefore satisfies the weak eigenvalue equation with unrestricted tests supported in that neighborhood. Together with the interior equation and a partition of unity this gives the global Neumann equation. Testing with one contradicts $F(a)>0$ and positivity. The trace zero set thus has area exactly $a$. If $F(b)=F(a)$ for $b>a$, an optimal state at $b$ would be optimal on any area-$a$ subset of its window, contradicting saturation. This proves strict increase.

# Half-ball replacement

Throughout this section constants are uniform for $a$ in a fixed compact subinterval of $(0,s)$, using the Lipschitz estimate on a slightly larger interval. Write $\lambda=F(a)$. Use smooth boundary charts centered at any $p\in S$, mapping $B_r^+=B_r\cap\{x_3>0\}$ to the room, with orthogonal derivative at the center. Compactness gives a common radius and uniform smooth bounds. Write $v$ for the pulled-back $u$, $A$ for the matrix of the energy and $J$ for the volume Jacobian. On $B_r^+$,
$$
        \|A-I\|_\infty\le Cr,\qquad C^{-1}\le J\le C.
$$
Let $h$ minimize the ordinary Euclidean Dirichlet integral in $B_r^+$ with the trace of $v$ on the curved hemisphere and no constraint on the flat face. Put $w=v-h$ and $d=\|\nabla w\|_{L^2(B_r^+)}$. Then
$$
 \int_{B_r^+}\nabla h\cdot\nabla w=0,\qquad
 \|w\|_2\le Crd,\qquad
 \|\nabla h\|_2+\|\nabla v\|_2+d\le C .
$$
These follow from variational orthogonality, the scaled Poincaré inequality with zero trace on the curved part and the global energy bound.

Glue $h$ into $u$ on this chart patch and call the result $\widetilde u$. It is an $H^1$ function because the traces agree on the curved interface. Delete the flat patch from $D$, losing area $0\le\delta\le Cr^2$. Then $\widetilde u$ is admissible for this reduced window. Its squared $L^2$ norm differs from one by at most $Crd$, by Cauchy–Schwarz and the estimate on $w$. Its energy satisfies
$$
 \int_\Omega|\nabla\widetilde u|^2
 \ge F(a-\delta)\int_\Omega\widetilde u^2
 \ge \lambda-Cr^2-Crd.                                                \tag{2}
$$
On the other hand the energy drop is
$$
 \int_{B_r^+}(\nabla v+\nabla h)^T A\nabla w
     =d^2+O(rd),
$$
using orthogonality and $A-I=O(r)$. Hence $d^2\le Cr^2+Crd$ and
$$
                     \int_{B_r^+}|\nabla(v-h)|^2\le Cr^2 .             \tag{3}
$$
The factor $d$ in the chart error is important for the endpoint exponent.

Even reflection of $h$ is harmonic on $B_r$ by the free flat boundary condition. The squared gradient is subharmonic, so its ball average increases with the radius. For $E_p(r)=\int_{B_r^+}|\nabla v|^2$ this and (3) give
$$
 E_p(\theta r)\le 2\theta^3 E_p(r)+Cr^2,\qquad 0<\theta<1 .
$$
Take $\theta=1/4$ and divide by $(\theta r)^2$. The coefficient on $E_p(r)/r^2$ is $1/2$. Iteration and monotonicity between successive radii give $E_p(r)\le Cr^2$. Uniform chart comparability gives the same estimate on $\Omega\cap B_r(p)$.

For interior centers whose boundary distance is at most $2r$, use the closest boundary point and radius $3r$. For larger distances the same replacement in a full interior ball gives the same recurrence with $A=I$ and $\delta=0$. Start the iteration at half the distance to the boundary or a fixed small radius, whichever is smaller. The just-proved boundary estimate or the global energy bound controls the starting ratio. Hence
$$
         \int_{\Omega\cap B_r(p)}|\nabla u|^2\le Cr^2
         \qquad(p\in\overline\Omega,\ 0<r<r_0).                       \tag{4}
$$

Finally, even reflection in boundary charts gives local $H^1$ extensions satisfying the same growth bound on smaller charts. Indeed the two pieces of any small ball map to subsets of room balls of comparable radius. Poincaré on full balls gives mean-square oscillation at most $Cr$. Averages at radii $r$ and $r/2$ then differ by at most $C\sqrt r$. Summing on dyadic radii gives a representative within $C\sqrt r$ of each radius-$r$ average. Comparing the averages for centers distance $r$ apart using a common ball of radius $3r$ proves the $1/2$-Hölder estimate. The uniform $L^2$ bound controls the averages at a fixed chart radius. These representatives agree on overlaps and extend continuously to the boundary.

Continuity gives zero values everywhere on $\operatorname{supp}(\sigma|_D)$. Outside that support the state satisfies the ordinary homogeneous Neumann condition locally and is smooth there by boundary regularity. A zero there would contradict the Hopf lemma. This proves the claimed identification using saturation.

# Every optimal state attains the square-root scale

Put $Z=\{u=0\}\cap S$. Since $0<\sigma(Z)=a<s$, the relative open set $S\setminus Z$ is nonempty with nonempty relative boundary. Take a point $c$ of that open set at small positive geodesic distance $r$ from $Z$, smaller than the injectivity radius. The open geodesic disk centered at $c$ of radius $r$ lies in the positive set and its smooth boundary circle touches $Z$ at some point $p$.

On a neighborhood of the whole circle use coordinates $x,y$ and a coordinate along the circle, where $x$ is signed distance on $S$ from the circle, positive inside the disk, extended constantly along the inward normals, and $y$ is inward distance from $S$. Work in the half-tube $y>0$, $R=\sqrt{x^2+y^2}<b$ with $b$ small. Throughout this tube
$$
 |\nabla y|=1,\qquad \nabla x\cdot\nabla y=0,\qquad
 |\nabla x|^2=1+O(y),\qquad |\Delta x|+|\Delta y|\le C .
$$
The third estimate uses the unit surface gradient of $x$ on $S$ and smoothness of the normal coordinates. Constants here can depend on the disk.

Set
$$
 f(x,y)=\operatorname{Re}\sqrt{x+iy}=\sqrt{(R+x)/2},
 \qquad w=f+K y^{3/2}.
$$
In the flat $(x,y)$ plane $f$ is harmonic with first and second derivatives bounded by $C R^{-1/2}$ and $C R^{-3/2}$. The physical Laplacian therefore satisfies
$$
 |\Delta f|\le C(yR^{-3/2}+R^{-1/2})\le C' y^{-1/2},\qquad
 \Delta y^{3/2}=\tfrac34 y^{-1/2}+\tfrac32 y^{1/2}\Delta y.
$$
Decrease $b$ and then choose a fixed $K>0$ large enough that $\Delta w\ge0$. On $y=0,x<0$ the barrier vanishes, and on $y=0,x>0$ its normal derivative is zero. These latter points lie strictly inside the positive disk and have the ordinary Neumann condition for $u$.

For comparison on $R=b$, first note $u\ge c_0 y$ in a collar of $S$ for some $c_0>0$. Choose a smooth nonzero nonnegative interior source bounded above by $\lambda u$, with compact support. Its zero-Dirichlet Poisson solution is below $u$ by the weak maximum principle. The Hopf lemma and compactness give the claimed lower bound. On the part of $R=b$ with $x<0$ near $y=0$, $f=y/\sqrt{2(R-x)}=O_b(y)$, so this bound suffices there. Everywhere else on that arc surface, including its end on the positive disk, strict positivity and compactness give $u\ge c_1 w$ for a common $c_1>0$, decreasing it as necessary.

Test in the tube with $\psi=(c_1 w-u)_+$ extended by zero across $R=b$. It lies in $H^1$ since the square-root gradient is square integrable with transverse area element $R\,dR\,d\theta$. Its trace vanishes on $D$ up to a null set. We have
$$
 \int\nabla w\cdot\nabla\psi\le0,\qquad
 \int\nabla u\cdot\nabla\psi=\lambda\int u\psi\ge0 .
$$
For the first inequality integrate first away from $R<\epsilon$. The new boundary term tends to zero since $\psi\le c_1 w=O(\sqrt\epsilon)$, $|\nabla w|=O(\epsilon^{-1/2})$ and the half-cylinder has area $O(\epsilon)$. One may first offset $y=0$ by a positive distance, then take the limit at fixed $\epsilon$, using continuity and the boundary conditions above. The full circular tube avoids any tangential end faces. Subtracting the inequalities with the factor $c_1$ gives $\int|\nabla\psi|^2\le0$, so $\psi=0$ by its zero trace on the outer arc.

On the inward surface geodesic from $p$ this proves $u\ge c_1\sqrt{x}$ although $u(p)=0$. Combined with the global upper estimate it proves sharpness for each optimal state. This comparison uses only an interior tangent disk in the **positive** set. No disk or smoothness assumption on the minimizing window itself is needed.

# Sources

1. A. Burchard, “Mixed eigenvalue problems,” problem 4 in [Oberwolfach Report 06/2009](https://publications.mfo.de/bitstream/handle/mfo/3107/OWR_2009_06.pdf).
2. J. Denzler with A. Burchard, contribution on optimal windows in [Oberwolfach Report 31/2006](https://ems.press/content/serial-article-files/46061).
3. A. Burchard and J. Denzler, [On the Geometry of Optimal Windows, with Special Focus on the Square](https://www.math.utoronto.ca/almut/preprints/square.pdf), especially §5.
4. M. Nursultanov, W. Trad, J. Tzou and L. Tzou, [Eigenvalue variations of the Neumann Laplace operator due to perturbed boundary conditions](https://d-nb.info/1356774261/34), 2025.

---
title: "Small optimal heat-loss windows can miss the unique point of greatest mean curvature"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-3124, question (3)"
---

# The counterexample

We use the area and almost-everywhere trace conventions of [PC-3124](https://openrsi.foundation/openrsi-physics/commons/p/PC-003124/). Write $S=\partial\Omega$, $dS$ for its surface area, and $F(a)$ for the minimum principal mixed eigenvalue at Dirichlet area $a$. The support of a window $D$ means the support of $\mathbf1_D\,dS$.

**Theorem.** There are smooth strictly convex rooms in dimension three whose mean curvature has a unique maximum $p$, but for which **every** optimal window of sufficiently small area misses $p$ even in its support.

Thus the answer to question (3) is negative. The construction perturbs the ball by a radial function flat to high order at the north pole, with a second, asymmetric perturbation away from that pole. We will also prove that the support of every optimal window in a fixed smooth convex room has diameter $O(\sqrt a)$ as $a\downarrow0$.

The question arose in [1,2]. For prescribed shrinking patches [3] exhibits both local curvature and a regular part of a Green kernel. The shape of a minimizing measurable window is unknown. We use a variation of its eigenfunction and compute a limiting integral, without assuming a prescribed shape or any smoothness of the interface.

# Estimates at the window scale

Throughout the first part fix a smooth bounded convex room $\Omega\subset\mathbb R^3$ of volume $V$. Set $\epsilon=\sqrt a$. Let $\lambda=F(a)$ and normalize a positive ground state $u$ for an optimal window by $\int_\Omega u=V$. We use subscripts for norms and $T$ for the trace when needed. Constants here may depend on the room.

We have
$$
 c\epsilon\le\lambda\le C\epsilon,\qquad
 \int u^2=V+O(\epsilon),\qquad
 \|1-u\|_6+\|T(1-u)\|_{4,S}\le C\sqrt\epsilon.                         \tag{1}
$$
Indeed cutting off the constant one on a surface disk of radius $C_0\epsilon$ large enough to cover area $a$ costs $O(\epsilon)$ energy. Poincaré applied to $u-1$ gives $\int u^2\le V+C\lambda\int u^2$. The last estimates follow from the three-dimensional Sobolev and trace inequalities on mean-zero functions. On $D$ the trace of $1-u$ is one, giving the lower bound. In particular, if $0<\delta<1$, then
$$
 w_\delta=(1-u-\delta)_+,\qquad
 \int w_\delta^2\le C\delta^{-4}\epsilon^3,\qquad
 \int|\nabla w_\delta|^2\le C\epsilon .                                \tag{2}
$$

**Covering estimate.** Along any sequence $\epsilon\downarrow0$, choose maximal $\epsilon$-separated centers on $S$ and partition $D$ measurably into pieces in the corresponding radius-$\epsilon$ balls. If their area fractions are $b_i$, then
$$
                        \sum_i\sqrt{b_i}\le C .                        \tag{3}
$$
For each ball, apply the $H^1$ to $L^4(S)$ trace inequality to $w_{1/2}$ times a cutoff equal to one there, supported in the double ball with gradient $O(\epsilon^{-1})$. Its squared trace norm is at least $\epsilon\sqrt{b_i}/4$. The doubled balls have bounded multiplicity. Sum and use (2). Thus the largest fraction is bounded below, and the union of the largest $K$ pieces captures at least $1-C^2/K$ of the area, since the $i$-th largest fraction is at most $C^2/i^2$.

**Area penalty.** For some $c_0>0$ independent of small $a$,
$$
 F(a)-F(a-h)\le C h/\epsilon,\qquad 0\le h\le c_0 a.                   \tag{4}
$$
Here are details to ensure uniformity as $a\downarrow0$. Consider the probability measures $\mathbf1_D dS/a$. Every subsequential weak limit has an atom by the largest piece in (3) and compactness of $S$. It cannot be the normalized area measure. On a connected closed surface a probability measure annihilating $\operatorname{div}_S X$ for every smooth tangent field $X$ must be normalized area. Indeed testing supported coordinate fields divided by the surface density gives zero distributional derivatives of the measure divided by that density. Therefore finitely many smooth tangent fields suffice so that for each optimal window of sufficiently small area, at least one satisfies
$$
                 \int_D\operatorname{div}_S X\,dS\ge c\,a .
$$
To see this take a finite subcover of the compact set of all limit measures by strict positive tests, allowing sign changes, and then use the same tests at half the positive margin. Any sequence of exceptions would give another limit.

Extend the fields smoothly and take their flows preserving the room. The second derivative of the transported area is $O(a)$ by uniform smoothness of the surface Jacobians. Thus a window of area $a-h$ with $h\le c_0 a$ can, when optimal, be expanded to area $a$ in time $O(h/a)$ for $c_0$ sufficiently small. Transporting its eigenfunction by the inverse flow multiplies its Rayleigh quotient by at most $1+C h/a$, by change of variables. This proves (4) using (1).

**Boundary modulus.** For points $p\in S$ and $z\in\overline\Omega$ with $|z-p|\le c_1\epsilon$, there is a continuous representative satisfying
$$
                 |u(z)-u(p)|\le C\sqrt{|z-p|/\epsilon}.               \tag{5}
$$
We include the argument. Flatten at $p$ by a smooth chart orthogonal at its center, with uniform bounds. On a half-ball of radius $r\le c_2\epsilon$ replace the pulled back function by its ordinary harmonic replacement with the same trace on the curved half-sphere and free flat face. For the gradient norm $d$ of their difference, orthogonality gives the Euclidean energy drop $d^2$, and Poincaré gives an $L^2$ difference at most $Crd$. Since the energy matrix is $I+O(r)$ and both gradients have bounded norm, the physical drop is $d^2+O(rd)$. The replacement is admissible on deleting the flat patch, of surface area at most $Cr^2$. Its squared mass changes by at most $Crd$. Taking $c_2$ small, (4) bounds the drop above by $Cr^2/\epsilon+Crd$, hence $d^2\le Cr^2/\epsilon$.

The reflected replacement is harmonic. Its squared gradient is subharmonic, so for the Euclidean gradient energy $E(r)$ in the flattened half-ball,
$$
               E(r/4)\le 2\cdot4^{-3} E(r)+Cr^2/\epsilon .
$$
Iteration starting at $c_2\epsilon$ with (1) gives $E(r)\le Cr^2/\epsilon$. The analogous full-ball comparison at interior centers uses no area change. Start it at half the boundary distance or a constant times $\epsilon$, whichever is smaller, using the boundary estimate or (1) at that radius. Balls within twice their radius of the boundary are covered by a boundary ball of triple radius. Changing constants at scales comparable to $\epsilon$ uses (1). Thus on all small balls the same growth bound holds, including in reflected boundary charts by bounded distortion. Poincaré gives mean-square oscillation $O(r/\epsilon)$. Comparing averages on successive dyadic balls and summing the geometric series proves (5). In particular $u=0$ on the entire support of $D$ by continuity.

# Localization of the entire support

Let $K_*$ be the infimum of the Dirichlet energy in the upper half-space among compactly supported $H^1$ functions whose trace equals one on a measurable set of area at least one. It is finite and positive by a cutoff and the homogeneous trace inequality. The latter also follows for compactly supported functions by integrating the normal derivative of the fourth power and applying the $L^6$ Sobolev inequality after reflection. Scaling shows that the infimum at area $b$ is $K_*\sqrt b$.

Insert any fixed such trial function into a boundary chart scaled by $(1+\delta)\epsilon$, subtracting it from one. For each fixed $\delta>0$, the trace zero area is at least $a$ for small enough $\epsilon$, the energy divided by $\epsilon$ tends to $1+\delta$ times the trial energy, and the squared mass tends to $V$. Taking the infimum and then $\delta\downarrow0$ yields
$$
 \limsup_{\epsilon\downarrow0}\frac1\epsilon\int_\Omega|\nabla u|^2
                       \le K_* .                                      \tag{6}
$$

Take any sequence $\epsilon\downarrow0$. Order the pieces of (3) by decreasing fraction. Pass to a subsequence so that each indexed fraction has a limit $b_i^*$, and all pairwise center distances divided by $\epsilon$ have limits in $[0,\infty]$. The tail bound gives $\sum_i b_i^*=1$. Group the indices according to finite rescaled distance, an equivalence relation.

For any finite selection of indices let $B_j$ be the sum of selected limiting fractions in group $j$. Around one selected center of each group take a cutoff equal to one in radius $R\epsilon$ and zero outside $2R\epsilon$. For any sufficiently large fixed $R$, eventually these cutoffs include their selected pieces and have disjoint supports across groups. Flatten each cut-off $w_\delta$ into the half-space. Its trace on the selected pieces is $1-\delta$, and energies and areas are distorted by factors tending uniformly to one for fixed $R$. By half-space scaling and $|\xi+\zeta|^2\le(1+\delta)|\xi|^2+(1+1/\delta)|\zeta|^2$,
$$
 K_*(1-\delta)^2\sum_j\sqrt{B_j}
 \le (1+\delta)\liminf\frac1\epsilon
       \int_{\mathcal U_R}|\nabla u|^2 + C_\delta/R^2,                \tag{7}
$$
where $\mathcal U_R$ is the union of the double balls intersected with the room. The last term follows from (2) and the cutoff gradient bound. The domains in this liminf vary with the sequence.

Send $R$ to infinity and $\delta$ to zero, using (6). Thus $\sum_j\sqrt{B_j}\le1$ for every finite selection. Passing to the full list, exactly one group carries positive mass, since the masses sum to one. More precisely, taking finite selections of this group with mass approaching one in (7), we get centers $p_\epsilon$ of the first pieces such that
$$
 \lim_{R\to\infty}\limsup_{\epsilon\to0}
   \epsilon^{-1}\int_{\Omega\setminus B_{R\epsilon}(p_\epsilon)}
                        |\nabla u|^2=0 .                              \tag{8}
$$
Here (7) uses the first center as representative and (6) bounds the total energy.

If the support diameter divided by $\epsilon$ were unbounded, start with a sequence on which it tends to infinity. There would be support points $z_\epsilon$ at rescaled distance tending to infinity from $p_\epsilon$. By (5), $u\le1/4$ within a fixed small multiple of $\epsilon$ of each $z_\epsilon$. Multiply $w_{1/2}$ by a cutoff equal to one in radius $R\epsilon$ around $z_\epsilon$ and zero outside $2R\epsilon$. Its squared $L^6$ norm is at least $c\epsilon$ for $R\ge1$. The room Sobolev inequality and (2) then give
$$
 c\epsilon\le C\int_{B_{2R\epsilon}(z_\epsilon)\cap\Omega}
 |\nabla u|^2+C\epsilon/R^2+C\epsilon^3 .
$$
For a sufficiently large fixed $R$ this contradicts (8). We conclude that the support diameter is $O(\epsilon)$.

# A necessary variation identity at a contact point

Assume a fixed $p\in S$ belongs to the support of optimal windows along a sequence $\epsilon\to0$. Their supports then lie in $B_{C\epsilon}(p)$. Let $X$ be any smooth vector field tangent on $S$ such that
$$
 X=R+W,\qquad R(x)=Ax+b,\quad A^T=-A,\qquad
                  |DW(x)|\le C|x-p|^k,\quad k>2.                     \tag{9}
$$
We show that the mean-zero Neumann potential $G$ with volume source one and boundary flux $-V\delta_p$ satisfies
$$
 \mathcal I_\Omega(W)=
 \int_\Omega\!\left[(|\nabla G|^2-2G)\operatorname{div}W
             -2\nabla G^T DW\nabla G\right]=0.                         \tag{10}
$$
We define $G$ precisely below. The integral is absolutely convergent.

**Variation.** The derivative of window area under the flow of $X$ is $\int_D\operatorname{div}_S X\,dS=O(a\epsilon^k)$, since a skew matrix has zero trace on every tangent plane. Let $R_u(t)$ be the Rayleigh quotient of the transported $u$, and $A_D(t)$ the transported area. Then $R_u(t)\ge F(A_D(t))$ with equality at zero. By (4), monotonicity and taking both signs of $t$,
$$
                    |R'_u(0)|\le C\epsilon^{k+1}.
$$
Indeed at a decrease of area the allowed loss is at most $C|A_D(t)-a|/\epsilon$, and an increase permits no loss. Differentiating the pulled-back integrals at zero gives
$$
 R'_u(0)\int u^2
   =\int_\Omega \big[(|\nabla u|^2-\lambda u^2)\operatorname{div}W
                     -2\nabla u^T DW\nabla u\big] .                   \tag{11}
$$
The rigid part contributes zero pointwise. Furthermore $\int_\Omega\operatorname{div}W=0$ by tangency of $X$ and zero divergence of $R$.

**Limit of the fields.** The functional on smooth tests $\psi$ given by
$$
          \lambda\int u\psi-\int \nabla u\cdot\nabla\psi
$$
is a positive measure supported on the window support, of mass $\lambda V$. Indeed for nonnegative $\psi$ test the weak mixed equation with $\min(u/h,1)\psi$ and let $h\downarrow0$. The extra gradient term is nonnegative, and $u>0$ in the room. Positivity bounds the functional by its value on one times the uniform norm. Tests supported away from the window support give zero. Divide this measure by $\lambda$ to obtain $\mu_\epsilon$. For $v=(u-1)/\lambda$ this gives
$$
 \int v=0,\qquad
 \int\nabla v\cdot\nabla\psi=\int u\psi-\int_S\psi\,d\mu_\epsilon .
                                                                         \tag{12}
$$
Here $\mu_\epsilon\to V\delta_p$ weakly by the support estimate.

For mean-zero $h\in L^2(\Omega)$ let $\phi_h$ be the mean-zero Neumann solution of $-\Delta\phi_h=h$. The standard $H^2$ Neumann estimate on a smooth bounded room and Sobolev embedding give
$\|\phi_h\|_{C^{0,1/2}}\le C\|h\|_2$. Thus (12), first for smooth $h$ then by density, gives $v\to G$ strongly in $L^2$, where $G$ is the unique mean-zero $L^2$ function defined by
$$
            \int G h=\int\phi_h-V\phi_h(p).                           \tag{13}
$$
Indeed the error in the dual pairing is bounded by
$C(\|u-1\|_2+\sqrt\epsilon)\|h\|_2$. On every closed region away from $p$, gradients converge in $L^2$ as well. Apply the local energy estimate to differences of (12) with a cutoff away from $p$ and use the $L^2$ convergences. This works up to the boundary, where the condition is homogeneous Neumann. Equivalently one tests with the squared cutoff times the difference of the two fields.

For later use the same local estimate on dyadic shells, testing with a squared cutoff times $v$, gives
$$
 \int_{\Omega\cap(B_{2r}(p)\setminus B_r(p))}|\nabla v|^2
          \le C r^{-2},\qquad C_0\epsilon\le r\le r_0 ,               \tag{14}
$$
since $v,u$ are bounded in $L^2$ and the enlarged shell avoids the support for $C_0$ large. It holds for $G$ on all small shells. On the inner ball use $\int|\nabla v|^2=O(1/\epsilon)$ from (1). Consequently the weighted gradient terms in (11), divided by $\lambda^2$, converge to those in (10), with the contribution inside radius $b$ bounded in limsup by $O(b^{k-2})$. The constant in $u^2=1+2\lambda v+\lambda^2 v^2$ integrates out, and $\lambda v^2\to0$ in $L^1$. Since $R'_u(0)/\lambda^2\to0$, this proves (10).

# Constructing the rooms

Use unit sphere coordinates $\omega=(\omega_1,\omega_2,z)$ and $p=(0,0,1)$. Put
$$
 h_0(z)=\frac{(1-z)^5}{415800}
          (4725z^4+29565z^3+76075z^2+98711z+57180).
$$
Direct differentiation gives
$$
 \big((1-z^2)h_0'\big)'+2h_0
       =(1-z)^4\left((1+z)^5+\frac4{231}\right).                     \tag{15}
$$
Take any nonnegative nonzero smooth function $\chi$ supported inside $(-3/4,-1/4)$. For a sufficiently small fixed $\gamma>0$ put
$$
          h(\omega)=h_0(z)+\gamma\chi(z)\omega_1 .
$$
Since $\Delta_S$ on zonal functions on the unit sphere equals the differential part in (15), we still have $(\Delta_S+2)h\ge c(1-z)^4$ everywhere. For $t>0$ small let the boundary of $\Omega_t$ be
$$
                       \rho=1+t h(\omega),
$$
in polar coordinates $\rho,\omega$. These smooth rooms are strictly convex by $C^2$ closeness to the sphere. Their mean curvature, defined as half the trace and positive on spheres, has unique maximum at the unchanged north pole $p$. Indeed the linearization is
$$
        H_t=1-\tfrac t2(\Delta_S+2)h+O(t^2|\omega-p|^{16}).
$$
To see the uniform remainder, for radius $b=1+t h$ the induced metric and second form in unit sphere metric $g$ are
$$
 b^2g+db\otimes db,\qquad
 (b^2 g+2db\otimes db-b\nabla_S^2 b)/\sqrt{b^2+|\nabla_S b|^2}.
$$
They give the stated linearization. The curvature is smooth in the radius and its first two derivatives near the unit sphere data. These perturbations are all $O(t|\omega-p|^8)$ by (15) and the explicit fifth-order factor in $1-z$. The remainder estimate and $1-z=|\omega-p|^2/2$ prove the claim.

Take the rotation field $R(x)=(-x_3,0,x_1)$, so $Rz=\omega_1$ on the sphere. Let $\xi(\rho)$ be smooth, zero near the origin and one near $\rho=1$. Set
$$
      W(\rho\omega)=\xi(\rho)(Rh)(\omega)\omega,\qquad X_t=R+t W .
$$
Here $Rh$ is the angular derivative on the unit sphere. The field $X_t$ is exactly tangent to $\partial\Omega_t$, by applying it to $\rho-1-t h(\omega)$. Also $|DW(x)|=O(|x-p|^8)$. Thus if optimal windows touch $p$ along areas tending to zero for a given $t>0$, (10) and linearity give
$$
                         \mathcal I_{\Omega_t}(W)=0.                  \tag{16}
$$

**Continuity at the ball.** In fact $\mathcal I_{\Omega_t}(W)\to\mathcal I_{B}(W)$ as $t\to0$, with $B$ the unit ball. Here are details for the singular source. Use the smooth identifications
$\rho\omega\mapsto(\rho+t\xi(\rho)h(\omega))\omega$, fixing $p$, which converge smoothly to the identity. In (13) the $H^2$ Neumann estimates are uniform under these identifications. For example the pulled-back solutions have uniform $H^1$ bounds by Poincaré, and the local $H^2$ estimates for uniformly elliptic smooth conormal problems use uniformly bounded chart and coefficient norms. Thus the potentials have uniform $L^2$ bounds. For a smooth fixed test on the ball transport the test and subtract its mean. The pulled-back Neumann solutions converge uniformly to the ball solution by compact $H^2$ to $C^0$ embedding and uniqueness in the limiting weak problem. Hence (13) gives weak $L^2$ convergence of the pulled-back potentials, accounting for Jacobians tending uniformly to one.

Away from $p$ the potentials solve $-\Delta G=1$ with homogeneous Neumann boundary condition, as follows from (12)–(13) whenever the contact sequence exists. More directly for any room, (13) is the $L^2$ limit of mean-zero weak Neumann solutions with the point flux replaced by a smooth boundary density of the same total mass on a shrinking patch. This follows by the same dual estimate used after (13). Cutoff testing and passage to the limit give the local equation and (14) there. The local $H^2$ estimates away from $p$ now give strong $H^1$ convergence on smaller regions, and (14) is uniform by the uniform $L^2$ bounds. Summing the weighted shell errors as before proves continuity of the integral.

# The integral on the ball is nonzero

In $B$ the potential in (13) has the expansion
$$
 G(\rho,\omega)=C-\rho^2/6-
       \frac13\sum_{l\ge1}\frac{2l+1}{l}\rho^l P_l(z),                \tag{17}
$$
where $P_l$ are Legendre polynomials and $C$ gives mean zero. Indeed insert a factor $s^l$, $0<s<1$, in the series. The resulting function has negative Laplacian one and outward normal derivative
$$
 -\tfrac13\sum_{l\ge0}(2l+1)s^l P_l(z)
    =-\tfrac13(1-s^2)(1-2sz+s^2)^{-3/2}.
$$
By integration in $z$, these fluxes have mass $-4\pi/3$ and converge weakly to $-|B|\delta_p$. Hence (13) and the dual estimate give the asserted limit. The series also converges in volume $L^2$ by orthogonality, with squared term norms $O(l^{-2})$. By the Legendre generating function, the boundary value $g(z)$ off $p$ is, up to an additive constant,
$$
 -\frac13\left[
 \frac{2}{\sqrt{2-2z}}
 +\int_0^1\frac{(1-2sz+s^2)^{-1/2}-1}{s}\,ds\right].
$$
Indeed split $(2l+1)/l=2+1/l$ and integrate the generating series for the latter term. These expressions converge smoothly away from the pole. In particular $g'(z)<0$ and $g''(z)<0$ for $-1<z<1$ by differentiation.

Away from $p$ the tensor
$$
       (|\nabla G|^2-2G)I-2\nabla G\otimes\nabla G
$$
is divergence free since $\Delta G=-1$, and $\partial_\nu G=0$ on the sphere there. Consequently
$$
 \mathcal I_B(W)=\int_{\partial B} J(z)\,Rh\,dS,
 \qquad J(z)=(1-z^2)g'(z)^2-2g(z).                                   \tag{18}
$$
For rigor, first cut $W$ off inside radius $b$ around $p$. The extra derivative term on the shell tends to zero by (14), the $L^2$ bound on $G$ and $W=O(|x-p|^9)$. The boundary integral converges absolutely since $J(z)=O((1-z)^{-2})$ by the explicit formula and $Rh=O(|\omega-p|^9)$. For example to bound the derivative of the integral in $g$, split at $s=1/2$ and bound the upper part by a constant times the integral of $((1-s)^2+1-z)^{-3/2}$.

The contribution of $h_0$ vanishes by reflection of $\omega_1$. Rotation preserves sphere area, and the remaining perturbation has support away from $p$. Integration by parts in (18) gives
$$
 \mathcal I_B(W)=-\gamma\int_{\partial B}
              J'(z)\chi(z)\omega_1^2\,dS<0,
$$
since on the support of $\chi$
$$
        J'(z)=-2z g'(z)^2+2(1-z^2)g'(z)g''(z)-2g'(z)>0 .
$$
By continuity, (16) is impossible for all sufficiently small fixed $t>0$. For each such room there can therefore be no sequence of areas tending to zero with an optimal window whose support contains $p$. This proves the theorem, in particular excluding essential interior containment.

The argument does not assert a positive limiting distance of the windows from the curvature maximum. It distinguishes exact containment for small positive areas from convergence to a point as the area vanishes. The connectedness question remains outside this result.

# Sources

1. A. Burchard, “Mixed eigenvalue problems,” problem 4 in [Oberwolfach Report 06/2009](https://publications.mfo.de/bitstream/handle/mfo/3107/OWR_2009_06.pdf).
2. A. Burchard and J. Denzler, [On the Geometry of Optimal Windows, with Special Focus on the Square](https://www.math.utoronto.ca/almut/preprints/square.pdf).
3. M. Nursultanov, W. Trad, J. Tzou and L. Tzou, [Eigenvalue variations of the Neumann Laplace operator due to perturbed boundary conditions](https://d-nb.info/1356774261/34), especially Theorem 1.2 on prescribed geodesic disks.

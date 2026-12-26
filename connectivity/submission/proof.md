---
title: "Connectedness of optimal heat-loss windows near both area endpoints and in rooms close to a ball"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-3124, question (1)"
---

# Result

Let $\Omega\subset\mathbb R^3$ be a smooth bounded convex room, $S=\partial\Omega$, $V=|\Omega|$, and $s=|S|$. We use the surface measure and almost-everywhere trace convention in [PC-3124](https://openrsi.foundation/openrsi-physics/commons/p/PC-003124/). Write $F(a)$ for the minimum of the principal mixed eigenvalue among measurable Dirichlet windows of prescribed area $a$, with the rest insulated. Let $D$ be any minimizer and $Z=\operatorname{supp}(\mathbf1_D\,dS)$.

**Theorem.** For every such room there exists $a_0>0$ such that **every** minimizing window of area $0<a<a_0$ **or** $s-a_0<a<s$ has connected support $Z$. As $a\to0$, at the scale $\sqrt a$ the supports converge up to centering to a closed planar disk of area one, in Hausdorff distance and in measure.

There is a room-dependent uniform positive lower bound on the distance between any two different connected components of $Z$, for **all** areas. In particular the number of components is uniformly bounded. Indeed we prove the separation bound on each compact subinterval of $(0,s)$ and connectedness near both endpoints.

Moreover, the property of having connected optimal supports at **all** areas is open under smooth perturbations of the room. In particular it holds for all areas in a smooth neighborhood of a ball among the rooms in the problem.

This gives a partial answer to the connectedness question of Burchard and Denzler [1]. It does not decide connectedness for every room at arbitrary areas. Convergence to a disk alone would allow splits by gaps of vanishing relative size. We treat these gaps by passing to a local variational problem at a second scale. We use a translation argument of Savin and Valdinoci [4, Sections 3.6 and 5], proving the needed ordering directly for the limiting functions.

# Estimates used from earlier work

Normalize the positive ground state by $\int_\Omega u=V$. Put $\lambda=F(a)$ and $E=\int_\Omega|\nabla u|^2=\lambda\int_\Omega u^2$. We list the precise inputs from [2,3].

* By [2], $F$ is continuous on $(0,s)$, $u$ is continuous on the closure, $Z=\{Tu=0\}$ on $S$ for trace $T$, and $Z=D$ up to null sets. For every individual optimizer there is a point $p\in Z$ and a unit-speed surface geodesic starting there on which $u$ is bounded below by $c\sqrt r$ for all small positive distances $r$ from $p$ [2, final section].
* In the first seven sections, for areas in a fixed compact subinterval of $(0,s)$ use $e=1$. For $a\to0$ use $e=\sqrt a$. In both regimes
$$
 E\asymp e,\qquad
 |u(x)-u(y)|\le C\sqrt{|x-y|/e},\qquad
 \int_{B_r(p)\cap\Omega}|\nabla u|^2\le C r^2/e                         \tag{1}
$$
for $p\in S$, $x,y\in\overline\Omega$, $0<r,|x-y|\le c_0e$. See [2, (4) and the subsequent modulus] and [3, (1), (5) and its proof]. In the compact regime the change from unit $L^2$ norm to mean one has bounded factor by the uniform sup norm at unit $L^2$ norm and positivity.
* In the small regime [3, (1), (6) and the support localization proof] gives
$$
 \|1-u\|_6\le C\sqrt e,\qquad \operatorname{diam} Z\le Ce,\qquad
 \limsup E/e\le K.                                                     \tag{2}
$$
Here $K$ is the infimum of the Dirichlet energy of compactly supported $H^1$ functions on the closed upper half-space with trace one on a measurable planar set of area at least one. In particular $0<K<\infty$.

In all sequential arguments we can pass to subsequences. Local charts flatten $S$ with the room on the upper side, are isometric to first order at their centers, and have uniform smooth bounds together with their inverses.

# Window scale

Consider $a\to0$. Center charts $\Psi$ at any points of $Z$, tending to $p_*$, and write
$$
                     w_e(X)=1-u(\Psi(eX)),\qquad X\in\overline{\mathbb R^3_+}.
$$
Here and below such rescaled functions are taken on growing chart domains. By (1), (2) and the center value one, we may assume local uniform and local weak $H^1$ convergence to $w$. Indeed the modulus on small balls also bounds oscillations over fixed rescaled distances by chaining. Then $w\in L^6$, $\nabla w\in L^2$, and
$$
                  \int |\nabla w|^2\le\liminf E/e\le K.
$$
The rescaled supports are uniformly bounded. A weak-star limit $\rho$ of their indicators has $0\le\rho\le1$ and integral one, since the rescaled area densities converge uniformly to one there. It vanishes outside $A=\{Tw=1\}$ by uniform convergence, so $|A|\ge1$.

In this homogeneous energy class, trace one on a bounded measurable set of area $b$ costs at least $K\sqrt b$. Indeed use a cutoff equal to one on the radius-$R$ ball, vanishing outside twice that radius, with derivative bounded by $C/R$. The gradient error tends to zero by the $L^6$ tail bound and Hölder, and the compact trial has the asserted lower bound by scaling. Exhausting unbounded sets gives the same conclusion. Hence $|A|=1$, $\rho=\mathbf1_A$, $E/e\to K$ and $w$ attains $K$. The indicators converge in $L^1$ by testing against $\mathbf1_A$. No gradient energy of order $e$ remains outside any fixed neighborhood of $p_*$, by the lower bound on each fixed rescaled ball and exhaustion.

The set $A$ is bounded up to a null set, so has a centroid $c$. Reflect the upper half-space across any vertical plane. On one side put the maximum of $w$ and its reflection and on the other put their minimum. This operation preserves the gradient integral, the $L^6$ norm and the measure of the trace level one. The glued function is locally $H^1$ since the interface traces agree. Both it and $w$ are harmonic in the interior by energy minimality under compact interior perturbations. Thus on each open half of the interior $w$ and its reflection are ordered. Indeed a harmonic maximum cannot strictly switch between two harmonic functions, by the strong minimum principle applied to its differences with them. The ordering extends to the base by continuity.

We have $w\le1$, since truncating above one preserves admissibility and removes the gradient energy of $(w-1)_+$, which must then vanish identically by $L^6$ integrability. For a plane missing $c$, the larger values must occur on the side containing $c$. Otherwise pairing level-one points by reflection would put the centroid on the plane or on its opposite side. For planar $x,y$ with $|x-c|<|y-c|$, use their perpendicular bisector to obtain $Tw(x)\ge Tw(y)$. Thus $A$ is exactly the closed disk of area one centered at $c$, including its boundary by continuity.

Every limit of support points belongs to $A$ by uniform convergence. Every neighborhood of each point of $A$ meets the rescaled supports eventually by $L^1$ convergence. This proves Hausdorff convergence along the subsequence. Centering each rescaled support at its own planar centroid removes the translation since these centroids converge to $c$. The same argument on every subsequence proves the asserted convergence.

# A controlled change of area

For a fixed smooth ambient field $X$ tangent to $S$, write
$$
 \begin{split}
 A_X&=\int_Z\operatorname{div}_S X\,dS,\\
 B_X&=\int_\Omega \big[(|\nabla u|^2-\lambda u^2)\operatorname{div}X
                            -2\nabla u^T DX\nabla u\big].
 \end{split}
$$
These are the derivatives of transported area and of $\int(|\nabla u|^2-\lambda u^2)$ under the flow of $X$, transporting the function by inverse composition. They follow by differentiating the Jacobians and inverse matrix. The absolute second derivatives at small times are at most $C|Z|$ and $C(\int|\nabla u|^2+\lambda\int u^2)$ respectively, also for any replacement set and function with their own norms.

Along any sequence in either regime we can choose $X$, fixed after passage to a subsequence, such that
$$
 A_X\asymp e^2,\qquad |B_X|\le Ce,\qquad
                      e B_X/A_X\longrightarrow L>0.                    \tag{3}
$$
For the moment we allow an arbitrary finite real limit $L$ in the compact regime. Its positivity will follow from the local comparison below.

For $a\to0$ use the preceding window-scale limit and a field tangent to $S$ with $DX(p_*)=I$, obtained by pushing forward a dilation about the chart origin with a cutoff. Then $A_X=(2+o(1))e^2$. Gradient concentration and $E/e\to K$ give $(1+o(1))E$ for the derivative's gradient part. The mass term is $o(e)$ by (2), $\lambda=O(e)$ and $\int\operatorname{div}X=0$. Therefore $L=K/2$.

For compact areas take a limit $a_*\in(0,s)$. A subsequence of the states converges uniformly by (1) and weakly in $H^1$. A weak-star limit of the indicators has integral $a_*$ and vanishes outside the limiting trace zero set. The limiting state thus has Rayleigh quotient at least $F(a_*)$ by taking a subset of that set. Lower semicontinuity and continuity of $F$ give equality, so the states converge strongly in $H^1$. By saturation in [2], the limiting trace zero set has area exactly $a_*$, making the limiting density its indicator. Choose $X$ with positive $A_X$ for this limit optimizer. Such a field exists since a density annihilating all smooth surface divergences on a connected closed surface is constant. Indeed in each chart, testing coordinate fields divided by the surface area density shows all distributional derivatives of the density vanish. Extend the tangential field smoothly into the ambient space. Both derivatives converge to those at the limit. In particular this choice makes $L$ equal to the derivative ratio for a single fixed optimizer.

# Local comparison at a smaller scale

Take $d>0$ with $d/e\to0$ and chart centers on $S$ within $O(d)$ of $Z$. In the fixed half-space write
$$
                U_d(X')=\sqrt{e/d}\,u(\Psi(dX')) .
$$
By (1), these functions have a locally uniform and local weak $H^1$ limit $U\ge0$ along a subsequence. Its trace is continuous, and with $B_R^+$ the upper half-ball centered at zero,
$$
                \int_{B_R^+}|\nabla U|^2\le CR^2\qquad(R\ge1).          \tag{4}
$$
The constant is independent of $R$, as (1) applies for every fixed $R$ once $d/e$ is sufficiently small.

For $B_R'$ the planar base and a nonnegative function $v$ define
$$
 J_L(v,R)=\int_{B_R^+}|\nabla v|^2+L|\{Tv>0\}\cap B_R'|.
$$
We show that when $L\ge0$, $U$ minimizes this functional under nonnegative $H^1$ replacements equal to $U$ near the curved boundary. When $L>0$ we also have
$$
      |\{TU_d>0\}\cap B_R'|\to|\{TU>0\}\cap B_R'|                      \tag{5}
$$
for every fixed $R$. When $L\le0$, we will show a nonzero limit cannot vanish at the base center.

**Area correction.** Fix $R$ and use a nonnegative replacement $v_d$ of $U_d$ in $B_R^+$ agreeing on the curved face and bounded in $H^1$ uniformly. Return to the room, using the replacement times $\sqrt{d/e}$ inside and $u$ elsewhere. Use its entire trace zero set as the new window, with area change $\Delta$. Then
$$
 \Delta=d^2\left(|\{TU_d>0\}\cap B_R'|-|\{Tv_d>0\}\cap B_R'|+o(1)\right)
$$
by the chart Jacobian and saturation. In particular $\Delta=O(d^2)$. The difference in $\int(|\nabla u|^2-\lambda u^2)$ is
$$
           \frac{d^2}{e}\left(\int_{B_R^+}(|\nabla v_d|^2-|\nabla U_d|^2)+o(1)\right),
$$
since the metric tends to the identity and the mass change is $O(d^4/e)$.

The replacement changes $A_X$ by $O(d^2)$ and $B_X$ by $O(d^2/e)$ by the same bounds. Flow the modified set and state by $X$ to recover the exact original area. The required time is
$$
                     -\Delta/A_X+O((d/e)^4).
$$
Indeed its area derivative stays comparable to $e^2$ on a small fixed time interval by the second derivative bound. First solve with time $O((d/e)^2)$ and then use Taylor expansion. Consequently the flow adds $-B_X\Delta/A_X+o(d^2/e)$ to the energy minus $\lambda$ times mass, since the modified second derivative is $O(e)$. The corrected state is admissible, so this last functional is nonnegative after correction. This gives
$$
                        J_L(U_d,R)\le J_L(v_d,R)+o(1).                  \tag{6}
$$

**Passage to the limit.** First suppose $L\ge0$. Use any nonnegative replacement $v$ of $U$ on $B_R^+$ with matching curved trace. In the slightly larger half-ball of radius $R+\eta$ glue $v$ to $U_d$ through the intervening shell, using $\chi U+(1-\chi)U_d$ there with a smooth radial cutoff equal to one at the inner and zero at the outer edge. For fixed $\eta$, the cutoff derivative error tends to zero by uniform convergence and local energy bounds. By convexity of the squared norm the shell gradient energy minus the old shell energy is at most $\int_{\rm shell}|\nabla U|^2+o(1)$. The surface cost increase on the shell is at most $L$ times the planar annulus area. Apply (6) there and send $\eta\downarrow0$ to obtain
$$
                 \limsup J_L(U_d,R)\le J_L(v,R).
$$
The reverse lower bound by $J_L(U,R)$ follows from weak lower semicontinuity and pointwise lower semicontinuity of positivity indicators. This proves minimality. Taking $v=U$ forces both terms to converge separately if $L>0$, proving (5).

If $L\le0$ and the limit is nonzero, replace $U$ by its harmonic replacement $v$ with the same curved trace and free base, choosing any radius for which the curved trace is nonzero. Even reflection gives a nonnegative harmonic function strictly positive on the open base. Use the same shell construction. On the inner base the new surface contribution is **no larger** than the old one for every $d$, since $L\le0$. Thus weak lower semicontinuity gives $\int|\nabla U|^2\le\int|\nabla v|^2$ on that half-ball. Uniqueness forces $U=v$. In particular a nonzero limit with a zero at the base center is impossible, since some radius has nonzero curved trace.

We can now finish (3). For a fixed compact-regime limit optimizer use the same field and repeat that single optimizer, taking $d\downarrow0$ centered at the square-root contact point from [2]. The limiting function has a zero at the origin and is nonzero by the lower bound along the surface geodesic at distance $d$. The preceding argument excludes $L\le0$. Since the original sequence has the same limit ratio, (3) follows.

# Ordering of translations

For $L>0$ we claim that $U$ and **each** horizontal translate are ordered throughout the closed half-space. No homogeneity assumption is needed. This is the logarithmic cutoff method in [4] specialized to (4) and (6).

The limit is harmonic in the open half-space by ordinary harmonic replacement in interior balls, which preserves nonnegativity. Fix a horizontal vector $h$. For $R>2$ let $\eta_R$ be one on the ball of radius $R$, zero outside radius $R^2$, and affine in $\log |X'|$ in between. Consider the two maps
$$
           Y_\pm(X')=X'\pm\eta_R(X')h,\qquad U_\pm=U\circ Y_\pm^{-1}.
$$
They are bi-Lipschitz self-maps of the half-space for large $R$ since the perturbation has Lipschitz constant less than one and preserves height. On the base their Jacobians are $1\pm h\cdot\nabla\eta_R$. Hence the two surface terms sum exactly to twice the original. For gradients, after pullback the coefficient matrix is
$\det(DY_\pm)(DY_\pm)^{-1}(DY_\pm)^{-T}$.
The first-order terms cancel in the sum, leaving a bound by $C_h|\nabla\eta_R|^2$ for its difference from $2I$. Write $J$ for $J_L$ on the half-ball of radius $2R^2$. By minimality and (4),
$$
 0\le J(U_+)+J(U_-)-2J(U)
 \le \frac{C_h}{\log^2 R}\int_{R<|X'|<R^2}
               \frac{|\nabla U|^2}{|X'|^2}\le \frac{C'_h}{\log R}.
$$
The last estimate sums dyadic annuli, each costing a bounded amount. Each individual energy excess is nonnegative.

The sum of energies of $\min(U,U_+)$ and $\max(U,U_+)$ equals $J(U)+J(U_+)$ by the Sobolev lattice identity and the same identity for positivity indicators. Both the minimum and the maximum equal $U$ near the curved boundary, so each excess over $J(U)$ tends to zero. On every fixed interior ball their maximum is eventually the maximum of $U$ and its fixed translate by $h$. If that maximum were nonharmonic on the ball, ordinary harmonic replacement would lower the energy by a fixed positive amount while preserving nonnegativity and the surface term. This contradicts minimality of $U$ and the vanishing excess. Thus the maximum is harmonic throughout the open half-space. By the strong minimum principle it agrees identically with one of the harmonic functions, proving the claimed ordering also on the base.

# No small separating gap

Suppose $Z=Z_1\cup Z_2$ is a partition into two disjoint nonempty compact sets. Consider their Euclidean distance $d>0$, attained at $p_1,p_2$. We show that no sequence of such partitions can have $d/e\to0$ in either regime.

Take the midpoint of the segment $[p_1,p_2]$ and project to the nearest point on $S$. This changes the midpoint by $O(d^2)$ by smoothness of the compact surface. Use this point as chart center at scale $d$. After passage to a subsequence the base coordinates of the two points converge to $-b,b$ with $|b|=1/2$, by first-order isometry. The open Euclidean ball of radius $d/2$ about the unprojected midpoint misses $Z$, since any point inside would be closer than $d$ to both $p_1,p_2$. Thus the traces of $U_d$ are positive everywhere on the fixed planar disk $B_{1/4}'$ for sufficiently small $d$. By (5) the limit is positive almost everywhere on this disk.

Uniform convergence gives $TU(-b)=TU(b)=0$. Ordering for translation by $b$ forces $TU(0)=0$, whichever inequality holds. For any planar $z$, ordering for translation by $z$ now forces $TU(z)=0$ or $TU(-z)=0$. The zero set therefore has at least half the area of the same disk, a contradiction.

If arbitrarily small optimal windows were disconnected, choose such a partition for each. At window scale the rescaled supports converge after passage to a subsequence to a disk. Consequently $d/e\to0$. Otherwise compactness of both rescaled pieces in Hausdorff distance along a further subsequence would separate the disk into two nonempty compact subsets at positive distance. This proves eventual connectedness.

In the compact regime the same contradiction gives a uniform positive lower bound on the distance between the pieces of **any** such partition. In a compact metric space any two points of distinct components can be separated by a partition into two nonempty compact sets. For completeness, intersect all relatively clopen neighborhoods of one point. If the intersection split into two compact parts, take disjoint open neighborhoods of the parts. By compactness a finite intersection of those clopen neighborhoods is contained in their union. Keeping its portion in the open set containing the point yields a smaller clopen neighborhood missing the other part, a contradiction. The intersection is thus connected, proving the separation assertion. Different components therefore have the same uniform distance bound. Packing in the fixed compact surface bounds their number.


# Windows approaching full area

We now prove connectedness also as $a\to s$. Put $b=s-a$, $e=\sqrt b$ in this section and $P=S\setminus Z$, the relatively open insulating portion of area $b$. We must control the shape on the scale $e$ and rule out separating gaps on smaller scales. We give the estimates because the area cost now has a different order.

## Comparison with the Dirichlet eigenfunction

Let $\phi$ be the positive fully Dirichlet ground state of unit $L^2$ norm, $\mu$ its eigenvalue and $g=-\partial_\nu\phi>0$ on $S$. Normalize $u$ by $\int u\phi=1$ and put $w=u-\phi$, $\lambda=F(s-b)$, $G(b)=\mu-\lambda>0$. Positivity follows from strict increase of $F$ in [2] and $F\le\mu$. For $v\in H^1(\Omega)$ write $q(v)=\int(|\nabla v|^2-\mu v^2)$. Integration by parts gives
$$
              G(b)(1+\|w\|_2^2)=2\int_S gTw-q(w).                    \tag{7}
$$
For any trial $v$ with trace supported up to null sets on area at most $b$, the same right side with $v$ in place of $w$ is at most $G(b)\|\phi+v\|_2^2$ by testing $\phi+v$. For zero area use $G(0)=0$.

Uniformly on $v\perp\phi$ with trace supported on area at most $b$, $q(v)\ge c\|v\|_{H^1}^2$ for sufficiently small $b$. Otherwise take unit $H^1$ norm, $b\to0$ and $\limsup q(v)\le0$. A weak limit with strong $L^2$ and trace $L^2$ convergence has zero trace and is orthogonal to $\phi$. The Dirichlet spectral gap forces that limit to be zero, contradicting the unit norm. By (7), the trace inequality and Hölder on $P$,
$$
     \|w\|_{H^1}\le C e^{3/2},\qquad G(b)\le Ce^3,\qquad
                         \|w\|_2\le Ce^{5/2}.                          \tag{8}
$$
For the last estimate take $h\perp\phi$ in $L^2$ and solve $(-\Delta-\lambda)f=h$ with zero trace and $f\perp\phi$. The spectral gap and Dirichlet regularity give $\|f\|_{H^2}\le C\|h\|_2$. Testing the equation for $u$ with $f$ gives $\int wh=-\int_S Tw\,\partial_\nu f$. Both traces on the right are bounded in $L^4$ by the $H^1$ and $H^2$ norms respectively. Their product is integrated over area $e^2$, giving the extra factor $e$.

In the upper half-space define $T_*$ as the supremum of
$$
                     2\int_{\mathbb R^2} Tv-\int_{\mathbb R^3_+}|\nabla v|^2
$$
for compactly supported $H^1$ trials whose trace is nonzero on area at most one. A small positive multiple of a bump and the homogeneous trace inequality give $0<T_*<\infty$. By scaling, with coefficient $2g_0$ in the first term, $g_0>0$, and area bound $m$, the supremum is $g_0^2 m^{3/2}T_*$. The same bound holds for $v\in L^6$ with finite gradient energy by cutoffs as in the window-scale argument. In particular $Tv$ is in $L^4$ and integrable on its finite-area support.

Write $g_{\max}=\max_S g$. Insert any fixed trial from this supremum in a chart at a maximizing point using $v_{\rm room}(\Psi(rX'))=r g_{\max}v(X')$, $r=(1-\eta)e$, $0<\eta<1$. Its trace occupies at most $b$ for small $e$. Dividing the trial comparison after (7) by $e^3$ and sending first $e$, then $\eta$ to zero gives
$$
               \liminf_{b\to0}G(b)/e^3\ge g_{\max}^2 T_*=:C_*.         \tag{9}
$$

## Concentration and the price of area

A surface ball of radius $e$ contains a fixed positive fraction of $P$ for all small $b$. Indeed cover $S$ by such balls with bounded overlap of double balls, and let $m_i$ be their fractions of $P$. Applying the trace inequality after a cutoff in each double ball and summing gives
$$
 \sum_i\|Tw\|_{L^4(S\cap B_i)}^2
          \le C(\|w\|_{H^1}^2+e^{-2}\|w\|_2^2)\le Ce^3 .
$$
Thus by Hölder and Cauchy--Schwarz,
$$
 ce^3\le\int_P gTw\le C e^3\left(\sum_i m_i^{3/2}\right)^{1/2}
                       \le C'e^3(\max_i m_i)^{1/4},
$$
using (7)--(9). The asserted fraction follows.

Consequently the probability measures $\mathbf1_P\,dS/b$ have only limits with an atom. As in [3, proof of (4)], a finite list of smooth tangent fields suffices so that one has $\int_P\operatorname{div}_S X\ge cb$ for each small $b$. Indeed the nonconstant limits are separated from normalized area by divergence tests as above, and their set is compact. For the flow $\Phi_t$ of such a field use $\phi+w\circ\Phi_t^{-1}$ as the transported trial. Its trace vanishes outside the transported $P$. With $G=G(b)$ define
$$
 \mathcal B(v)=\int (|\nabla(\phi+v)|^2-\lambda(\phi+v)^2)
      =G+2G\int\phi v+\int(|\nabla v|^2-\lambda v^2)-2\int_S gTv .   \tag{10}
$$
At $v=w$ it vanishes. Its first and second derivatives along this transport are bounded by $Ce^3$ for small times by (8), smooth Jacobians and $\int_S|Tw|\le Ce^3$. For the linear volume term change variables to differentiate $\phi(\Phi_t(x))$ times the Jacobian. Similarly the surface derivative acts on $g(\Phi_t(x))$ times the surface Jacobian.

Thus we can shrink the insulating area by $h\le c b$ for sufficiently small fixed $c$ with flow time $O(h/b)$, changing the Rayleigh quotient by at most $Ceh$ since the squared norm stays bounded below. Applied from insulating area $b+h$ to $b$, this yields
$$
              F(a)-F(a-h)\le Ceh\qquad (0\le h\le c b).              \tag{11}
$$
In this use $\sqrt{b+h}$ is comparable to $e$.

At each $p\in S$ and $r\le c_0e$ we now have
$$
 \int_{B_r(p)\cap\Omega}|\nabla u|^2\le C e r^2,\qquad
        |u(x)-u(y)|\le C\sqrt{e|x-y|}\quad (|x-y|\le c_0e).           \tag{12}
$$
Here the modulus is needed only within distance $c_0e$ of $S$. To verify it, in a flattened half-ball of radius $r$ use the harmonic replacement with unchanged curved trace and free base. Write $d_0$ for the $L^2$ norm of the gradient difference in these coordinates. The original and harmonic gradients have norm at most $Ce^{3/2}$ by (8) and smoothness of $\phi$. The original local $L^2$ norm is $O(e^{5/2})$ by (8) and the boundary vanishing of $\phi$, and the replacement differs by $O(rd_0)$ in that norm by Poincaré. Thus the energy drop is $d_0^2+O(r e^{3/2}d_0)$ by orthogonality and chart error. The squared mass changes by $O(r e^{5/2}d_0)$. Deleting the affected Dirichlet portion costs at most $Cer^2$ by (11), choosing $c_0$ small. More explicitly the replacement quotient is at least $\lambda-Cer^2$, and its total mass is bounded. Therefore $d_0^2\le Cer^2$. Even reflection of the harmonic function gives the gradient energy recurrence
$$
                 E(r/4)\le 2\cdot4^{-3} E(r)+Cer^2
$$
in the chart by subharmonicity of squared gradient. Iterating from radius $c_0 e$ with initial bound $Ce^3$ gives the first estimate. Interior balls use the full-ball replacement with zero area cost, starting at half the boundary distance or a sufficiently small fixed multiple of $e$, whichever is smaller, and using the boundary estimate at comparable radius or (8). Balls meeting the boundary neighborhood within twice their radius lie in a boundary ball of triple radius. As in [2], Poincaré and summing the dyadic mean oscillations after reflection give the modulus on decreasing $c_0$.

## Shape of the insulating portion

Center charts at points $p_e\to p_*$ given by the positive fraction estimate. In scaled variables consider $W_e(X')=w(\Psi(eX'))/e$. By (8), (12) and smoothness of $\phi$, these have local weak $H^1$ and local uniform convergence along a subsequence to $W$, where $W\in L^6$ has finite gradient energy. Indeed on scaled balls the $L^6$ norms are bounded by (8), and (12) controls oscillations in a fixed scaled collar, hence bounds the sup norm there. On compact interior subsets use the interior $H^2$ estimate and Sobolev embedding. The pulled-back equation has uniformly elliptic smooth coefficients with uniform local bounds and right side $e^2\lambda W_e-eG\phi(\Psi(eX'))$, since $-\Delta w=\lambda w-G\phi$. The trace is nonnegative. Let $\rho$ be a local weak-star limit of the scaled indicators of $P$ and $m=\int\rho$. We have
$$
               0<m\le1,\quad 0\le\rho\le1,\qquad
                 \rho=1\text{ a.e. on }\{TW>0\}.
$$
The last assertion follows from uniform convergence on compact subsets.

Let $C^*=\limsup_{b\to0}G(b)/e^3$. For any sequence on which this ratio converges to $C'$ and the preceding limits hold, we claim
$$
 C'\le 2g(p_*)\int TW-\int|\nabla W|^2+C^*(1-m)^{3/2}
          \le C_*m^{3/2}+C^*(1-m)^{3/2}.                              \tag{13}
$$
For the first inequality use cutoffs $\chi,\psi$ in the scaled coordinates with $\chi^2+\psi^2=1$, both nonnegative, $(\chi,\psi)=(1,0)$ in radius $R$ and $(0,1)$ outside radius $2R$. Use cosine and sine of a smooth angle with derivatives bounded by $C/R$. Extend by the outer values to the room. Then $\chi+\psi\ge1$ and $gTw\ge0$. Splitting (7) into the two trial expressions at $\chi w$ and $\psi w$ gives an upper bound by their sum plus $Ce^3/R^2$, since the extra gradient energy is bounded by $C\|w\|_2^2/(Re)^2$. For the inner term divide by $e^3$ and use uniform trace convergence and weak lower semicontinuity. Its upper limit is at most
$$
                  2g(p_*)\int T(\chi W)-\int|\nabla(\chi W)|^2 .
$$
The outer term is at most $G(b')\|\phi+\psi w\|_2^2$ by the trial comparison, where $b'$ is the area of $P$ outside the inner chart ball. Here $b'/b\to1-\int_{B_R'}\rho$, and the squared norm tends to one. This also handles $b'=0$. Let $R\to\infty$, using the $L^6$ cutoff estimate and trace integrability. This proves the first inequality. The second follows by scaling the half-space supremum.

Apply (13) first along a sequence with $C'=C^*$. Since $C^*\ge C_*>0$ and $m>0$, strict inequality $m^{3/2}+(1-m)^{3/2}<1$ for $0<m<1$ forces $m=1$, then $C^*=C_*$. Now (9) and (13) give equality throughout for every subsequential limit. It follows that $g(p_*)=g_{\max}$, $W$ is a maximizer, and $\{TW>0\}$ has area exactly one. Therefore $\rho$ is its indicator and the scaled insulating sets converge in measure, with no area lost at infinity. Indeed their full normalized area tends to one in the sense of the original surface Jacobians, and local weak-star convergence to an indicator gives local $L^1$ convergence.

As in the window-scale argument, vertical polarizations preserve the objective and admissibility, including for homogeneous energy functions by cutoff approximation. Interior variations show that every maximizer is harmonic. Thus $W$ and every vertical reflection are ordered on either half, now using the nonnegative trace rather than a prescribed level. To avoid assuming finite first moments, bisect the integrable nonzero density $TW$ by one line in each of two perpendicular directions. For any bisecting line, ordering and equality of half-masses imply reflection symmetry of the trace. The first two reflections therefore give central symmetry about the intersection $c$. Every line through $c$ is now bisecting, so $TW$ is radial about $c$. A line missing $c$ has strictly more mass on the side of $c$, since a bisector there would yield two parallel symmetry lines and a nonzero translation period of a nonzero integrable function. Thus the larger values always occur on the side of $c$. Perpendicular bisectors show radial monotonicity. The open positivity set is exactly a disk of area one.

We will need energy concentration. Surface integrals $e^{-3}\int_S gTw$ converge to $g(p_*)\int TW$ since local convergence holds and omitted portions of relative area $\beta$ contribute at most $C\beta^{3/4}$ by (8) and the trace inequality. Consequently (7), (8) and equality in (13) give
$$
 e^{-3}\int|\nabla w|^2\to\int|\nabla W|^2=g(p_*)\int TW=C_* .
$$
The middle equality follows by varying the amplitude of $W$ in the half-space objective. In particular the gradient energy outside any fixed neighborhood of $p_*$ is $o(e^3)$.

## Excluding gaps

First suppose a partition as above has separation $d$ with $d/e\to0$. Use the field $X$ with $DX(p_*)=I$ from the small-window argument. For the area of $P$ and the functional (10) under transport of $w$ alone let the derivatives be $A,B$ respectively. Then
$$
              A=(2+o(1))e^2,\qquad B=(-3C_*+o(1))e^3 .                \tag{14}
$$
Indeed the area and gradient terms follow from concentration. In (10) the volume terms involving $w$ without derivatives contribute $o(e^3)$. The boundary term contributes $-4C_*e^3+o(e^3)$ since $X(p_*)=0$, $\operatorname{div}_S X(p_*)=2$ and the scaled boundary integrals concentrate. The gradient contribution is $C_*e^3+o(e^3)$.

Center as before at the projected midpoint of the gap and set
$$
                    U_d(X')=u(\Psi(dX'))/\sqrt{ed}.
$$
Estimate (12) gives the same compactness and bound (4) as before. A nonnegative replacement $v_d$ on a fixed half-ball with the same curved trace and uniform $H^1$ bound changes the area of $P$ by
$$
               \Delta=d^2\left(|\{Tv_d>0\}|-|\{TU_d>0\}|+o(1)\right)
$$
using areas on the base. Its change in the energy minus $\lambda$ times mass is
$ed^2(\int(|\nabla v_d|^2-|\nabla U_d|^2)+o(1))$. Subtract $\phi$ from the resulting state before transporting by the flow in (10). This modified $w$ changes $A$ by $O(d^2)$ and $B$ by $O(ed^2)$. Indeed either local gradient energy after subtraction is $O(ed^2+d^3)$, the local trace $L^1$ norms are $O(d^2\sqrt{ed})$ by scaled trace bounds, and the local $L^2$ norms are $O(d^{3/2}\sqrt{ed})$ since $\phi=O(d)$ there. These bounds also preserve the second derivative bound $O(e^3)$ in (10). Area correction takes time $-\Delta/A+O((d/e)^4)$ as before, contributing
$$
                    -B\Delta/A+o(ed^2)
$$
to the functional. The corrected function is admissible since $T\phi=0$. It need not have the original normalization. We obtain exactly (6) with $L=3C_*/2>0$. The shell comparison, translation ordering and gap contradiction apply unchanged.

It remains to exclude gaps with $d/e$ bounded below. The open ball of radius $d/2$ around the midpoint misses $Z$. For small $e$ we necessarily have $d\to0$. Otherwise take a fixed lower separation $d_0>0$. A continuous path in the connected surface between the two parts has a point equidistant from them at distance at least $d_0/2$. The corresponding surface ball would be contained in $P$, impossible. Thus projection of the midpoint costs $O(d^2)$, and $P$ contains a surface ball of radius $d/4$, giving $d=O(e)$. Since $d/e$ is bounded below, this ball captures a fixed fraction of $P$. Use the projected midpoint as center for the shape analysis of (13), which needed only that positive fraction in a ball of bounded rescaled radius.

Both endpoints in the scaled chart converge along a subsequence to points of the closed exterior of the limiting open disk, by local uniform convergence. Every neighborhood of every point of this exterior intersects the scaled $Z$ eventually, since it contains an open piece strictly outside the disk and the scaled insulating sets converge locally in measure. Connect the two limits by a path in the closed exterior and subdivide it into a finite chain with steps less than one fourth of the lower bound on $d/e$. Approximate its intermediate points by scaled points of $Z$, using the original two endpoints as the ends of the chain. Chart distortion tends to one on the fixed compact region, so all physical steps are strictly less than $d$. This contradicts the defining separation between the parts. Thus connectedness holds for all sufficiently large areas as well.

# Stability and rooms close to a ball

Here is the precise stability statement. Suppose $\Omega_i$ converge smoothly to $\Omega$ in the class of rooms in the problem, meaning that smooth diffeomorphisms of the closures from $\overline\Omega$ to $\overline\Omega_i$ converge to the identity in $C^k$ for every $k$. The two area thresholds and the separation bound can be chosen **uniformly** for this sequence (using the individual full areas $s_i$). If every optimizer in $\Omega$ is connected at every area, the same holds in $\Omega_i$ for all sufficiently large $i$.

We justify uniformity, including for the inputs from [2,3]. All comparisons may use the pullbacks to the fixed room. The bulk and surface Jacobians tend uniformly to one, and the metric matrices converge smoothly. Hence chart radii, bounded overlap, norm comparisons, trace and Sobolev constants, and mean-zero Poincaré bounds can be taken uniform. Tangent fields on the limiting surface extend by transport, with their divergences converging uniformly. We argue along arbitrary convergent area subsequences.

**Interior area limits.** Suppose $a_i\to a\in(0,s)$. The optimal eigenvalues converge to $F(a)$. For the upper limit transport any fixed optimal state at area $a+\eta$, for small fixed $\eta>0$. The transported window has area at least $a_i$ eventually. Taking a subset and then sending $\eta$ to zero gives the upper bound by continuity in [2]. For the lower limit, use optimizers of unit $L^2$ norm. Weak $H^1$ and strong $L^2$ and trace $L^2$ compactness, together with weak-star convergence of window indicators, give a limiting state whose trace vanishes on area at least $a$. Indeed the squares of the traces converge in $L^1$. As in Section 4 we get equality, strong $H^1$ convergence, and the limiting indicator is the indicator of an optimal support by saturation. In particular the change to mean-one normalization is uniformly bounded.

A field with strictly positive area derivative at this limiting support gives, by transport and the bounded second derivatives of area and Rayleigh quotient, a comparison for small increases of area with cost bounded by a constant times the increase. The constants are uniform for compact interior area ranges by subsequence contradiction. For detail, the supremum of the area derivative over tangent fields of $C^2$ norm at most one is uniformly positive since a sequence on which it tends to zero would annihilate every divergence in the limit. The second derivatives of the flow Jacobians are bounded for this norm. Applying the comparison from the smaller optimal area proves the uniform one-sided cost used for deletion in [2]. In a flattened half-ball the harmonic replacement therefore has gradient difference norm $d_0$ satisfying $d_0^2\le C(r^2+rd_0)$ by the same energy and mass calculation as in (12) with scale one. The same iteration gives (1) and uniform convergence of states after extraction. Section 4 now gives convergence of the area and energy derivatives to those of the limiting optimizer. Positivity of their ratio uses the lower growth bound at just **one** optimizer in the fixed limit room. Sections 5--7 apply verbatim at gaps tending to zero, proving uniform separation.

**Small windows.** Write $e=\sqrt{a_i}$. The cutoff trial and mean-zero estimates in [3, (1)] are uniform by the chart and norm bounds just noted. In particular $E\asymp e$, $\|1-u\|_6\le C\sqrt e$, and $w_\delta=(1-u-\delta)_+$ has squared $L^2$ norm at most $C\delta^{-4} e^3$. The covering argument in [3, (3)] applies with the same constants. Indeed cut off $w_{1/2}$ around each radius-$e$ ball of a bounded-overlap cover. Its squared trace $L^4$ norm controls $e$ times the square root of the window fraction in that ball, and the sum of the local energy and cutoff costs is $O(e)$. Thus some ball contains a fixed fraction. Every weak limit of normalized window measures has an atom, so the supremum of the area derivative for fields of bounded $C^2$ norm is bounded below by $ca_i$ as above. The quotient derivatives are $O(e)$, giving a deletion cost $Ch/e$ for $0\le h\le ca_i$ by expansion from the smaller area. The harmonic replacement argument gives $d_0^2\le C(r^2/e+rd_0)$ and hence (1).

For the diameter input, the upper bound $\limsup E/e\le K$ uses just a fixed nearly optimal compact half-space trial in the uniform charts. The proof of [3, (7)--(8)] uses these bounds and a subsequence of the ordered covering fractions and scaled pairwise distances. For clarity, their square roots have bounded sum for a disjoint partition subordinate to the cover. Thus the limiting fractions sum to one by the summable $C/j^2$ bound on the ordered fractions. Group indices at bounded rescaled distance. Take any finite selection of indices. Choose $R$ large enough to contain the selected cells in their respective inner balls, using a selected representative for each group. Then cutting off $w_\delta$ around each selected group on scale $Re$, flattening and applying the half-space infimum gives
$$
 K(1-\delta)^2\sum_j\sqrt{b_j}
 \le (1+\delta)\liminf e^{-1}\int_{\mathcal U_R}|\nabla u|^2+C_\delta/R^2,
$$
where $b_j$ are the sums of the selected limiting fractions in their respective groups and $\mathcal U_R$ the disjoint union of the double balls. At fixed large $R$ chart errors tend uniformly to zero, and the cutoff error uses the stated $L^2$ bound. Sending $R$ to infinity then $\delta$ to zero shows all mass is in one group, and the energy divided by $e$ is tight around its first center by approaching total mass one. Any support point escaping at that scale would have $u\le1/4$ on a ball of radius $ce$ by (1). Cutting off $w_{1/2}$ around that point at radius $Re$ would give squared $L^6$ norm at least $c'e$, whereas the Sobolev upper bound is $o(e)+Ce/R^2$ for fixed $R$ by tightness. This is impossible. Thus (2) holds uniformly and the entire small-window argument applies.

**Nearly full windows.** The fully Dirichlet eigenvalues, including the second, converge by the min-max principle and uniform norm comparisons. The positive normalized ground states converge smoothly after pullback by elliptic boundary regularity and simplicity, hence $g_i$ converge smoothly too. The orthogonal coercivity proof in (8) works by compactness on the limit room, and the $H^2$ Dirichlet estimate is uniform for the smoothly converging coefficients. Thus (7)--(12) are uniform by the same arguments. In (13) use
$$
     C^*=\lim_{j\to\infty}\sup_{i\ge j,\ 0<b\le1/j} G_i(b)/b^{3/2}
$$
with $G_i$ defined in the individual rooms and $C_*$ from the limit room. The trial comparison and (8) give the uniform bounds, and the residual area tends to zero in the same rooms, so its normalized gain has upper limit at most $C^*$. Extracting a sequence approaching this supremum and then any sequence as before proves (13) with the same consequences. No further step in Section 8 requires a fixed room. This proves the uniform estimates at both endpoints.

**Passing connectedness to nearby rooms.** In the interior-area case the transported supports converge along the subsequence in Hausdorff distance to the support of the limiting optimizer. Every limit of support points lies in its trace zero set by uniform convergence, and every neighborhood of every point of that support has positive limiting window measure by weak-star convergence. A disconnected sequence would have partitions with uniformly separated parts, contradicting connectedness of the limit. Both endpoint sequences have already been excluded. This proves stability.

Finally, on a ball centered at zero one can verify the needed connectedness directly. Reflect a positive optimal state across any plane through zero. Polarizing by maximum and minimum on the two sides preserves the trace zero area, squared mass and gradient energy. Hence the polarized function too is optimal and solves the same interior eigenvalue equation. On either open half-ball the maximum of the state and its reflection agrees everywhere with one of them by the strong minimum principle applied to the two nonnegative differences. The state and its reflection are therefore ordered. Let $m=\int_\Omega x u(x)\,dx$. For a unit normal $n$, pairing points across the plane shows that the sign of $n\cdot m$ specifies the larger side, with equality forcing symmetry. If $m=0$ the state is radial, impossible since its trace zero area lies strictly between zero and full area. For two surface points $x,y$ with $m\cdot x<m\cdot y$, use the bisector plane through zero to see $u(x)\le u(y)$. By continuity the trace zero set is a closed spherical cap and is connected. The stability statement therefore applies. If no smooth neighborhood worked, a sequence of counterexamples with identifications within $1/i$ of the identity in $C^i$ would contradict it.

# References

1. A. Burchard, “Mixed eigenvalue problems,” problem 4 in [Oberwolfach Report 06/2009](https://publications.mfo.de/bitstream/handle/mfo/3107/OWR_2009_06.pdf).
2. X. Zhang and Z. Cui, [Sharp boundary continuity for every optimal heat-loss window](https://github.com/DelicateNorman/pc-3124/blob/767aa055a3f02eab9864c2b9a594c0102ebcae41/submission/proof.md), [submission 9260](https://github.com/OpenRSI-Foundation/physics-commons/issues/9260).
3. X. Zhang and Z. Cui, [Small optimal heat-loss windows can miss the unique point of greatest mean curvature](https://github.com/DelicateNorman/pc-3124/blob/0bf37e7a3fd9fab80af00b853a6f1e20a44aa70e/curvature/submission/proof.md), [submission 9290](https://github.com/OpenRSI-Foundation/physics-commons/issues/9290).
4. O. Savin and E. Valdinoci, [Some monotonicity results for minimizers in the calculus of variations](https://arxiv.org/abs/1209.1517), Sections 3.6 and 5.

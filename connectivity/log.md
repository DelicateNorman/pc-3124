# Work and verification log

26 December 2026 UTC. We checked the Physics Commons card, the 2009 Oberwolfach problem and the pinned proofs in #9260 and #9290. The relevant question concerns the support of the restricted surface measure for all optimizers. In particular a connected representative obtained by adding line segments of zero measure would give no information on this question.

## Window scale and smaller gaps

We first considered the scale of the diameter bound from #9290 and the limiting half-space variational problem. Polarization and harmonicity give disk convergence. A counterexample to the inference from convergence alone is a closed disk split by deleting a narrow open strip through its center, then scaled back to the original area. Both Hausdorff and measure convergence hold, while two disjoint components persist. We therefore took the separation of parts as a second scale.

At this scale the compensating flow must restore the **exact** area. At window area e² and gap length d the required time has order d²/e². The Taylor error in energy is O(d⁴/e³), negligible against d²/e. With insulating area e² it is O(d⁴/e), negligible against ed². The signs differ because the first area constraint is imposed on the zero trace and the second on the positive trace. As a separate check, under a local dilation by r the gradient term is proportional to r in three dimensions and the area to r². Normalizing the gradient to one gives the first coefficient 1/2. For an insulating patch the forcing at the optimum is twice the gradient term by amplitude variation. The objective under the same dilation is r−2r², giving the second positive-trace penalty 3/2 after reversing the sign for the area correction.

For compactly interior areas one cannot infer a positive first derivative solely from strict increase. The proof tests a limit optimizer at a contact point with square-root growth from #9260. A nonpositive penalty would force a free harmonic replacement which is positive there if the blowup is nonzero. This explains why the lower growth estimate is used.

The logarithmic cutoff follows the method of Savin and Valdinoci. Their Section 3.6 discusses homogeneous minimizers. The argument here works directly with the growth estimate and uses no homogeneity. With p the old gradient, h horizontal translation and a the gradient of the cutoff, solving the transpose derivative equations gives exact total gradient excess

$$
  \frac{2(h\cdot p)^2 |a|^2}{1-(h\cdot a)^2}.
$$

The rational check independently computes the gradients by elimination and the area derivatives by two-dimensional determinants. A unilateral translation has a first-order term which need not vanish. Pairing opposite shifts is essential. Both zero and nonzero limiting traces were considered. At a zero of an ordered limit, one of every pair of antipodal base points must be another zero. This excludes a vanishing-scale gap even if the limit vanishes identically, using the proved convergence of positivity areas.

## Near full Dirichlet area

We separately tested the opposite limit by writing the state as the Dirichlet ground state plus an orthogonal correction w. In the dual estimate, solving at the mixed eigenvalue cancels the interior term against the mixed equation. The two L⁴ trace factors then supply the additional area factor e, giving the L² bound e^{5/2}. The weaker bound e^{3/2} alone would fail to control the two-cutoff energy error. In the concentration argument the linear forcing can only increase under the split since the trace is nonnegative and the two cutoffs sum to at least one. The residual piece may be diffuse or empty. Bounding it by the original optimal gain at the residual area avoids a shape or connectedness assumption. The strict convexity exponent 3/2 precludes a positive fraction of mass splitting off. Using the limsup sequence first is needed to obtain the correct constant before addressing arbitrary sequences.

In this regime the proof uses convergence in measure of the insulating sets and local uniform convergence of the rescaled trace. It makes no global Hausdorff claim for the insulating sets. A point chain in the closed disk exterior suffices for the macroscopic contradiction. The covering and compactness arguments allow an arbitrary number of components at the outset.

Two independent internal readings rederived the area corrections, exact ordering, positivity convergence, the spectral estimate, the concentration inequality and its equality cases, and the path and compact separation arguments. The two pinned dependencies were rechecked against their public versions. The final proof states a partial result only. The constants are room-dependent and no decision is obtained for connectivity at intermediate areas.

## Varying rooms

We checked the stability argument against arbitrary smooth sequences of identifications. Compact interior area limits use a trial on a slightly larger window in the limit room before sending the area increment to zero. A varying near-full area requires a joint upper limit over both the room index and the insulating area. An iterated upper limit with the area sent to zero at each fixed room would not cover a diagonal sequence. For the residual part in (13), zero residual area contributes zero directly. Otherwise both parameters remain in the joint tail.

Under a physical dilation by t the eigenvalue scales by t^{-2}, surface area by t² and the square of the unit-norm Dirichlet normal derivative by t^{-5}. Thus the large-area leading coefficient times b^{3/2} has exactly the required eigenvalue scaling. The small-area first term K√a/V has the same scaling. In the ball argument the bisecting plane of two points passes through the origin. Additional exact arithmetic tests exchange 600 ordered point pairs and compare the sign against the first moment. The analytical argument uses arbitrary planes and continuity. No quantitative radius of the smooth neighborhood is claimed.

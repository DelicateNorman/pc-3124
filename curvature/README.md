# PC-3124 · Counterexample to the small-window curvature criterion

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Output](check_output.txt)

Question (3) has a negative answer. For a family of strictly convex near-spherical rooms there is a unique point of maximum mean curvature, and all optimal windows of sufficiently small area omit that point even from their support.

The proof first bounds the diameter of the entire support by a constant times the square root of the area in each fixed smooth convex room. It then derives a variation identity if a small window keeps touching a given point. The construction forces a nonzero value of that variation. This rules out exact containment and is compatible with convergence of the shrinking windows to the maximum. The proof extends the area-flow and harmonic replacement method of [our earlier answer to question (2)](https://github.com/OpenRSI-Foundation/physics-commons/issues/9260) and supplies all required small-area estimates. Question (1) remains outside the result.

## Checks

The proof is analytic. Optional checks use Python 3.12.3, SymPy 1.14.0 and NumPy 2.5.5 in the reference environment.

~~~sh
python3 -I submission/check.py
OPENBLAS_NUM_THREADS=1 python3 -I submission/replay.py
~~~

The symbolic script checks the polynomial profile, the order of contact, the Poisson equation and the flux normalization. It rejects a missing moment correction, reduced flatness and the opposite source sign. The second script uses Gauss quadrature to compare the volume stress, the boundary flux and the expression after rotation integration by parts. It uses the bump exp(−1/(1−t²)) for |t| below one, zero otherwise, with t = 5(z+1/2). The printed integral is per unit asymmetric perturbation. The two larger quadrature rules give about −0.161251005514 in all three evaluations. This is a diagnostic, with the strict sign proved analytically. The checks do not verify the compactness or elliptic estimates by computer.

To regenerate the PDF with Pandoc and pdfLaTeX, run

~~~sh
cd submission
pandoc proof.md -s --number-sections -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

[Selected timestamped operations](trace/actions.jsonl) document the development and verification steps. This is a partial action log.

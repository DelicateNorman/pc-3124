# PC-3124 · Sharp regularity of the optimal heat profile

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Checks](check_output.txt)

This proves question (2) for every smooth bounded convex three-dimensional room and every measurable minimizing window. The continuous ground state has optimal global Hölder exponent one half. The window agrees up to null sets with the boundary zero set, which equals its measure support. The proof also gives strict increase and local semiconcavity of the optimal eigenvalue as a function of area.

Connectedness of the support and the proposed curvature criterion remain open in this work.

## Checks

The proof is analytic. The optional script checks the local model and its sharpness with symbolic derivatives and rational inequalities, using Python 3.12.3 and SymPy 1.14.0 in the reference environment.

~~~sh
python3 -I submission/check.py
~~~

It tests the boundary conditions of the square root, a concrete sphere curvature estimate, and the growth exponent on 64 dyadic scales. It shows why dropping the curvature correction can fail, and why a cubic energy estimate cannot hold for the model edge. It is not a formal verification of the compactness, flow or partial differential equation arguments.

To regenerate the PDF with Pandoc and pdfLaTeX, run

~~~sh
cd submission
pandoc proof.md -s --number-sections -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

[Selected timestamped operations](trace/actions.jsonl) document the development and verification steps. This is a partial action log.

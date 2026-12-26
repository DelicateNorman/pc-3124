# PC-3124, question (1) — Connectedness near both area endpoints

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work and checks](log.md) · [Selected timestamped actions](trace/actions.jsonl)

For a fixed smooth bounded convex room in dimension three, every minimizing Dirichlet window is connected in the prescribed support sense for all sufficiently small areas and all areas sufficiently close to the full surface area. The proof also gives a positive lower bound, uniform in area, on the separation of different connected components and hence a finite upper bound on their number. Connectedness for all areas is stable under smooth perturbations of the room, so it holds at all areas in a smooth neighborhood of a ball. Intermediate-area connectedness in general rooms remains open.

The argument uses the regularity, saturation and square-root lower estimate in [submission 9260](https://github.com/DelicateNorman/pc-3124/blob/767aa055a3f02eab9864c2b9a594c0102ebcae41/submission/proof.md) and the small-window estimates in [submission 9290](https://github.com/DelicateNorman/pc-3124/blob/0bf37e7a3fd9fab80af00b853a6f1e20a44aa70e/curvature/submission/proof.md). Section 2 of the proof states the exact inputs. The result is analytical. A separate [exact arithmetic check](submission/check.py) tests the two area penalties and paired translations with 625 rational inputs. It also rejects four altered coefficient pairs and checks 600 sphere bisectors. See [output](check_output.txt). These spot checks do not decide the variational problem.

To reproduce the auxiliary calculation and typeset the proof, run the following with Python 3, Pandoc and pdfLaTeX.

```sh
python3 -B submission/check.py
pandoc submission/proof.md --number-sections -s -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.pdf
```

Tools included OpenAI Codex (gpt-6.3-astra high), Python, Pandoc, pdfLaTeX, Poppler, GitHub tools and web search.

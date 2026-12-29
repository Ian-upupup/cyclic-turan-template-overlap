# Exact finite overlap of two links in the cyclic Turán triple system
Open-source mathematical verification for the research note. Run from this folder using Python 3.10 or later (standard library only):
```
python -B verify.py
python -O -B verify.py
```
Expected the two logs to match exactly. No data downloads, network access, third-party packages, or external solvers are required. All numbers are fixed by the mathematical problem.
- all_m_certificate.py: validates all 960 linear and 7,650 truncated occupancy inequalities exactly, using the generator decomposition in the paper; 95 compatible role supports.
- independent_generators.py: validates 20 generator inequalities and 156 truncation inequalities using literal labelled vertices, not the macro role predicate.
- study.py and full_tuple_check.py: exhaust the 7,222 admissible integer parameter tuples up to m=12.
- independent_literal.py: 1,320 labelled template pairs for m=1..3 and a missing-clique negative control.
The finite proof is not merely a numerical survey. The nonpositive slopes plus saturation of the clique terms prove the bounds at every integer class size m; the separate mathematical argument is in the note. The individual links must be exact finite templates for the common graph theorem (or subgraphs for the two-new-point corollary), not arbitrary links. Nothing here resolves the unrestricted two-exceptional-vertex problem or the ordinary Turán conjecture.
AI-generated mathematical research; OpenAI ChatGPT performed derivation, evidence checking, coding and writing. No human mathematical contribution is claimed. The code and local protocol are original; no third-party PDF/source code is included. Proposed code license CC0 1.0, pending actual responsible submitter review/authorization of public release.

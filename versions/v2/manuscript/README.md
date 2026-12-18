# Powers of trace distance separate complete and conditional contraction

Haobo Ma and Wenlin Zhang. Creative Commons Attribution 4.0 International.

Build `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`) or run
`pdflatex note.tex` twice. The bibliography is contained in the TeX source.

Theorem 1 gives the effect of powers of trace distance on the complete and
conditional coefficients of every finite-dimensional channel. Corollary 2
gives both coefficients for a channel with a replacement component when
the other component can distinguish two inputs perfectly. Proposition 3
gives the exact squared-distance conditional bound at every input value.
These three results have written proofs in the note.

The Lean declaration `FaithfulConditionalGap.result` gives a faithful
divergence and a qubit channel with complete coefficient at most `1/4`
and conditional coefficient at least `5/12`.
[Lean source at the specified revision](https://github.com/the-omega-institute/trureturing/blob/34f87349e8da902d47b0dc3737cbcc10597b8831/D5/S3/Quantum/Divergence/FaithfulConditionalGap.lean#L469)

Run `python3 verify.py` with Python 3.10 or later. It computes exact
rational trace distances for the binary channel and the three reference
flags, including the `5/12` example. It evaluates 4,224 admissible ratios
on the grid with channel strength and reference distance in multiples of
`1/32` and exponents 1 through 4. It also checks the squared-distance
profile's polynomial identity and the bound on the marginal-to-input
distance ratio on a 2,197-point rational grid.

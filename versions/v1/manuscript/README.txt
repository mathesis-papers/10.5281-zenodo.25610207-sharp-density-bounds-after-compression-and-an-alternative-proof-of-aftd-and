Sharp density bounds after compression and an alternative proof of AFTD and Eriksson's four-period result on Jalan's pinwheel covering conjecture
Haobo Ma and Wenlin Zhang, CC BY 4.0

Run "tectonic note.tex" with Tectonic 0.17.0 or run "pdflatex note.tex"
twice. All references are in note.tex.

Run "python3 verify.py" using Python 3.8 or later and the standard library.
The integer inequalities in Appendix A cover 1,840 unsaturated pairs
and 280,598 prefixes. Of the latter, 280,524 pass at the first endpoint,
72 pass at the later endpoint with 1,734 direct inequalities, and two
use explicit schedules. The checker tests wraparound gaps in the
39-slot labelled cycle. The affine estimate in Section 4 extends these
finite results to all fourth periods.

The seven-slot totals 949/840 and 65/56 are checked with exact fractions.
The weight comparison for 3 <= L <= 64 and 3 <= r <= 32 and the two-team
bound in the ranges printed by the program illustrate the written proofs.
In the two-team check A and B denote the two rounded periods. For each
first multiplicity x, y is the largest nonnegative integer satisfying
x/A + y/B < 1. For positive y the checker compares the original density
at both minimal periods with g(A-1) by clearing denominators.

The declaration jalan_conjecture_eight_one_four_periods proves leastness
on positive slots for real cutoffs. The declaration four_period_threshold
proves sufficiency on integer slots with rational density.
https://github.com/the-omega-institute/trureturing/blob/ffab768f8409d9b440e0f0584722ed664807c6ba/D5/S3/Combinatorics/PinwheelCovering/FourPeriodUpperBound.lean

Sections 2 and 3 and the dyadic two-team criterion in Section 5 are
written proofs. The general density comparison in Section 3 uses AFTD's
theorem for arbitrary numbers of periods at spacing two.

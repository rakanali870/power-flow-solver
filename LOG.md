## Dec 16
- Set up the project: venv, requirements.txt, folder layout (src/powerflow, tests, cases, scratch).
- Wrote scratch/complex_check.py: abs(3+4j) = 5.0, conjugate = (3-4j).
- Learned: git add -> commit -> push (add alone doesn't upload); .venv stays off GitHub on purpose.
## Dec 16
- Day 1: computed y = 1/(0.1 + j0.2) = 2 - j4 by hand and checked it in Python (scratch/admittance_check.py), plus magnitude and angle with abs() and np.angle().
- Learned: every file needs its own imports (import numpy as np); the venv must be active for numpy to load. np.angle() gives radians by default.
- Day 2: derived the Ybus rules myself from "current leaving a bus" on a 3-bus example. Diagonal = sum of y's touching the bus. Off-diagonal = -y of the line between them, 0 if no line.
- Mistakes to remember: mixed up y12 and y13 at first (caught it with the symmetry check); confused the negative (flips both signs) with the conjugate (flips only the j part).
- Key idea: the table holds only the numbers in front of V1, V2, ... - no voltage values needed.
- 2-bus table done: diagonals = 2 - j4, off-diagonals = -2 + j4. Matches the roadmap.
## Dec 17
- Labeled each line by the buses it connects (y12, y13, y23) instead of A, B, C.
- Computed the admittances: y12 = 2 - j4, y13 = -j10, y23 = 2 - j6.
- Mistakes to remember: got the denominator wrong on y12 at first (0.1^2 + 0.2^2 = 0.05, not 0.14); forgot that 1/j = -j, so y13 came out as +j10 instead of -j10.
- Watch out: y13 (the line) is -j10, but Y13 (the table entry) is -y13 = +j10.
- Built the 3x3 table with letters first, then numbers, and checked it against the roadmap. Checks: table is symmetric, every row sums to 0.
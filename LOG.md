## Dec 16 (early morning) - Day 0
- Set up the project: venv, requirements.txt, folder layout (src/powerflow, tests, cases, scratch).
- Wrote scratch/complex_check.py: abs(3+4j) = 5.0, conjugate = (3-4j).
- Learned: git add -> commit -> push (add alone doesn't upload); .venv stays off GitHub on purpose.


## Dec 16 (evening) - Day 1 and Day 2 done
- Day 1: computed y = 1/(0.1 + j0.2) = 2 - j4 by hand and checked it in Python (scratch/admittance_check.py), plus magnitude and angle with abs() and np.angle().
- Learned: every file needs its own imports (import numpy as np); the venv must be active for numpy to load. np.angle() gives radians by default.
- Day 2: derived the Ybus rules myself from "current leaving a bus" on a 3-bus example. Diagonal = sum of y's touching the bus. Off-diagonal = -y of the line between them, 0 if no line.
- Mistakes to remember: mixed up y12 and y13 at first (caught it with the symmetry check); confused the negative (flips both signs) with the conjugate (flips only the j part).
- Key idea: the table holds only the numbers in front of V1, V2, ... - no voltage values needed.
- 2-bus table done: diagonals = 2 - j4, off-diagonals = -2 + j4. Matches the roadmap.


## Dec 17 - Day 3 (3-bus table by hand)
- Labeled each line by the buses it connects (y12, y13, y23) instead of A, B, C.
- Computed the admittances: y12 = 2 - j4, y13 = -j10, y23 = 2 - j6.
- Mistakes to remember: got the denominator wrong on y12 at first (0.1^2 + 0.2^2 = 0.05, not 0.14); forgot that 1/j = -j, so y13 came out as +j10 instead of -j10.
- Watch out: y13 (the line) is -j10, but Y13 (the table entry) is -y13 = +j10.
- Built the 3x3 table with letters first, then numbers, and checked it against the roadmap. Checks: table is symmetric, every row sums to 0.


## Dec 17 (evening) - Day 4 done 
- Saved the 3-bus grid in cases/three_bus.py as a list of (from_bus, to_bus, R, X) tuples.
- Wrote build_ybus(lines) in src/powerflow/ybus.py: finds the bus count, makes a blank complex table with np.zeros((n, n), dtype=complex), then for each line computes y = 1/(r + x*1j) and adds it into four cells. Output matches my Day 3 hand answer.
- Learned: data (cases/) stays separate from logic (src/); the lines list has one row per LINE, the table has one row per BUS; run scratch files with python -m scratch.name, not the play button.
- Mistakes to remember: wrote lines[0] instead of line[0]; put code after return (never runs); np.complex no longer exists (use complex); read cells out of the table instead of adding into it; used [a, b] for all four cells so everything cancelled to 0. Correct cells: [a,a] and [b,b] get +y, [a,b] and [b,a] get -y.


## Dec 18 - Day 5 done, Checkpoint 1 complete
- Added cases/two_bus.py (one line: 1-2, R = 0.1, X = 0.2).
- Wrote tests/test_ybus.py with three tests: 3-bus table, 2-bus table, and every row sums to zero (np.sum(..., axis=1)). All compare with np.allclose, since == fails on rounding noise like 2.0000000000000004 and doesn't work on whole arrays. Run with python -m pytest: 3 passed.
- Broke a test on purpose (changed an expected value) to confirm it actually fails, then fixed it.
- Removed the temporary print() lines from build_ybus; tests still pass.
- Learned: assert is a keyword (no =); import a variable with from folder.file import name; one test function per case so one failure doesn't hide another.
- Mistakes to remember: importing lines from both case files with the same name made the second overwrite the first, so the 3-bus test silently ran on 2-bus data. The test caught it (shapes (2,2) vs (3,3)); fixed with "import lines as lines3". Also used np.zeros(3) for the 2-bus row sums; the length has to match the grid.

## Dec 19-22 - Week 2 Day 1 done (power at a bus)
- Background: read up on phasors, real/reactive power and S = V x conj(I). Learned what reactance is (stores and gives back energy instead of burning it) and why an inductor's is positive (+jX). Added inductor, capacitor and transformer to the glossary; reactance lesson in the Concepts tab.
- By hand, 2-bus grid with V1 = 1.0 at 0 deg, V2 = 0.95 at -3 deg: converted V2 to a + jb with magnitudecos(angle) and magnitudesin(angle) -> 0.949 - j0.050. I1 = 0.301 - j0.106, I2 = -I1 (one line, so current out of bus 1 = current into bus 2). S1 = conj(I1) = 0.301 + j0.106 (since V1 = 1); S2 = -0.291 - j0.085.
- In code (scratch/power_check.py): V built with np.radians, np.cos, np.sin; I = Ybus @ V; S = V * np.conj(I). All values match my hand work.
- Learned: one current and one S per BUS, not per Ybus cell (the row sums fold 4 cells into 2 currents). @ = matrix multiplication (row times column); * = element by element (each bus with its own current). NumPy trig uses radians. Negative P = the bus is using power.
- Why S1 is bigger than what bus 2 receives: the 0.010 gap is line loss, power turned into heat by the line's resistance. Loss = |I|^2 x R = (0.301^2 + 0.106^2) x 0.1 = about 0.010.
- Mistakes to remember: used +y instead of -y for the off-diagonal Y12; forgot the conjugate at first; wrote cj instead of c*1j; renamed variables but left the old names in the cos/sin lines.
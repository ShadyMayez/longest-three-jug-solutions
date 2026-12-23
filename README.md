# The longest shortest solutions of the three-jug puzzle

Paper, programs and a partial Lean check by **Shady Mayez**: [longest-three-jug-solutions.pdf](longest-three-jug-solutions.pdf)

Three jugs hold some water, and one may only pour from one jug into another until the first is empty or the second is full.
How many pours can a solvable puzzle need? In 2015 [Stan Wagon asked](http://stanwagon.com/potw/current_solutions/s1204.html)
whether any case is worse than (4/3)(A − 2), where A is the largest capacity. The paper proves that for whole litres and A ≥ 3
the exact maximum is

max( 2⌊(A+1)/2⌋, 2⌊(2A−4)/3⌋ ),

so the answer is no for all A ≥ 10. It also bounds the number of pours by the total amount T of water (at most half of all
capacities together): T + 1 pours are enough for whole litres. This proves a conjecture of Piotr Zieliński from 2015, who
guessed T + 3. For T > A and T ≥ 10 the exact maximum is 2⌊T/2⌋ − 2. For real contents the paper proves two further bounds.

## Access

This repository is private. The code and data are **available from the author on request**, so that editors, referees and
readers can review the code and reproduce the results. Please write to
[shadymayezs@gmail.com](mailto:shadymayezs@gmail.com) and name the GitHub account that should get access. No licence for
reuse has been granted.

## Contents

| Path | What it is |
|---|---|
| `longest-three-jug-solutions.tex`, `.pdf` | the paper |
| `checks/` | programs that test the theorems by playing the puzzle; `checks/reviewer/` has the separate programs of the sceptical AI reviewer (`total/`: for the theorem on the total amount) |
| `lean/ThreeJugsCheck.lean` | Lean 4 proofs of a few parts only; the theorems themselves are not formalized |
| `prior-art-search.md` | where earlier solutions were looked for, what was found, and what could not be checked |

## Reproducing the results

`checks/run_checks.sh` (Linux, gcc with OpenMP; a few seconds) compares Theorems 1 and 2 with all puzzles up to A = 40 and with
near-extremal ones for A = 99, 100, 101, and Theorem 4(a) and its corollary with all puzzles up to T = 32. `checks/run_checks.sh 56 60` repeats
the complete searches quoted in the paper.
`python3 checks/brute_force.py` also tests fractional contents. The Lean file needs Lean 4.37.1 with mathlib.
Paper: `latexmk -pdf longest-three-jug-solutions.tex`

## Status

The proofs, programs and text were produced with Claude, an AI system by Anthropic, at the request of the author. A second
instance of the same system tried to refute them, twice for Theorems 1–3 and once for Theorem 4; its corrections are included. No mathematician has checked the paper yet.
No earlier solution was found, but unpublished work cannot be excluded.

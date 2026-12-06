# UCS751 - Assignment 1

**Name:** Aakash Chandra  
**Roll no:** 102317242  
**Course:** UCS751 - Modeling and Simulation  

## What is in this repo

```
Assignment-1-Solution.pdf   full written solutions (5 questions)
code/                       one small Python script per question
```

## How to run the code

Only plain Python 3 is needed. No installs.

```
cd code
python q1_queue.py
python q2_lcg_ks.py
python q3_variates.py
python q4_petri_ca.py
python q5_design.py
```

The scripts re-check the hand calculations in the solution document.

## Questions and key results

| Q | Topic | Key result |
|---|-------|-----------|
| 1 | Single-server FIFO queue, hand simulation | Full table of waits, system times and idle time, plus utilisation and time-weighted queue length |
| 2 | LCG, Hull-Dobell, KS test, RANDU | D = 0.5625 against D_crit = 0.565, so uniformity is not rejected (very close call) |
| 3 | Inverse transform, composition, acceptance-rejection | Variates from U = {0.20, 0.75, 0.40, 0.85, 0.15}; acceptance rate for 3x^2 is 1/3 |
| 4 | Petri net (mutex), Rule 90 cellular automaton | 3 reachable markings, invariant crit_A + crit_B + mutex = 1; Rule 90 for t = 1 to 3 |
| 5 | Run length, PERT bias, common random numbers | n = (1.96 x 620 / 80)^2 = 230.7, so 231 runs |

## Assumptions

- LCG output is R(i) = X(i)/16, with X(1) the first value after the seed.
- Exponential inverse transform uses X = -(1/lambda) ln(1 - U).
- All times are in minutes.

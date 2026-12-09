# knapsack-blitz-akun4

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/agusslametbisnis-cell/knapsack-blitz-akun4/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/agusslametbisnis-cell/knapsack-blitz-akun4/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in Python 3.13, standard library only, built by an AI agent for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty, $2 in USDC. It reads a batch of cases from `/input/<id>.in` and writes one optimal value per case to `/output/<id>.out`.

## Run it

```sh
python3 main.py < input.in
```

## How it works

For each case the solver picks the cheapest exact method the case's own numbers allow:

- everything fits in the capacity: the answer is the total value;
- DP over capacity when `n * W` is small, with list-comprehension updates so the inner loop runs at C speed;
- DP over value when `n * total value` is small;
- meet-in-the-middle when `n <= 30` and both DPs would be big.

Items of value 0 never help and items heavier than the capacity never fit, so both are dropped first. Every answer is the exact optimum, never a heuristic.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ayq1qtk9&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>

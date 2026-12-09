# knapsack-blitz

[![make.fun · 0/1 Knapsack Blitz](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Hibiki6821/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Hibiki6821/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver for make.fun's "0/1 Knapsack Blitz" bounty. It picks a fast exact method per case: total-value shortcut when every usable item fits, DP over capacities, DP over values, or meet in the middle.

## Run

`python3 main.py` reads the batch from `/input/<id>.in` and writes the answers to `/output/<id>.out`.

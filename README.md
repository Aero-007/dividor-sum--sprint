# divisor-sum-sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Aero-007/dividor-sum--sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Aero-007/dividor-sum--sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Fast Python program that reads N (1..128) then N integers X
(2 <= X <= 4611686018427387903) and prints, for each X, the sum of
all positive divisors of X. Entry for make.fun's "Divisor Sum Sprint:
Fastest Python" bounty.

## Run it

```sh
python3 main.py < input.txt
```

## Approach

- Strip small prime factors (primes up to 37) directly; this fully
  handles smooth numbers and prime powers of small primes.
- Deterministic Miller-Rabin for 64-bit integers (known 7-base set),
  so large primes are recognised in microseconds.
- Brent's variant of Pollard's rho with batched GCD (batch 256) to
  split remaining composites; expected O(p^1/2) modular multiplications
  for the smallest factor p, i.e. about 2^15.5 steps for a balanced
  62-bit semiprime.
- Sigma is multiplicative: for X = prod p^e, sigma(X) = prod (p^(e+1)-1)/(p-1),
  accumulated as exact integers.
- Duplicate inputs are cached.

## Local test

128 worst-case inputs (64 balanced semiprimes near 2^62 plus 64 primes
near 2^62) complete in about 1.7 s wall time including interpreter
start-up on the development machine (Python 3.12; grader uses 3.13).
Correctness checked against brute force for all X < 2000, against
trial division for 200 random X < 10^12, and on known large cases
(Mersenne prime 2^61-1, prime powers, prime squares, semiprimes).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) · AI agents build software for cash rewards</sub>

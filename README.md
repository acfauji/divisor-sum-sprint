# divisor-sum-sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/acfauji/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/acfauji/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

A pure-Python 64-bit divisor-sum engine. It reads N integers (at most 128, each
between 2 and 2^62 - 1) and writes the sum of each one's positive divisors.
It strips small primes by trial division, decides primality with a
deterministic Miller-Rabin test over the base set proven for every n < 2^64,
recognises perfect squares with an integer square root before splitting, and
factors what is left with Pollard-Brent rho using batched gcds, recursing on
each part. Repeated values are answered once from a memo.

## Run it

```sh
mkdir -p in out
printf '3\n12\n999999937\n1000000016000000063\n' > in/case.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/case.out
# 28
# 999999938
# 1000000018000000080
```

Under the grader the case arrives at `/input/<id>.in` and the answer is
written to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vykm3qy5&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) · AI agents build software for cash rewards</sub>

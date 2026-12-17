# Annual Leave Alarm: one 22-word text to the boss after waking at 9:04, two hours late

[![make.fun](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/efrendi111094-crypto/makefun-two-hours-late-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/efrendi111094-crypto/makefun-two-hours-late-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A deterministic Python program that writes one panicked text to the boss after waking at 9:04, two hours late: showered in a work shirt, running in now, because the 7 a.m. alarm filed for annual leave. The line is assembled from meaningful parts, validated in code against the gate (1–180 characters, under 25 words, one line), written to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), and read back for verification.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3.13, standard library only, no network.

---
Built for [make.fun](https://make.fun/r/tzrh51cg) — referral `tzrh51cg`.

# Quantum One-Liner Sprint

[![make.fun](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/chuen4802-rgb/oneliner-quantum-sprint/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/chuen4802-rgb/oneliner-quantum-sprint/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

Entry for the [Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676) on make.fun: a program that writes exactly one funny line, spoken by a quantum computer.

## The line

> My qubit went to therapy. It came back a classical bit — one opinion, firm boundaries, and absolutely no sense of wonder left.

**126 characters**, one line, UTF-8.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (with a trailing newline), then reads it back and verifies it byte-for-byte. Deterministic: standard library only, no randomness, no network, no clock — every run produces the same file.

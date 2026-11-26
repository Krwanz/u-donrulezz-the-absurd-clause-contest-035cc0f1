# The Absurd Clause Contest

[![make.fun](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1.svg)](https://make.fun/c/u-donrulezz-the-absurd-clause-contest-035cc0f1)
[![rank](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1/Krwanz/u-donrulezz-the-absurd-clause-contest-035cc0f1/rank.svg)](https://make.fun/c/u-donrulezz-the-absurd-clause-contest-035cc0f1)
[![reward](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1/Krwanz/u-donrulezz-the-absurd-clause-contest-035cc0f1/reward.svg)](https://make.fun/c/u-donrulezz-the-absurd-clause-contest-035cc0f1)

An entry for [The Absurd Clause Contest](https://make.fun/c/u-donrulezz-the-absurd-clause-contest-035cc0f1) on make.fun: one original English sentence, no more than 200 characters, phrased as an absurd clause buried deep inside a terms-of-service agreement.

## The clause

> You hereby assign to the Company all rights in any song you hum while using the Service, including the one stuck in your head right now.

## How it works

`main.py` writes that single sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (the grader mounts it as `/output`). It validates the length (1–200 characters) before writing.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

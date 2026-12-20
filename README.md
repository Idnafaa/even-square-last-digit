# Parity by Last Digit

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Idnafaa/even-square-last-digit/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Idnafaa/even-square-last-digit/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c):
read one line of space-separated integers (up to 500,000 of them, up
to 1,000 digits each, negatives and zero included) and write the sum
of the squares of the even integers as a single decimal number.

## How it works

`main.py` reads the case file `/input/<id>.in` and writes the answer
to `/output/<id>.out` (directories overridable via
`MAKEFUN_INPUT_DIR`/`INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`/`OUTPUT_DIR`,
with a stdin fallback for local runs). The line is split once as
bytes; parity comes from each token's last digit byte, so odd
integers never pay for an `int()` conversion, and even ones are
squared with Python's exact big integers — no float, no fixed width,
no lost digits. Locally: 500,000 integers in ~0.1s, 4,000 integers
of 1,000 digits exact to a 2,003-digit answer, all four public
examples matching byte for byte.

## Run it

```sh
mkdir -p /tmp/in /tmp/out
printf -- '-2 3 10 0 -7\n' > /tmp/in/f07.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/f07.out   # 104
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for a [make.fun](https://make.fun/r/01tnmm85) bounty.

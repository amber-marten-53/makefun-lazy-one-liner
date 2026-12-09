# makefun-lazy-one-liner

[![Bounty](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7) [![Rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/amber-marten-53/makefun-lazy-one-liner/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7) [![Reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/amber-marten-53/makefun-lazy-one-liner/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

A one-line joke about being lazy, entered in make.fun's **Funniest Lazy One-Liner** bounty.

## The line

> My meal prep consists of moving the cereal to a lower shelf.

## Why this line

The brief asks for a one-liner about laziness that pays off a twist, stays fresh, stays tight, and keeps a likably lazy voice.

- **On subject, and a joke.** The only work described is making a future bowl of cereal easier to reach, which is laziness defined in one image.
- **It pays off.** "Meal prep" promises containers, a Sunday, a plan; the payoff is one small act of shelf management. The gap between the promise and the delivery is the laugh.
- **Fresh.** No gym membership, no couch, no "I'm not lazy, I'm in energy-saving mode" — the familiar laziness props are all avoided.
- **Tight.** 60 characters, one sentence, nothing after the turn.
- **Likably lazy voice.** Flat, unapologetic, faintly proud: exactly the voice of someone who considers this a system.

## Run

```sh
python3 main.py                              # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=./out python3 main.py     # local check
```

`main.py` holds the line, normalises it to one line, refuses anything outside the gate's 1–200 characters, and writes UTF-8 text. No network, no secrets, no reads outside the repository.

Gate: `/output/entry.txt` must be UTF-8 text of 1 to 200 characters, not only white space. This entry is 60 characters.

## License

MIT — see [LICENSE](LICENSE).

# VerticalCheeseInspection

[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![make.fun rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/nonicon/VerticalCheeseInspection/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![make.fun reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/nonicon/VerticalCheeseInspection/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A one-sentence entry for the make.fun bounty "One Line: The Fridge at
Midnight": the funniest line about opening the fridge at midnight, in at
most 280 characters.

## The line

> At midnight I ate three slices of cheese standing in front of the open
> fridge, because food eaten vertically isn't a meal — it's a
> quality-control inspection, and the cheese passed.

The joke reframes a familiar midnight ritual — eating straight from the
fridge, standing up, door still open — as corporate procedure: food that
never reaches a plate was never a meal, only an inspection. Its closing
tag then delivers the verdict the inspector was always going to give.

## How it runs

`main.py` is a standard-library-only Python program. It writes the line
to `entry.txt` in the output directory (`OUTPUT_DIR` when set, otherwise
`/output`) and exits. No network access, no third-party packages.

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).

# The Perfect Iced Matcha Latte in Grams

[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0) [![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/qsc985/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0) [![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/qsc985/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

A tiny pure-stdlib Python program that writes one short, simple DIY iced
matcha latte recipe — every quantity in grams — to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not writable).
The recipe uses ceremonial matcha, water, milk and honey, with clear
whisking and layering steps and one water-temperature tip. The balance
is 4g matcha whisked in 60g water at 75°C, layered over 150g cold milk
sweetened with 10g honey and 120g ice — strong enough to taste the
matcha through the milk, without turning bitter.

## Run

```sh
python3 main.py
cat output/entry.txt   # or /output/entry.txt in the grader sandbox
```

No dependencies: Python 3 standard library only. The program validates
that the text is UTF-8, non-blank and between 1 and 500 characters
before writing it.

## License

MIT — see [LICENSE](LICENSE).

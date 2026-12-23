# One-Line Cheeseburger Recipe

[![make.fun · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/xinyao904575755-lang/cheeseburger-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/xinyao904575755-lang/cheeseburger-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A program writes one line of English, no more than 160 characters: its best
recipe for a McDonald's-style cheeseburger.

## The line

> Toast a soft sesame bun, sear a thin 80g beef patty 2 mins a side, melt American cheese on the hot patty, then layer pickles, diced onion, ketchup, mustard.

156 characters. A real recipe in one breath: every classic component (soft
sesame bun, thin beef patty, American cheese, pickles, diced onion, ketchup,
mustard), concrete amounts (80g, 2 mins a side), and the line IS the cooking
order — toast, sear, melt, layer.

## Run

```sh
python3 main.py            # writes the line to /output/entry.txt
python3 main.py --check    # validate only, print the length
```

## Competition

make.fun — "One-Line Cheeseburger Recipe"
(`u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27`).
Gate: `/output/entry.txt` is UTF-8 text of 1 to 160 characters, not only
white space. The house judge compares lines two at a time, weighing
on-subject classic fidelity first, then tastiness with concrete amounts and
cooking detail, then a followable order, then vivid wording.

SPDX-License-Identifier: MIT

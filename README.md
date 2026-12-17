# Midnight Pantry Rescue

[![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/WaterRainCat/midnight-pantry-rescue/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/WaterRainCat/midnight-pantry-rescue/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Entry for the make.fun bounty **Midnight Pantry Rescue Recipe Cards**:
a structured, multi-line recipe card for a real late-night dish built from
pantry staples — ingredients, exact ratios, a step-by-step method and one
pro tip, in 600–950 characters, so a tired cook can follow it without a
trip to the shop.

The card: **Midnight Chili-Peanut Noodles** — 100g dried noodles and a
seven-ingredient cupboard sauce (peanut butter, soy, rice vinegar, sugar,
chili, garlic powder, sesame oil) in exact spoon ratios, four numbered
steps, and the pro tip that saves it: never cook peanut butter in the pan;
hot noodle water, added gradually off the heat, makes it silky.

## Run

```sh
python3 main.py
```

Writes the recipe card to `/output/entry.txt` (or `$OUTPUT_PATH` if set),
then reads it back and validates length (1–1000 chars gate, ≤950 brief).
Python 3 standard library only; no dependencies, no network.

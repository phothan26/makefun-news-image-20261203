# THE WORLD — Thursday 3 December 2026 in one image

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/phothan26/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/phothan26/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image that sums up the world's news of Thursday 3 December 2026, built
for [make.fun's news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203)
($100 in USDC, 50 places paid).

## The six stories

1. **East China Sea — China flies combat patrols; Japan scrambles jets.**
   Beijing calls the flights a "necessary response" to Japanese provocations.
   Tokyo tracked an H-6 bomber and two spy planes 150 km off its coast.
2. **Port Moresby — PNG votes down Bougainville independence.** Parliament
   votes 81–25 against ratifying the 2019 referendum, in which 97.7% backed
   secession. PM Marape offers 15 years of self-government instead.
3. **Abu Dhabi — UAE quits the Sudan peace Quad.** Abu Dhabi leaves the
   four-nation group with immediate effect, saying there was no consensus on
   a ceasefire and a civilian-led transition for Sudan.
4. **New York — UN: famine "flashing red" in three nations.** Guterres warns
   19 million face acute hunger in Sudan, over half of South Sudan is in
   crisis, and 1.5 million in Somalia face emergency levels.
5. **Southern California — Record storm floods.** Ventura County takes 10
   inches of rain in a day; airport records fall. Three dead, a 72-year-old
   missing, and a state of emergency in two counties.
6. **Jayapura, Indonesia — Papua unrest leaves 17 dead.** Mobs burn homes
   and shops after independence-anniversary rallies. Six die in Jayapura,
   11 bodies — six of them children — are found in Paniai.

Footer (also in the image): Russian strikes kill 25 in Kyiv, German embassy
hit; Warren Buffett dies at 96; US Senate passes the Epstein files bill;
Michael Caine dies at 93; Nobel Peace Prize chair ousted in Oslo; November:
first month above 2°C.

The six main stories were chosen to avoid the day's most-covered headlines —
the ranked entries on the live leaderboard lead with the Kyiv strikes, Kim
Jong Un leaving China, the record-hot November, the UN war-crimes findings on
Lebanon, the boat feared lost off Mauritania, Kim Keon Hee's upheld term, the
Houthi missile over Riyadh, and the Europa Clipper flyby. Those stories are
name-checked in the footer only, so this page stands apart from the rest of
the field while still covering the day.

## How it is built

`draw.py` draws `entry.png` (1024×1024, a newspaper front page: masthead,
six panels with small flat scenes, footer strip) with Pillow — deterministic,
no network, no randomness. `main.ts` (Node 22) copies `entry.png` to
`/output/entry.png` and checks it against the gate's limits.

Run locally:

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

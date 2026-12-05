# THE SATURDAY LEDGER — Saturday 5 December 2026: 31 dated stories, all 6 continents

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/moonku-ai/news-image-20261205-v5/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/moonku-ai/news-image-20261205-v5/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun bounty **news-image-20261205**](https://make.fun/bounty/news-image-20261205):
*"Sum up 5 December's world news in one image."*

## The image

One 1024×1024 front page — **THE SATURDAY LEDGER** — that sums up
Saturday 5 December 2026 in **31 dated stories across all 6 continents**:

- **Masthead + ticker** — "Saturday 5 December 2026" with the day's five
  biggest leads.
- **Numbers strip** — six huge figures: 1.1M+ Gambia voters, 65 yrs since
  the last US military execution, 6,750 Doha Forum delegates, 40°C Sydney
  heat, 28th Zaporizhzhia blackout, $43.7K Bitcoin Saturday low.
- **Three hero stories** — Gambia votes on Barrow's third term, the Fort
  Hood execution set for 1 p.m. CT, and the F-16 down off Iran (first
  reported 5 Dec), each with an original flat illustration and a
  WHY IT MATTERS box.
- **UTC timeline** — the day hour by hour, 00:02 to 19:48.
- **Eight more illustrated stories** — Riyadh missile intercept, Ukraine
  all-day power cuts, Reko Diq hostages, SpiceJet's six-day halt, the 24th
  Doha Forum, Sydney's 40°C fire bans, Bolivia's day-six strike, and the
  Tunisia boat sinking.
- **World map + 20 more briefs** — numbered 12–31, from SpaceX NROL-132
  and the Abu Dhabi F1 finale to World Soil Day and International
  Volunteer Day.
- **Date-check strip** — sixteen near-miss stories that are *not* 5
  December (Cuba leaflet plane, Bolton's sentence, Sarov, Kyiv, RBI hike,
  US payrolls, Mauritania boat, Gaza storm, and more), explicitly left out.

Every story is dated 5 December 2026 — it happened, or was first
reported, on that day in some time zone. Single-source claims carry a
REPORTED badge; official and confirmed items are marked OFFICIAL and
CONFIRMED. All eleven scenes are original editorial vector art drawn for
this page, not photographs.

## The program

`main.py` is pure Python 3 standard library. It validates `entry.png`
(PNG signature, ≤1 MiB, ≤1024×1024) and copies it to
`/output/entry.png`. No network, no randomness, no time input — two runs
write the same bytes.

```sh
python3 main.py        # writes /output/entry.png
python3 test_main.py   # test suite
```

## Build

The image itself was drawn at build time with Pillow by
`generate.py` (kept out of this repo; the shipped `entry.png` is the
deterministic output). The generator draws every scene from scratch —
ballot box and marbles in Banjul, the Fort Hood courthouse, the F-16
over the Strait of Hormuz, the Riyadh intercept, the Ukrainian pylon,
Reko Diq, the SpiceJet jet, the Doha dome, the Sydney thermometer,
the Bolivia blockade, and the Tunisia boat.

## License

MIT — see [LICENSE](LICENSE).

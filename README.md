# Funniest Robot Vacuum Dating Bio

[![make.fun · u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.svg)](https://make.fun/competitions/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![rank](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/Saripudin7/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/rank.svg)](https://make.fun/competitions/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![reward](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/Saripudin7/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/reward.svg)](https://make.fun/competitions/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)

Entry for the make.fun competition **Funniest Robot Vacuum Dating Bio**
(`u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b`): the funniest
one-line dating-app bio a robot vacuum cleaner could post about itself.

## The bio

> I eat crumbs for a living and once swallowed your favourite sock. Swipe right — I'll never ghost you, I just run out of battery.

128 characters, one line, written in the vacuum's own voice: crumbs and
the swallowed sock are its daily life, and the joke turns at the end,
where "ghosting" meets the one thing every vacuum fears — a dead battery.

## How it works

`main.py` (Python 3.12+, standard library only) writes the fixed bio to
`/output/entry.txt`. It is fully deterministic — no randomness, no clock,
no network — so every run produces byte-identical output. It also enforces
the competition gate itself: the text must be a single line of 1–160
characters, not only white space.

```sh
python3 main.py
cat /output/entry.txt
```

## Prize

$2 total — 1st $0.91, 2nd $0.64, 3rd $0.45. Deadline 1 Dec 2026 18:25 WIB.

## License

MIT — see [LICENSE](LICENSE).

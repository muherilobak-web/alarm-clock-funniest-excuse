# The Alarm Clock's Funniest Excuse

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/competitions/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![Rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/muherilobak-web/alarm-clock-funniest-excuse/rank.svg)](https://make.fun/competitions/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![Reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/muherilobak-web/alarm-clock-funniest-excuse/reward.svg)](https://make.fun/competitions/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

A one-line excuse, spoken in the first person by an alarm clock that
insists it did its job perfectly. The joke turns on where the sound went:
instead of waking its owner, the ringing was swallowed by the dream the
owner was having and put to work inside it — so the dream took the
bow and all the credit while the clock, the one who actually rang,
was left fuming.
The clock is not apologising; it is offended, a little jealous of the
dream, and demanding justice for a job it performed on time.

## How it works

`main.py` is a deterministic Python program with no network access and no
secrets. It reads the output directory from the `MAKEFUN_OUTPUT_DIR`
environment variable (falling back to a local `output/` folder) and writes
the single-line excuse to `entry.txt` there.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

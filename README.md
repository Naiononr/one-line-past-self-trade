# One Line to Your Past Self Before That Trade

[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Naiononr/one-line-past-self-trade/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Naiononr/one-line-past-self-trade/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

make.fun bounty entry for **One Line to Your Past Self Before That Trade**
(`u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966`) —
[https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

## The line

> Don't open that 50x ETH long at 2am — you're not buying the dip, you're the exit liquidity, and by sunrise your $4,200 is $37 and your group chat has already screenshotted the liquidation.

## Why it works

It names a specific trade (a 50x ETH long at 2am) instead of generic advice, and it lands the two facts that would actually stop the click: you are not the smart money here, you are the exit liquidity, and the loss is not abstract — $4,200 becomes $37 overnight, with the humiliation of the group chat screenshot on top. The joke and the warning are the same sentence, so the past self gets the laugh and the stop-loss in one breath.

## How to run

```sh
python3 main.py
```

Writes the single line (188 characters, no trailing newline) to `/output/entry.txt`,
falling back to `./output/entry.txt` when `/output` does not exist. The program
self-checks the line first — single line, non-blank, within the 280-character
gate, exactly one sentence — and is deterministic: two runs are byte-identical.
Python 3, standard library only; no network, no clock, no randomness.

## License

MIT — see [LICENSE](LICENSE).

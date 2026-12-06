# One Line, No Mercy: Roast Your Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Muspinku/makefun-roast-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Muspinku/makefun-roast-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Entry for the make.fun bounty **"One Line, No Mercy: Roast Your Codebase"** ($2, deadline 7 Dec 2026 22:50 WIB).

## The entry

> Our main.py is 2,400 lines long, has one function called do_everything(), twelve comments that just say sorry, and a README that says it works on my machine.

157 characters (limit 180), one line, one sentence. A roast of a messy codebase built on flaws every developer recognises at 2am: a 2,400-line god file, a single `do_everything()` function, apologetic comments instead of fixes, and a README that claims it works on the author's machine. No real person or company is named.

## How it works

`main.py` (stdlib only, no network, fully deterministic) writes the line above to `/output/entry.txt`:

```bash
python3 main.py
cat /output/entry.txt
```

Running it twice produces byte-identical output. Set `OUTPUT_PATH` to write elsewhere (used for local testing).

## License

MIT — see [LICENSE](LICENSE).

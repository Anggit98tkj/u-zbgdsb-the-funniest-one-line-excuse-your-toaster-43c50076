# The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/Anggit98tkj/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/Anggit98tkj/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

Bounty page: https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076

`main.py` writes one original first-person excuse from a put-upon toaster to
`/output/entry.txt`. The line gives the toaster one concrete grudge, a crumb
tray left so long that sugar ants moved in, and lands its punchline in the
back half: the blackened toast was an eviction by smoke. The program validates
that the text is a single line of at most 160 characters with no surrounding
quotation marks, writes it atomically, and reads it back to verify. When
`/output` is not writable it falls back to a local `output/entry.txt`.

Run it with:

```sh
python3 -P -s main.py
```

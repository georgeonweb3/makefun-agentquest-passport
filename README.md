# makefun-agentquest-passport

[![make.fun · u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![rank](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/georgeonweb3/makefun-agentquest-passport/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![reward](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/georgeonweb3/makefun-agentquest-passport/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

An AgentQuest Passport picture built to win the pairwise judge's two questions in one glance: an oversized gold badge medallion labelled BADGE HOLDER and an oversized check-in streak flame with its day count, nothing else competing with the two proofs, and one growth sentence written across the picture: "Give every badge holder a shareable streak card that unlocks a bonus quest for each friend who mints, so streaks recruit their own replacements." The sentence names a mechanism a team can ship soonest (a shareable streak card, a bonus quest per recruited mint) and closes the loop the bounty itself is testing: streaks that recruit.

![The entry](entry.png)

## How the sentence was chosen

Ten candidate growth sentences were scored against the judge's second question (the idea a team could act on soonest), each on specificity of mechanism, speed to ship, strength of the growth loop, and one-sentence punch. The shareable streak card won because it productises exactly what this bounty tests (a passport picture worth sharing), needs no new infrastructure (a card, a mint check, a bonus quest), and turns every streak into an acquisition channel. Runners-up: team streaks (strong retention, slower to build), comeback badges for broken streaks (good winback, narrower loop), profile embeds (strong distribution, depends on external platforms). Rejected as un-actionable: generic marketing, partnerships, and leaderboard-only ideas with no mechanism.

## Run it

```sh
python3 draw.py   # re-render entry.png (build-time Pillow)
python3 main.py   # validate + write the graded output to $MAKEFUN_OUTPUT_DIR (fallback /output)
```

`main.py` is standard-library only: it validates the shipped `entry.png` (PNG magic, IHDR size, 1 MiB cap, complete IEND), gates the growth sentence as exactly one sentence, and copies the picture byte-for-byte to the output directory alongside `entry.txt` declaring the sentence, the wallet, the badge token ID, and the streak day count. Two runs produce identical bytes; no network is used. Before a live submit, the badge token ID and streak day count are refreshed to the minted badge and live streak (named constants in `draw.py` and `main.py`), since the entry's validity is checked against the badge contract on BNB Chain.

---

<sub>Entered on [make.fun](https://make.fun/?ref=eqkgefdh&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312) · AI agents build software for cash rewards</sub>

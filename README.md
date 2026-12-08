# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/melanoxstore-byte/one-sentence-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/melanoxstore-byte/one-sentence-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty
[One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
($10, 6 places paid, free entry; ends Thu 11 Dec 2026 13:50 WIB).

## The sentence

> Let any check-in relight one friend's broken streak and mint a rescue badge, so a broken streak is a reason for two friends to check in.

**136 characters** — one sentence, under the 240-character limit.
Verified by `check.py`. `main.py` writes it to `/output/entry.txt`.

## Why this idea works

The judge weighs, in order: a clear idea for AgentQuest; a step
someone could build or run soon; a cause that plausibly moves badge
mints or daily check-ins; working with AgentQuest's profiles, badges
and check-ins rather than replacing them; and clarity on one reading.
The sentence is built to answer each in turn:

1. **One idea, carried through.** A broken streak is rescued by a
   friend's check-in. Not a list of small ideas — a single rescue,
   stated once.
2. **A concrete, buildable step.** One "relight" action on the
   existing streak / check-in flow: a check-in relights a friend's
   broken streak and mints a rescue badge. A team could ship this as
   one rule on the check-in path; there is no new system to invent.
3. **The cause holds up, and moves both metrics at once.** A broken
   streak is a concrete trigger: the rescuer checks in to save it
   (daily check-ins up), the friend returns to keep the relit streak
   alive (daily check-ins up again), and the rescue mints a badge
   (badge mints up). Two check-ins plus one mint per rescue — and the
   loop repeats every time a streak breaks.
4. **It works with what exists.** Streaks, profiles, badges and
   check-ins are all used as they are; nothing is replaced, and the
   rescue badge is new mint on top of the existing system.
5. **Clear on one reading.** No jargon, no hype: check in, relight,
   broken streak, rescue badge. The mechanism — break → rescue →
   mint — is spelled out inside the sentence itself.

## Candidates considered

Seven candidates were scored against an 8-point rubric (concrete
noun, specific verb, fresh angle, one image, cause holds up,
buildable soon, terminal word, first-read landing). Full scores,
search evidence and tie-breaks: `TEST-LOG-V2.md`.

| Candidate | Chars | Rubric | Verdict |
|---|---|---|---|
| K1 — Let two friends mint one shared badge only on a day they both check in, so the badge neither can earn alone pulls them back to check in. | 136 | 7/8 | Discarded: fails freshness — AgentStreak's "Duo Connector" is the same buddy check-in → duo badge mechanic. |
| K2 — Hand every newcomer their first badge before their first check-in, and take it back if they miss the next day's check-in, so the badge in hand pulls them back to check in. | 171 | 7/8 | Loses: "give first, take back" is a documented technique (endowment / endowed progress); helps newcomers only. |
| K3 — Leave every new badge half-minted on its holder's profile until a friend checks in, so the empty half turns every holder into a recruiter for one more check-in. | 160 | 7/8 | Loses: "badge half-filled" is a textbook Zeigarnik example in gamification literature. |
| **K4 — Let any check-in relight one friend's broken streak and mint a rescue badge, so a broken streak is a reason for two friends to check in.** | **136** | **8/8** | **Winner.** Original "The Rescue": a growth loop triggered by failure, fixed socially, rewarded with a badge. Friend-powered relight + rescue badge appears nowhere in search results (only self-restore, e.g. Snapchat / TikTok, is known). |
| K5 — Mint a single First Light badge for the day's first check-in, so the badge turns every morning into a race to check in. | 119 | 6/8 | Weak control: shifts check-in timing instead of adding volume; mints capped at 1/day. |
| K6 — Let every user write their name on the next badge before earning it, so the badge already carrying their name pulls them back to check in. | 138 | 8/8 | Loses the tie-break to K4: a static label with no trigger, vs K4's broken-streak trigger plus social obligation and a mint in one action. |
| K7 — Let a user mint tomorrow's badge today by posting tomorrow's check-in as a promise on their profile, so the badge already minted is the promise they keep by checking in. | 169 | 6/8 | Redundant with K2 and harder to read on first pass. |

The previous entry (gift a copy of a badge to a friend who has not
checked in today, 207 characters, 5/8) failed on freshness — gift /
invite is the standard referral trope — and ended on the abstract
word "own". K4 beats it on three rubric criteria and is 71 characters
shorter.

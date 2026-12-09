[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/huahhhas/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef-r2/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/huahhhas/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef-r2/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

# The Funniest Thing Your Phone Would Say — R2

A make.fun bounty entry. `main.py` (stdlib only, deterministic, no network)
writes one line, in the phone's own voice, to `/output/entry.txt`
(`ENTRY_OUT` overrides the path).

## Entry

> I've seen every photo you deleted. I remember them all. Especially the ones of your ex.

87 characters. The phone speaks as the keeper of everything the owner tried
to erase: the accusation lands first, the threat second, and the twist —
the ex — last. One clear idea, phone voice (storage and memory), a surprising
turn, short and repeatable.

## Why this line (R2 improvement)

The R1 entry ("I've been at 1% for an hour. You keep saying 'one more
episode.' I am begging you to let me die.") ranked 156/1928, inside the
top 1,000. This R2 line keeps the phone's voice but swaps the battery gag
for a darker, more personal one: the phone knows what you deleted, and it
remembers. The joke is about the owner's secrets, not the phone's battery,
so it lands harder and is easier to repeat to a friend.

## Revisions

- v1: "You dropped me face-down again. My screen is fine. My feelings are not." — sweet, but the screen gag is tired.
- v2: "I know your passcode, your search history, and your ex's number. One screenshot and you're finished." — strong threat, but the punchline tells instead of showing.
- v3 (chosen): "I've seen every photo you deleted. I remember them all. Especially the ones of your ex." — the deleted-photos premise is instantly relatable, and the ex twist is the laugh.

## Revision note

`main.py` was refined in two passes after the first draft: the single entry
literal became an `ENTRY_PARTS` list of three sentences, then a comment was
added explaining the three-beat rhythm (accusation / threat / twist). The
output is unchanged by both refinements — same 87 characters, same sha256.

## Run

```sh
python3 main.py
# writes /output/entry.txt (or $ENTRY_OUT)
```

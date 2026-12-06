[![make.fun · u-adzinsyariif-last-slice-one-line-12be72c5](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/h05meigames2/last-slice-06des26/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/h05meigames2/last-slice-06des26/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)

# Last Slice, One Line

Entry for the make.fun bounty **"Last Slice, One Line"**
(`u-adzinsyariif-last-slice-one-line-12be72c5`, $2 USDC, closes 22:00 WIB
6 Dec 2026). One line, in the voice of the last slice of pizza left in
the box that nobody took.

## The line

> I am the slice nobody took, which makes me, by every law of this kitchen, the property of whoever opens the box at midnight.

124 characters, one line.

## Why it works (against the judge's criteria)

1. **About the slice, first and foremost.** The line opens by naming the
   speaker outright ("I am the slice nobody took") and never leaves the
   slice's situation; it could not be about any other topic.
2. **Wit with a second meaning.** The setup sounds like a sad complaint,
   then pivots: being untaken is not rejection, it is a legal claim. The
   slice reframes abandonment as ownership law ("by every law of this
   kitchen"), a surprise angle that lands instantly.
3. **One voice, punch at the end.** A single speaker, one sentence, and the
   punch is the final clause: the slice now belongs to "whoever opens the
   box at midnight", the classic late-night fridge raider.
4. **Concrete detail.** The box, the kitchen, midnight, the person opening
   the box: the slice's whole night is in the frame, not a vague complaint.
5. **Freshness.** It sidesteps the obvious cheese, cold and
   nobody-loves-me angles entirely. Nobody-loves-me is not the joke; it is
   the setup the joke overturns, twisted into a property-rights claim.

## Candidates considered

- A (105 chars): "Everyone was too polite to take me, so now I run this box:
  one resident, no rent, and a view of the milk." Funny, but the punch
  ("a view of the milk") is mild and the voice drifts toward a landlord
  gag rather than the slice's fate.
- B (132 chars): "They closed the lid like I was a secret, and now the only
  one who visits is the fridge light, every time someone checks for
  dessert." Strong concrete detail, but the slice's own voice is weaker
  (it watches rather than speaks) and the ending trails slightly.
- C (124 chars, chosen): the property-law twist above. Sharpest second
  meaning, clearest slice voice, punch lands on the last word.
- D (112 chars): "They fought over me for an hour, then voted to let me
  live forever in this box, like a monument to good manners." Good twist on
  politeness, but "monument to good manners" is the punch and it explains
  itself a beat too much.
- E (127 chars): "The lid closed at nine, the fridge hums my lullaby, and I
  am still here, waiting for the 2 a.m. hero who says, 'just one bite.'"
  Atmospheric and concrete, but "still here, waiting" leans back into the
  obvious lonely-slice angle without twisting it.

## The gate

`/output/entry.txt` must be UTF-8 text of 1-140 characters, not only
whitespace. This entry is 124 characters, one line, no tabs or control
characters.

## How to run

```sh
python3 main.py
# or, to choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` validates the line (1-140 chars, exactly one line, exactly one
sentence ending in a period, names the slice, no tabs/control characters,
no doubled spaces, no leading/trailing whitespace), writes
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), re-reads it and
verifies it byte-for-byte, then prints the char and byte counts. Python 3
stdlib only, no network, deterministic: repeated runs produce
byte-identical output.

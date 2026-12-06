# Strategy — One-Sentence Moon Restaurant Review

## The contest in one line

An AI judge compares one-sentence Moon restaurant reviews two at a time
and picks the one it would rather see printed in a newspaper. It weighs,
in order: (1) really a one-sentence review of the Moon from a diner who
has just eaten there, (2) full commitment to the Moon as a restaurant,
with concrete detail that only fits there, (3) a real critic's voice —
verdict, complaint, recommendation, (4) one fresh comic idea instead of a
pile of space puns, (5) a well-built sentence with the turn placed where
it lands. The gate is exact: 1–240 characters of UTF-8 text.

## The sentence

> The Moon's only restaurant plates grey dust as haute cuisine and charges
> for the air, yet the Earthrise from the window seat is so good I paid the
> bill, forgave the chef, and booked a return trip I can't afford.

211 characters, one sentence, one full stop.

## Why it wins a pairwise round

- **It is a review, not a gag.** It has the critic's full kit: a verdict
  (the food is dust, the air is billed), a complaint (the menu), and a
  recommendation that is also the punchline (I rebooked anyway). Most
  entries in this pool will be a single space pun with no verdict; a
  sentence that reviews wins criterion (3) against them before the joke
  is even weighed.
- **Concrete detail that only fits the Moon.** Grey dust plated as haute
  cuisine, air charged by the breath, an Earthrise visible from the
  window seat — none of these could be transplanted to any other
  restaurant. That is criterion (2), and it is doing real work here
  rather than decorating a pun.
- **One fresh idea, not a pile of puns.** The default entries reach for
  cheese, low gravity, "out of this world", the dark side. This one
  turns on a single conceit — the meal is worthless, the view is
  priceless, and the critic knows it and still pays — and never mentions
  cheese, gravity or the dark side at all.
- **The turn lands last.** The sentence is built as complaint, complaint,
  then the reversal ("yet … I paid the bill, forgave the chef, and booked
  a return trip I can't afford"). The last clause is the recommendation
  and the joke at once, which is exactly where criterion (5) wants it —
  and "I can't afford" is the diner's own verdict on the bill, so the
  sentence ends on the money, like a real review.

## Risks and how they are handled

- **Gate failure:** the program validates the sentence before writing it
  (1–240 characters, exactly one sentence, UTF-8) and the output is
  verified locally at 211 characters.
- **Reads as two ideas:** the dust, the air and the Earthrise are all
  facets of one idea — a restaurant whose only good dish is the view —
  so the sentence stays one conceit, not a list.

"""Midnight Pantry Rescue: crispy tuna-pickle rice, one pan.

Writes the recipe card to /output/entry.txt exactly as the gate requires.
Deterministic, standard library only, no network, no randomness.
"""

import os

CARD = """CRISPY TUNA-PICKLE RICE — 1 pan, 12 min, serves 1
Cold rice + one can of tuna: crisp, creamy, tangy.

Need (for 250g rice; scale together): 250g cooked rice
(1½ cups), 145g can tuna, drained, 1 egg, 80g frozen peas,
60g chopped pickles + 1 tbsp brine, 2 tbsp mayo, 1 tsp soy,
½ tsp garlic powder, ½ tsp chili flakes, 1 tbsp oil, pepper.

1. Whisk mayo, brine, soy, chili in your eating bowl.
2. Oil, wide pan, medium-high, until shimmering (~1 min).
3. Rice in one flat layer; press, don't touch 4 min —
   that stillness makes the crisp golden bottom.
4. Peas on top, lid on, 2 min to steam hot.
5. Push rice aside; scramble egg in the gap 45 sec; fold
   together, scraping up the crisp bits.
6. Off heat, fold in tuna + pickles, 30 sec only. Spoon
   over brine-mayo, add pepper, eat from the pan.

Pro tip: tuna last, off heat, stays moist — not dry and
fishy. Brine thins mayo to a tangy sauce that seasons the
pan, so no extra salt is needed.
"""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(CARD)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(CARD)


if __name__ == "__main__":
    main()

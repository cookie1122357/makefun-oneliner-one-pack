"""One Pack, One Seriously Upgraded Bowl: a full instant-noodle upgrade recipe."""

import os

ENTRY = "UPGRADED INSTANT NOODLES (1 pack): Broth — simmer noodles in 500 ml water, stir in 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chilli crisp and a squeeze of lime. Protein — 1 soft-boiled egg (6.5 min, ice bath) plus 60 g sliced chicken or tofu. Veg — a handful of spinach and 3 sliced spring onions, added in the last minute. Toppings — toasted sesame seeds and a drizzle of chilli oil. Cook 3 min on medium-high, rest 1 min off heat so noodles stay springy. Variations: swap lime for black vinegar and add mushrooms; or go creamy with 2 tbsp peanut butter whisked into the broth. Tips: never drain all the water — keep 100 ml for the broth; salt the egg water, not the noodles; eat at once, noodles wait for no one."
LIMIT = 1000

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.

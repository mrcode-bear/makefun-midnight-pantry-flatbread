"""Midnight pantry rescue recipe card, 600 to 950 characters.

Revision: exact ratios up front, one-pan method, and the smash-a-third
tip so a tired cook can follow it without a shop trip.
"""

import os

TEXT = (
    "Midnight Pantry Rescue: Crispy Chickpea Flatbread\n"
    "Serves 1 hungry human.\n"
    "Ingredients: 1 flatbread or tortilla; 120g canned chickpeas, drained; "
    "1 tbsp olive oil; 1 tsp smoked paprika; 1/2 tsp garlic powder; pinch "
    "salt; 2 tbsp yogurt or mayo; 1 tsp lemon juice or vinegar; handful "
    "pickled onions or cucumber if you have them; chili flakes to finish.\n"
    "Method: 1) Pat chickpeas dry, toss with oil, paprika, garlic powder "
    "and salt. 2) Fry in a hot pan 6-8 minutes, shaking now and then, "
    "until crisp at the edges; smash a third of them with a fork. "
    "3) Warm the flatbread in the same pan 30 seconds a side. 4) Stir "
    "yogurt with lemon and a pinch of salt, spread over the flatbread, "
    "pile on chickpeas and pickles, finish with chili flakes.\n"
    "Pro tip: smashing some chickpeas makes them stick to the flatbread, "
    "so the first bite is not a landslide."
)

assert 600 <= len(TEXT) <= 950, len(TEXT)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

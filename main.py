"""Midnight Soy-Honey Butter Toast.

Writes one toast recipe to /output/entry.txt.
Deterministic: fixed text, no network, no clock, no randomness.
"""

import os

RECIPE = (
    "Midnight Soy-Honey Butter Toast\n"
    "\n"
    "Toast one thick slice of white bread until golden and crackling at the edges.\n"
    "\n"
    "You need just four pantry staples: 1 tbsp soft butter, 1 tsp soy sauce, "
    "1 tsp honey, and a pinch of chili flakes.\n"
    "\n"
    "While it toasts, mash the butter, soy sauce and honey together until glossy and caramel-brown. "
    "Spread it thick over the hot toast so it melts into every crater, then shower over the chili flakes. "
    "The first bite is salty-sweet and buttery, then a slow warm tingle creeps in — "
    "midnight ramen, but on toast. Best eaten standing up, over the sink, in two minutes flat."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()

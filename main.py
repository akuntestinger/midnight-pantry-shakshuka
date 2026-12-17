#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to entry.txt.

Deterministic, Python standard library only. The card goes to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, otherwise
/output/entry.txt.
"""

import os
from pathlib import Path

CARD = """\
MIDNIGHT WHITE BEAN SHAKSHUKA — 1 serving, 12 min, one pan
Ingredients: 1 tbsp olive oil; 1 onion (100 g), diced; 2 garlic cloves, sliced; 1 tsp smoked paprika; 1/2 tsp cumin; 1/4 tsp chilli flakes; 400 g canned chopped tomatoes; 240 g canned white beans, drained; 1/2 tsp salt; 1/2 tsp sugar; 2 eggs; 2 slices bread (80 g).
Method:
1. Medium heat, 20 cm pan: cook onion in oil 3 min until soft. Add garlic and spices; stir 30 sec until fragrant.
2. Add tomatoes, beans, salt, sugar; mash 1 tbsp beans into the sauce. Simmer medium-low 5 min, stirring twice, until a spoon dragged through leaves a trail that slowly fills.
3. Make 2 wells, crack in eggs, cover, low heat 3-4 min: whites opaque and set, yolks glossy, runny, wobbling.
4. Toast bread 2 min while eggs cook. Break yolks into sauce; dip bread.
Pro tip: That mashed-bean starch is the thickener — yolks sit on top of the sauce instead of sinking and overcooking.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(CARD, encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()

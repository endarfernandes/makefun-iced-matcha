"""The Perfect Iced Matcha Latte in Grams.

Writes one short recipe (max 500 characters) to /output/entry.txt,
falling back to a local entry.txt when /output is not writable.
All measures are in grams; water temperature is the only exception.
"""

import os

RECIPE = """ICED MATCHA LATTE (grams)
3g ceremonial matcha
60g water, 78°C — never boiling
170g cold whole milk
12g syrup (or honey)
120g ice

1. Sift matcha into a bowl; add 20g water, whisk to a smooth paste.
2. Add 40g water; whisk in fast W motions 20s to glossy foam.
3. Tall glass: ice + milk + syrup; stir. Honey: whisk into warm matcha.
4. Pour matcha slowly over a spoon's back for clean layers. Stir to drink.

Tip: 78°C stays sweet; boiling turns bitter. Ratio 1:20 matcha:water, 1:2.7 shot:milk.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert len(text) <= 500, f"recipe too long: {len(text)} chars"
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")
    print(f"[{len(text)} characters -> {target}]")


if __name__ == "__main__":
    main()

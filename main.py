"""Write the beginner Black Opium inspired-by recipe to /output/entry.txt.

Design: wear-time promise first, all eight public notes as real materials,
grams in 0.1g steps an ordinary kitchen scale can weigh, a 6.0g concentrate
in 24g perfumer's alcohol (20% finished perfume), florals and pear added
last so the bright notes stay bright, and a clear patch-test safety note.
"""

import os

TEXT = """Black coffee and vanilla that lasts from morning spray to evening, in one beginner 30g bottle.
Weigh (g): vanilla absolute 1.8, jasmine absolute 0.9, orange blossom absolute 0.9, coffee absolute 0.6, pear fragrance oil 0.6, patchouli oil 0.6, cedarwood oil 0.4, pink pepper oil 0.2. Concentrate 6.0g = 20% of the finished perfume.
1. Stir vanilla and coffee in a clean glass bottle until glossy.
2. Add patchouli and cedar, then jasmine and orange blossom; pear and pink pepper go in last, drop by drop.
3. Pour in 24g perfumer's alcohol, cap, and shake 30 seconds.
4. Macerate 14 days in a dark cupboard, shaking daily the first week; rest 2 days, then spray.
Safety: patch-test one spray inside the elbow and wait 24 hours; stop if it itches or burns. Keep away from flame and eyes, never on broken skin, and check each supplier's skin-safe limit before wearing."""


def main():
    # Gate: 1-1000 UTF-8 characters. Grams above sum to the 6.0g concentrate.
    assert 1 <= len(TEXT) <= 1000
    assert abs((1.8 + 0.9 + 0.9 + 0.6 + 0.6 + 0.6 + 0.4 + 0.2) - 6.0) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

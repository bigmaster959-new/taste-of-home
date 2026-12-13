"""Taste of Home: One Line, One Trick.

Writes one original home-recipe line to /output/entry.txt.

Candidates I drafted and weighed (mouth-watering first, then humour,
then a specific, doable trick; every line names its dish):

1. Tomato-egg noodles: fry the tomatoes until they collapse into jam
   before the eggs go in, so the sauce clings instead of weeping.
2. Chicken soup: salt only at the very end, after skimming, or the
   broth tastes like a swimming pool that gave up.
3. Dad's fried rice: yesterday's cold rice, a smoking wok, and the
   egg scrambled in the bare centre before anything touches it.
4. Braised pork: melt the sugar to dark amber first; pale caramel
   makes sweet meat, dark caramel makes home.
5. Morning congee: freeze the washed rice overnight and it bursts
   into silk in twenty minutes, no stirring vigil required.
6. Cabbage dumplings: salt, rest, then squeeze the cabbage dry in a
   tea towel, or the filling steams itself into soup.
7. Mashed potatoes: warm milk, butter before milk, mash by hand;
   cold milk and a mixer make edible wallpaper paste.
8. Scallion pancakes: hot-water dough, rested half an hour, so the
   layers shatter instead of chewing like a belt.
9. Egg-drop soup: cornstarch slurry first, egg drizzled from high
   with chopsticks circling, for ribbons instead of rags.
10. Pork-and-chive dumplings: Mum's "a splash of water" beaten into
    the pork until the filling turns loose and glossy.

The dumpling line won. A judge can almost feel the bite bursting,
the trick is a real one (worked-in liquid is what makes a filling
juicy rather than dense), and Mum understating half a mug of water
as "a splash" is the exact lie every home cook recognises. The
others were tasty but either listed several tricks or leaned on a
gag instead of a flavour you can picture.
"""

import os
import sys

LINE = (
    "Mom's pork-and-chive dumplings: her 'splash of water' is half a "
    "mug of cold ginger water beaten into the pork until it jiggles "
    "like jelly, so each bite bursts with hot soup, not a dryness "
    "complaint."
)

LIMIT = 200
WHERE = "/output/entry.txt"


def validate(text):
    """Mirror the gate: UTF-8, 1-200 characters, one line, not blank."""
    if not text.strip():
        raise ValueError("the line is blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters, over the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must stay on one line")
    text.encode("utf-8")


def main():
    validate(LINE)
    folder = os.path.dirname(WHERE)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(WHERE, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(WHERE, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != LINE:
        raise ValueError("what landed on disk is not the intended line")
    validate(back)
    print(f"wrote {WHERE}: {len(back)} characters")
    print(back)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"validation failed: {problem}", file=sys.stderr)
        sys.exit(1)

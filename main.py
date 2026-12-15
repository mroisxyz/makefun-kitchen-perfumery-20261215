"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe in 800 chars."""
import os

MAX_CHARS = 800

# 10 g eau de parfum on a 0.01 g kitchen scale, built from the public notes
# only: blackcurrant and pear (top), iris, jasmine, orange blossom (heart),
# praline, vanilla, patchouli, tonka bean (base).
ENTRY = """LA VIE EST BELLE-INSPIRED KITCHEN EAU, 10 g

WEIGH (0.01 g scale):
perfumer's alcohol 7.80 g
blackcurrant accord 0.30 g (top)
pear accord 0.20 g (top)
iris absolute 0.10 g (heart)
jasmine absolute 0.20 g (heart)
orange blossom absolute 0.10 g (heart)
praline accord 0.50 g (base)
vanilla tincture 0.40 g (base)
patchouli oil 0.20 g (base)
tonka absolute 0.20 g (base)
Total 10.00 g.

MIX:
1) Wipe dry a 15 ml glass vial.
2) Weigh the alcohol in.
3) Weigh the aromatics in a cup, lightest last.
4) Pour in, cap, swirl 2 min.
5) Macerate 4 weeks in a dark drawer, shaking twice a week.
6) Filter through coffee paper into a 10 ml sprayer; rest 1 week.

Patch test on the inner wrist 24 h before first wear."""


def render(recipe):
    """Join to the exact text and refuse anything over the gate's limit."""
    text = recipe.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render(ENTRY))


if __name__ == "__main__":
    main()

import os

RECIPE = """Dark Coffee Vanilla (Black Opium-inspired), 30 g EDP
Weigh (0.01 g scale): black coffee absolute 1.50 g; vanilla absolute 1.20 g; jasmine absolute 0.60 g; orange blossom absolute 0.45 g; pear accord (10% in alcohol) 0.30 g; pink pepper oil 0.15 g; patchouli oil 0.45 g; cedarwood oil 0.35 g; perfumer's alcohol 25.00 g.
Coffee leads vanilla on purpose: bitter, roasted, no sugar/caramel, so it reads dark gourmand, never cafe latte or dessert. Florals/pear only lift; patchouli/cedar dry the base (5 g concentrate, ~17%).
Mix: in a clean amber bottle add patchouli, cedar, vanilla, coffee; swirl 1 min. Add jasmine, orange blossom, pear, pink pepper; swirl. Pour alcohol down the side, cap, shake 30 sec.
Macerate 14 days dark/cool, shake daily week 1. Rest (cure) 7 more days; if cloudy, chill 24 h and paper-filter. Bottle.
Patch test: 1 drop inner elbow, wait 24 h; stop if red/itchy. Avoid eyes/broken skin, keep from flame/children, check supplier IFRA limits before wearing/selling.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

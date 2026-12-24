"""Pocket-batch Santal 33-inspired recipe, small batch first.

A small 10g batch wastes little while learning the balance;
sandalwood leads, suede leather and papyrus smoke stay dry.
"""

import os

LINES = [
    "Pocket-Batch Santal: inspired-by Santal 33, 10.0g",
    "Cosmetic-grade only. Weigh 0.1g steps, tare each time.",
    "BASE, scale 1.2g: sandalwood oil 0.5g, Iso E Super 0.3g,",
    "leather accord 0.1g, cedarwood 0.1g, musk 0.1g, cashmeran 0.1g.",
    "HEART, scale 1.5g: iris accord 0.1g, ambroxan 10% in DPG 0.1g,",
    "cypriol (papyrus smoke) 0.1g. Swirl 30 seconds, rest 5 minutes.",
    "TOP, scale 1.8g: cardamom 0.2g, violet accord 0.1g.",
    "Add perfumer's alcohol 8.2g, swirl. Total 10.0g, 18% EdP.",
    "Cap, shake 1 minute. Macerate cool/dark 28 days, shake daily week 1,",
    "then twice weekly. Test day 14/28: dry sandalwood leads, suede",
    "leather, papery cedar, iris powder, cardamom spark, soft musk.",
    "Fix: if too dry, sandalwood +0.1g next batch, alcohol -0.1g.",
    "If harsh, rest 7 days. If cloudy, chill 24h, filter once.",
    "IFRA: if a supplier limit is lower, cut it, add alcohol instead.",
    "WARNING patch test: one drop, inner elbow, wait 24h before wider use.",
    "Stop if red/itchy. Keep from eyes, flame, children. Never use neat.",
]
TEXT = "\n".join(LINES)


def main():
    base = [0.5, 0.3, 0.1, 0.1, 0.1, 0.1]
    heart = [0.1, 0.1, 0.1]
    top = [0.2, 0.1]
    assert round(sum(base), 1) == 1.2
    assert round(sum(base + heart), 1) == 1.5
    assert round(sum(base + heart + top), 1) == 1.8
    assert round(1.8 + 8.2, 1) == 10.0
    assert round(1.8 / 10.0 * 100) == 18
    for note in ("sandalwood", "cardamom", "iris", "violet", "ambroxan",
                 "leather", "papyrus", "cedar", "musk", "cashmeran"):
        assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    assert "patch test" in TEXT and "28 days" in TEXT and "IFRA" in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

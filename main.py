import os

ENTRY = """Two-Swipe Skin Musk Rollerball (10 ml, 15% perfume oil)
Need: 10 ml roller bottle, pipette, 8.5 ml jojoba oil, cosmetic fragrance oils below (30 drops total, about 1.5 ml).
1. Base first: patchouli 3 drops, vetiver 2, vanilla 4, white musk 3.
2. Heart next: May rose 5 drops, jasmine 4, lychee 2. Swirl 20 seconds; lychee bridges the rose toward citrus.
"""
ENTRY += """3. Top last: Sicilian orange 4 drops, bergamot 3. Fill with jojoba to 10 ml, cap, roll between palms 1 minute.
4. Rest in the dark 24-48 hours, rolling once daily; usable after one night.
Wear: swipe wrists and neck once, wait 10 minutes, swipe again. The oil slows the orange-bergamot sparkle, then rose and jasmine bloom over warm patchouli, vetiver, vanilla and white musk. Patch test first.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

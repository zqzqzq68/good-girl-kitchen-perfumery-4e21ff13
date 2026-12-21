import os

TITLE = "Good Girl, Inspired: Kitchen Perfumery (30 g)"
NOTES_LINE = "Only public notes: almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla."
BATCH_LINE = "Weigh (0.01 g scale, glass beaker):"
INGREDIENTS = [
    ("tuberose absolute", 1.20),
    ("jasmine sambac absolute", 1.00),
    ("almond fragrance oil", 0.90),
    ("tonka bean absolute", 0.80),
    ("vanilla, perfumery grade", 0.80),
    ("coffee absolute", 0.70),
    ("cacao absolute", 0.60),
    ("perfumer's alcohol (carrier)", 24.00),
]
TOTAL_LINE = "6.00+24.00=30.00 g (20%): florals lead, coffee/cacao warm, almond/tonka/vanilla sweeten base."
STEPS = [
    "1. Stand beaker in hand-hot water; stir tonka, vanilla, cacao smooth.",
    "2. Stir in tuberose, jasmine sambac, then coffee, almond, one by one.",
    "3. Add alcohol slowly, stirring; funnel into dark spray bottle, label date/ingredients.",
    "4. Macerate cool/dark 4 weeks, shaking daily; rest 48 hours before use.",
]
SAFETY = "Safety: flammable; keep from flame/eyes/children/broken skin; never ingest. Patch-test inner elbow 24 hours; stop if red/itchy. Check IFRA limits/SDS first."
CLOSING = "Inspired-by, not original."


def build_recipe():
    lines = [TITLE, NOTES_LINE, BATCH_LINE]
    for name, grams in INGREDIENTS:
        lines.append(f"- {name}: {grams:.2f} g")
    lines.append(TOTAL_LINE)
    lines.extend(STEPS)
    lines.append(SAFETY)
    lines.append(CLOSING)
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

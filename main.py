"""PRALINEPEAR: one kitchen-table inspired-by perfume recipe (30.00 g)."""
from pathlib import Path

ENTRY = (
    "PRALINEPEAR (original inspired-by blend, not the proprietary formula) "
    "- 30.00g, 20% strength. On a 0.01g scale, tare a glass bottle and weigh "
    "in this order, using fragrance oils/accords: BASE praline 0.90g, "
    "vanilla 0.75g, tonka bean 0.75g, patchouli 0.30g; HEART jasmine 0.90g, "
    "iris 0.75g, orange blossom 0.60g; TOP pear 0.60g, blackcurrant 0.45g "
    "(6.00g total). Pour in perfumer's alcohol 24.00g slowly, cap, shake "
    "30 seconds, label with the date. Macerate 14 days in a dark, cool "
    "cupboard, shaking once daily for week 1; rest 48 hours, decant into a "
    "spray bottle, wait 3 more days before wearing. Patch-test one spray on "
    "the inner elbow and wait 24 hours; avoid eyes and broken skin, stop if "
    "itching or redness appears. Flammable: keep away from flame."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry must be 1-800 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    written = []
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            written.append(str(target))
        except OSError:
            continue
    assert written, "could not write entry.txt anywhere"
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()

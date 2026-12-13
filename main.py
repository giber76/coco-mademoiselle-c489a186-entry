"""Write one DIY inspired-by perfume recipe to /output/entry.txt."""

import os

TEXT = """Weekend Mademoiselle — 30 ml
Need: 30 ml spray bottle, 27 ml perfumer's alcohol (or 190-proof vodka), dropper oils below (craft-store fragrance oils fine; 60 drops ≈ 3 ml).
1) Base in bottle: 6 drops patchouli, 3 vetiver, 7 vanilla, 6 white musk fragrance oil.
2) Heart: 8 May rose, 7 jasmine, 5 lychee fragrance oil.
3) Half the top: 5 Sicilian sweet orange, 4 bergamot FCF (sun-safe). Add alcohol, cap, shake 20 seconds; rest overnight in the dark.
4) Next morning add the other 5 orange + 4 bergamot—my split “citrus cap”: half melds into the rose-jasmine heart, half stays sparkling on top.
Shake, patch-test, wear. Lovely next day, softer after 3 days—no long maceration. Warmer: +2 vanilla. Brighter: +2 orange. Label and date it; keep away from flame."""


def main() -> None:
    # Gate: UTF-8 text, 1-800 characters.
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert "citrus cap" in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

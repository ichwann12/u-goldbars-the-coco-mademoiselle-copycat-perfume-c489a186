import os

ENTRY = """Sicilian Coat \u2014 10ml inspired-by spray (not the proprietary formula)
You need: 10ml spray bottle, perfumer's alcohol (or 190-proof vodka), dropper, oils below.
Blend 2ml oils (20%): top Sicilian orange 6 drops, bergamot FCF 6; heart May rose 5, jasmine 4, lychee fragrance oil 5; base patchouli 5, vetiver 2, vanilla 4, white musk oil 5. (42 drops \u22482ml; shares: top 29%, heart 33%, base 38%.)
1) Add base, then heart, then top; swirl 30 sec \u2014 building upside-down keeps citrus from flashing off.
2) Top up with 8ml alcohol, cap, shake 1 min.
3) Label + date it; rest dark 48h, shake daily. Ready then, rounder at 1 week.
Patch-test inner elbow, avoid eyes/sun on citrus, keep from flame. Bright orange-bergamot opens, rose-jasmine-lychee glows, patchouli-vetiver-vanilla-musk lingers clean."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

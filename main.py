import os
from pathlib import Path

ENTRY = """Kitchen Belle: original inspired by La Vie Est Belle recipe from public notes only. Makes 50.0 g bright fruit, powdery floral, warm sweet spray.
Top: blackcurrant oil 0.6 g, pear oil 0.8 g. Heart: iris oil 1.2 g, jasmine oil 1.0 g, orange blossom oil 0.8 g. Base: praline oil 2.0 g, vanilla oil 1.6 g, patchouli oil 1.0 g, tonka bean oil 1.0 g. Perfumers alcohol 40.0 g. Oils total 10.0 g.
Use skin safe fragrance oils. Tare a clean glass spray bottle on a 0.1 g scale. Add base, heart, then top oils, swirling after each group. Add alcohol slowly, cap, shake 30 seconds, label date. Macerate cool and dark 14 days, shaking daily for 7 days, then rest 2 days. Test on paper first.
Patch test inside elbow, wait 24 hours before wearing, stop if irritation occurs."""

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

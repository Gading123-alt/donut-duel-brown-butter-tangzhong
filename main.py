import os
from pathlib import Path

TEXT = """Brown-Butter Tangzhong Donuts (12)
Tangzhong: whisk 25g bread flour + 125g milk; cook, stirring, to 65C until a paste. Cool 10 min.
Dough: 375g bread flour, 50g sugar, 7g instant yeast, 6g fine salt, 1/2 tsp nutmeg, 120g warm milk (38C), 1 egg (50g), 60g brown butter, cooled, plus all tangzhong.
Mix 3 min, rest 15 min, knead 6-8 min until smooth and stretchy. Cover; rise 60-75 min, until doubled.
Roll 1.5cm thick on floured board. Cut 8cm rings, 3cm holes. Rest on floured parchment 30-40 min, until puffy and a fingertip dent springs back halfway.
Heat 1.5L neutral oil to 175C. Fry 3 at a time, 60-75 sec per side, to deep gold with a pale ring. Drain on a rack 5 min. If they brown in under 45 sec, oil is too hot; drop to 170C.
Glaze: whisk 180g icing sugar, 45g maple syrup, 30g warm brown butter, 20-30g milk, 1/4 tsp salt, 1/2 tsp vanilla, until it ribbons. Dip warm tops once, finish with flaky salt, set 10 min. Eat within 4 hours; 8 sec in a microwave revives one."""


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()

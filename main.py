"""Write the inspired-by candle recipe to /output/entry.txt."""

import os

RECIPE = """An original inspired-by blend built only from the public notes, not the proprietary formula.
For one 240 ml jar, 216 g in all: 200 g soy wax and 16 g fragrance at an 8% load - mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g. Centre one 1 g pre-tabbed cotton wick (CD-12) for a 70-75 mm jar.
1. Melt the wax in a double boiler to 75°C, stirring now and then.
2. Cool to 60°C, add the fragrance and stir gently for 2 minutes.
3. Pour slowly at 55°C, keep the wick centred, and top up any sinkhole after 1 hour.
4. Cure 10 days before the first burn.
Safety: trim the wick to 5 mm before each burn, burn at most 4 hours at a time, and never leave it unattended."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

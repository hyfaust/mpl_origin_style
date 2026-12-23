"""Render all example figures into the figures/ directory."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = [
    "fig_a_line.py",
    "fig_b_box_modes.py",
    "fig_c_multipanel.py",
    "fig_d_chinese.py",
    "fig_e_symbol_styles.py",
    "fig_f_symbol_gap.py",
    "fig_g_composite_panels.py",
    "fig_h_palettes.py",
]


def main() -> None:
    for name in EXAMPLES:
        script = ROOT / "examples" / name
        print(f"Rendering {name} ...")
        subprocess.run([sys.executable, str(script)], check=True)
    print("Done. Outputs are in", ROOT / "figures")


if __name__ == "__main__":
    main()

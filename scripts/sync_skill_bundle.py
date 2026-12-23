"""Sync runtime assets needed by the portable mplstyle-plot skill.

The skill directory must be self-contained so users can copy only
``skills/mplstyle-plot/`` into another agent's skills directory. Edit the
project files at the repository root, then run this script to refresh the
bundled copies.
"""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "mplstyle-plot"


def copy_asset(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)
    print(f"synced {source.relative_to(ROOT)} -> {destination.relative_to(ROOT)}")


def main() -> None:
    copy_asset(ROOT / "origin_style.py", SKILL_DIR / "origin_style.py")
    copy_asset(ROOT / "origin.mplstyle", SKILL_DIR / "origin.mplstyle")
    copy_asset(ROOT / "requirements.txt", SKILL_DIR / "requirements.txt")
    for source in sorted((ROOT / "palettes").glob("*.mplstyle")):
        copy_asset(source, SKILL_DIR / "palettes" / source.name)
    for source in sorted((ROOT / "examples").glob("*.py")):
        copy_asset(source, SKILL_DIR / "examples" / source.name)
    copy_asset(
        ROOT / "prompts" / "glossary.md",
        SKILL_DIR / "references" / "glossary.md",
    )


if __name__ == "__main__":
    main()

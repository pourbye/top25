#!/usr/bin/env python3
"""
validate_lists.py — the QA gate for the Top 25 project.

Checks every list against the project's "Perfect List Standard":

  1. STRUCTURE   exactly 5 lists in lists/en/ and 5 in lists/fa/  (no trash, no extras)
  2. COMPLETE    exactly 25 entries per list, unique, numbered 1..25 in order
  3. DICTATION   Persian files: Persian script only, with proper ـکـ (U+06A9) and
                 ـیـ (U+06CC); Arabic 'ك' (U+0643) and 'ي' (U+064A) are REJECTED.
                 English files: Latin letters only in word columns.
  4. SORTING     ranks must ascend 1 -> 25 (frequency order, consistent everywhere)
  5. REFERENCES  every list has a '## 📚 منابع'/'## 📚 References' section with >= 2 sources

Exit code 0 means: 10 perfect lists. Anything else fails loudly, because
"perfect or nothing" is the house rule. 🏆
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LISTS_EN = ROOT / "lists" / "en"
LISTS_FA = ROOT / "lists" / "fa"

# ---------------------------------------------------------------------------
# character-set rules (the dictation rules)
# ---------------------------------------------------------------------------

# Persian letters actually allowed in this project (incl. ً tanwin used in معمولاً…)
FA_LETTERS = set("اآأبپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی")
FA_EXTRAS = {" ", "‌", "ً"}  # space, ZWNJ, fathatan
ARABIC_FORBIDDEN = {"ك": "U+0643 ARABIC KAF → use ک (U+06A9)",
                    "ي": "U+064A ARABIC YEH → use ی (U+06CC)",
                    "ى": "U+0649 ALEF MAKSURA → use ی (U+06CC)",
                    "ـ": "U+0640 TATWEEL → remove it"}
EN_WORD_RE = re.compile(r"^[a-z]+( [a-z]+)*$")  # word col: lowercase, single spaces
EN_FORMS_RE = re.compile(r"^[a-zA-Z /()]+$")     # inflection cells (was / were …)

ROW_RE = re.compile(r"^\s*\|([^|]+)\|([^|]+)\|(.*)$")

FA_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "0123456789" "0123456789")


def to_int_rank(text: str) -> int | None:
    t = text.strip().translate(FA_DIGITS)
    return int(t) if t.isdigit() else None


def check_file(path: Path, lang: str) -> list[str]:
    """Return a list of problems found in one list file (empty == perfect)."""
    problems: list[str] = []
    text = path.read_text(encoding="utf-8")

    rows: list[tuple[int, str]] = []          # (rank, word)
    for line in text.splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        rank, word = to_int_rank(m.group(1)), m.group(2).strip()
        if rank is None:                       # header/separator row
            continue
        rows.append((rank, word))

    # ---- completeness -----------------------------------------------------
    if len(rows) != 25:
        problems.append(f"{path.name}: has {len(rows)} entries, must be exactly 25")
    ranks = [r for r, _ in rows]
    if ranks != list(range(1, 26)):
        problems.append(f"{path.name}: ranks are not 1..25 in order: {ranks[:8]}…")
    words = [w for _, w in rows]
    if len(set(words)) != len(words):
        dups = sorted(w for w in set(words) if words.count(w) > 1)
        problems.append(f"{path.name}: duplicate entries {dups}")

    # ---- dictation --------------------------------------------------------
    for rank, word in rows:
        if lang == "en":
            if not EN_WORD_RE.fullmatch(word):
                problems.append(f"{path.name} #{rank}: word {word!r} is not "
                                f"lowercase a-z only")
        else:
            for ch in word:
                if ch in ARABIC_FORBIDDEN:
                    problems.append(f"{path.name} #{rank}: {word!r} contains "
                                    f"{ARABIC_FORBIDDEN[ch]}")
                elif ch not in FA_LETTERS | FA_EXTRAS:
                    problems.append(f"{path.name} #{rank}: {word!r} contains "
                                    f"unexpected char {ch!r} (U+{ord(ch):04X})")
            # Persian ranks must be written with Persian digits (dictation consistency)
            raw_rank = [
                l for l in text.splitlines()
                if ROW_RE.match(l) and to_int_rank(ROW_RE.match(l).group(1)) == rank
            ]
            if raw_rank and not any("۰" <= c <= "۹" or "٠" <= c <= "٩"
                                    for c in raw_rank[0].split("|")[1]):
                problems.append(f"{path.name} #{rank}: rank not in Persian digits")

    # For English multi-column tables (irregular verbs): check inflection cells
    if lang == "en":
        for line in text.splitlines():
            m = ROW_RE.match(line)
            if not m:
                continue
            rank = to_int_rank(m.group(1))
            if rank is None:
                continue
            for extra in m.group(3).split("|"):
                cell = extra.strip()
                if cell and not EN_FORMS_RE.fullmatch(cell):
                    problems.append(f"{path.name} #{rank}: bad characters in cell {cell!r}")

    # ---- repo-wide dictation rule: zero Arabic letterforms in Persian lists --
    if lang == "fa":
        for lineno, line in enumerate(text.splitlines(), 1):
            for ch in line:
                if ch in ARABIC_FORBIDDEN:
                    problems.append(f"{path.name} line {lineno}: forbidden "
                                    f"{ARABIC_FORBIDDEN[ch]} (whole-file rule)")

    # ---- references -------------------------------------------------------
    ref_hdr = "## 📚"
    if ref_hdr not in text:
        problems.append(f"{path.name}: missing references section ({ref_hdr!r})")
    else:
        refs = re.findall(r"^\d+\.\s", text.rsplit(ref_hdr, 1)[1], flags=re.M)
        if len(refs) < 2:
            problems.append(f"{path.name}: only {len(refs)} reference(s), need >= 2")

    return problems


def main() -> int:
    en_files = sorted(LISTS_EN.glob("*.md")) if LISTS_EN.is_dir() else []
    fa_files = sorted(LISTS_FA.glob("*.md")) if LISTS_FA.is_dir() else []

    all_problems: list[str] = []

    if len(en_files) != 5:
        all_problems.append(f"lists/en has {len(en_files)} lists, must be exactly 5")
    if len(fa_files) != 5:
        all_problems.append(f"lists/fa has {len(fa_files)} lists, must be exactly 5")

    for f in en_files:
        all_problems += check_file(f, "en")
    for f in fa_files:
        all_problems += check_file(f, "fa")

    print("=" * 64)
    print("🏆 Top 25 — Perfect List Validator")
    print("=" * 64)
    print(f"Found {len(en_files)} English + {len(fa_files)} Persian lists "
          f"({len(en_files) + len(fa_files)} total).")

    if all_problems:
        print(f"\n❌ {len(all_problems)} problem(s) found:\n")
        for p in all_problems:
            print(f"  • {p}")
        print("\nFix or delete the offender — perfect or nothing.")
        return 1

    print("\n✅ All 10 lists are PERFECT:")
    print("   • 25 unique entries each, ranked 1–25")
    print("   • dictation rules passed (ک/ی فارسی · lowercase English)")
    print("   • every list cites ≥ 2 real references")
    print("   • exactly 5 en + 5 fa — no trash detected 🧹")
    return 0


if __name__ == "__main__":
    sys.exit(main())

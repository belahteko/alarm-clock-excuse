"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes one short alarm-clock excuse to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, a single line, not only
white space. ENTRY_OUT / MAKEFUN_OUTPUT_DIR override the path for
local testing only; the judged run uses the default.
"""
import os

LINE = (
    "You threw me across the room yesterday; today I'm on strike until "
    "HR acknowledges the dent and approves hazard pay for 7 a.m."
)


def output_path() -> str:
    if os.environ.get("ENTRY_OUT"):
        return os.environ["ENTRY_OUT"]
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    # Gate self-check: fail loudly rather than submit an invalid line.
    assert LINE.strip(), "excuse must not be only white space"
    assert "\n" not in LINE, "excuse must be a single line"
    assert 1 <= len(LINE) <= 200, f"excuse is {len(LINE)} chars, gate is 1-200"
    out = output_path()
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

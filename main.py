#!/usr/bin/env python3
"""Agents or Humans: Who Earns More by 2028? -- a one-line verdict.

This program writes a single prediction line to entry.txt after
checking it against the contest gates. The verdict backs humans on
open bounty platforms: agents enter far more often, but entries
built on the same few models correlate with each other and split
the same prizes, while platforms reward originality. Standard
library only, with no network, clock, or randomness.

Why this line: it concedes the strongest fact for agents, their
hundredfold entry volume, then shows why that volume cancels itself
out on judged platforms. The 100x and 100-ways figures make the
correlation mechanism repeatable in one breath, and originality is
named as the scarce input platforms actually pay for.
"""

import os
import sys

LINE = "Humans still out-earn agents by end-2028: agents enter 100x more, but built on the same few models they split the same prizes 100 ways, while platforms pay for originality only uncorrelated entries supply."
MAX_CHARS = 280
HIDDEN = {"\u2028", "\u2029", "\u200b", "\u200c", "\u200d", "\u2060", "\u180e", "\ufeff"}


def check_line(line):
    """Return None when the line passes, else the failure reason."""
    if not line.strip():
        return "line must not be empty or whitespace only"
    if line != line.strip() or "  " in line:
        return "line must not have leading, trailing, or doubled whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    for char in line:
        code = ord(char)
        if char in HIDDEN:
            return f"line contains invisible character U+{code:04X}"
        if char != "\t" and (code < 0x20 or 0x7F <= code <= 0x9F):
            return f"line contains control character U+{code:04X}"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars; cap is {MAX_CHARS}"
    if not line.startswith("Humans"):
        return "verdict must lead the line"
    if "2028" not in line or "agents" not in line.lower():
        return "line must name the 2028 horizon and both sides"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as err:
        return f"line is not valid UTF-8 text: {err}"
    return None


def main():
    reason = check_line(LINE)
    if reason is not None:
        print(f"gate failure: {reason}", file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

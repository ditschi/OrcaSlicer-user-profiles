#!/usr/bin/env python3
"""Fix Anycubic Kobra S1 display temperature parsing.

Background
----------
Starting with OrcaSlicer 2.3.x the G-code CONFIG_BLOCK contains a new line:

    ; bed_temperature_formula = by_highest_temp

The Kobra S1 firmware looks for a header line starting with "; bed_temperature"
to display the bed temperature. It now matches this formula line and shows the
string value ("by_highest_temp", truncated to "by_high") instead of the actual
numeric temperature. Older OrcaSlicer versions did not emit this line, which is
why files sliced before the update still display correctly.

This script replaces the formula line with a real numeric line:

    ; bed_temperature = <first_layer_bed_temperature>

so the display again finds a valid number. If no bed temperature can be
determined the formula line is simply removed.

Usage (OrcaSlicer post-processing)
----------------------------------
Add the following to Process Settings > Others > Post-processing Scripts
(adjust the python path / script path for your system):

    /usr/bin/python3 "/home/ditschi/.config/OrcaSlicer/user/default/post-processing-scripts/fix_kobra_bed_temperature.py";

OrcaSlicer appends the path of the generated G-code file as the last argument
and re-reads the same file after the script finishes, so the file is edited
in place.
"""

import re
import sys

FORMULA_RE = re.compile(r"^;\s*bed_temperature_formula\s*=.*$")
FIRST_LAYER_BED_RE = re.compile(r"^;\s*first_layer_bed_temperature\s*=\s*([0-9]+(?:\.[0-9]+)?)")
BED_TEMP_RE = re.compile(r"^;\s*bed_temperature\s*=\s*([0-9]+(?:\.[0-9]+)?)")
M140_RE = re.compile(r"^M1(?:40|90)\s+S([0-9]+(?:\.[0-9]+)?)")


def find_bed_temperature(lines):
    """Return the bed temperature as a string, or None if it cannot be found."""
    for line in lines:
        m = FIRST_LAYER_BED_RE.match(line)
        if m:
            return m.group(1)
    for line in lines:
        m = BED_TEMP_RE.match(line)
        if m:
            return m.group(1)
    for line in lines:
        m = M140_RE.match(line)
        if m:
            return m.group(1)
    return None


def process(path):
    with open(path, "r", encoding="utf-8", errors="surrogateescape") as f:
        lines = f.readlines()

    if not any(FORMULA_RE.match(line) for line in lines):
        # Nothing to do (e.g. already fixed or older OrcaSlicer output).
        return

    bed_temp = find_bed_temperature(lines)

    new_lines = []
    for line in lines:
        if FORMULA_RE.match(line):
            if bed_temp is not None:
                newline = "\n" if line.endswith("\n") else ""
                new_lines.append(f"; bed_temperature = {bed_temp}{newline}")
            # If no temperature was found, drop the line entirely.
            continue
        new_lines.append(line)

    with open(path, "w", encoding="utf-8", errors="surrogateescape") as f:
        f.writelines(new_lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: fix_kobra_bed_temperature.py <gcode-file>", file=sys.stderr)
        sys.exit(1)
    # OrcaSlicer passes the G-code path as the last argument.
    process(sys.argv[-1])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Day 19 code-along: Final Practice Gauntlet. Run: python3 <file>"""

# ===== 1. A Tool Class =====
# Write a Tool class with a name, a count, and is_low().
print('----- 1. A Tool Class -----')
class Tool:
    """Represent a named tool and its available count."""

    def __init__(self, name, count):
        self.name = name
        self.count = count

    def is_low(self):
        """Return whether one or fewer tools are available."""
        return self.count <= 1

    


drill = Tool("drill", 1)
saw = Tool("saw", 4)
print(drill)
print(drill.is_low(), saw.is_low())

# PREDICT before you run: With no __str__, what does print(drill) show?
# Your answer:
#
# DISCUSS: Why a class, not three parallel lists?
# Your answer:
#


# ===== 2. Check One Line =====
# Return a line's fields if valid; print why and return None if not.
print('----- 2. Check One Line -----')
FIELDS = {"ADD": 3, "LEND": 2}


def check_line(line):
    """Check if line is valid return why or None."""
    parts = line.strip().split(",")
    command = parts[0].upper()
    if command not in FIELDS:
        print(f"Skipped: unkown command {parts[0]}")


    parts[0] = parts[0].upper()
    command = parts[0]
    if command not in FIELDS:
        print(f"unknown command: {command}")
        return None
    if len(parts) != FIELDS[command]:
        print(f"wrong field count for {command}")
        return None
    if command == "ADD":
        try:
            parts[2] = int(parts[2])
        except ValueError:
            print(f"Skipped: count {parts[2]} is not a number.")
            return None
    return parts


for line in ["add,drill,2", "LEND,saw", "ADD,saw", "ADD,saw,two", "FIX,drill"]:
    print(check_line(line))

# PREDICT before you run: Which of the five lines come back as None?
# Your answer:
#
# DISCUSS: Why check field count before calling int()?
# Your answer:
#


# ===== 3. Build the Shelf =====
# Build a dict of Tool objects: ADD creates or restocks, LEND lends one.
print('----- 3. Build the Shelf -----')
# TODO: define apply_lines(lines) with a one-line docstring
# TODO: start an empty dict, tools; loop over lines with check_line
# TODO: skip a line that check_line returned None for
# TODO: ADD: restock if the name is in tools, else make a new Tool
# TODO: LEND: skip with a message if missing or count is 0
# TODO: otherwise subtract 1; return tools at the end
"""""

lines = ["ADD,drill,2", "ADD,saw,1", "add,drill,1",
         "LEND,saw", "LEND,saw", "LEND,ladder"]
tools = apply_lines(lines)
print(tools)

# PREDICT before you run: What are drill's and saw's counts at the end?
# Your answer:
#
# DISCUSS: Why key the dict by name instead of a list?
# Your answer:
#


# ===== 4. Save to JSON =====
# Write every Tool to tools.json as a list of dicts.
print('----- 4. Save to JSON -----')
import json


def save_json(tools, path):
    Save the tools as JSON records and return the number written.
    rows = [{"name": tool.name, "count": tool.count}
            for tool in tools.values()]
    with open(path, "w") as f:
        json.dump(rows, f, indent=2)
    return len(rows)


print(save_json(tools, "tools.json"))
with open("tools.json") as f:
    print(json.load(f))

# DISCUSS: Why can't json.dump() take the Tool objects as is?
# Your answer:
#

""" 